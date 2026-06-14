import importlib.util
from pathlib import Path
import tempfile
import unittest


SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "record_vocab.py"
SPEC = importlib.util.spec_from_file_location("record_vocab", SCRIPT_PATH)
record_vocab = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(record_vocab)


class RecordVocabTests(unittest.TestCase):
    def test_creates_file_with_header_and_date_section(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            target = Path(tmpdir) / "vocabulary.md"

            record_vocab.record_entry(
                file_path=target,
                date="2026-06-15",
                word="pragmatic",
                meaning="务实的；讲求实际的",
                ipa="/præɡˈmætɪk/",
                context="A pragmatic engineer chooses the existing helper.",
            )

            text = target.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("# English Vocabulary Log\n\n"))
            self.assertIn("## 2026-06-15\n\n", text)
            self.assertIn("- **pragmatic** `/præɡˈmætɪk/`：务实的；讲求实际的\n", text)
            self.assertIn("  - 语境例句：A pragmatic engineer chooses the existing helper.\n", text)

    def test_appends_to_existing_date_section(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            target = Path(tmpdir) / "vocabulary.md"
            target.write_text(
                "# English Vocabulary Log\n\n"
                "## 2026-06-14\n\n"
                "- **context** `/ˈkɑːntekst/`：语境\n"
                "  - 语境例句：Context changes meaning.\n\n"
                "## 2026-06-15\n\n"
                "- **emphasize** `/ˈemfəsaɪz/`：强调\n"
                "  - 语境例句：The user emphasized this term.\n\n",
                encoding="utf-8",
            )

            record_vocab.record_entry(
                file_path=target,
                date="2026-06-15",
                word="highlight",
                meaning="突出；强调",
                ipa="/ˈhaɪlaɪt/",
                context="The speaker highlighted the key term.",
            )

            text = target.read_text(encoding="utf-8")
            self.assertEqual(text.count("## 2026-06-15"), 1)
            self.assertIn("- **highlight** `/ˈhaɪlaɪt/`：突出；强调\n", text)
            self.assertLess(text.index("**emphasize**"), text.index("**highlight**"))

    def test_normalizes_multiline_fields_and_pipes(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            target = Path(tmpdir) / "vocabulary.md"

            record_vocab.record_entry(
                file_path=target,
                date="2026-06-15",
                word="trade-off | compromise",
                meaning="取舍\n折中",
                ipa="/ˈtreɪd ɔːf/",
                context="A trade-off | appears when speed\nand quality compete.",
            )

            text = target.read_text(encoding="utf-8")
            self.assertIn("**trade-off \\| compromise**", text)
            self.assertIn("取舍 折中", text)
            self.assertIn("A trade-off \\| appears when speed and quality compete.", text)


if __name__ == "__main__":
    unittest.main()
