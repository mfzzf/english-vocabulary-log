# english-vocabulary-log

Codex / Claude compatible skill for recording English vocabulary moments to:

```text
/home/jason.mei/study/English/vocabulary.md
```

It triggers when the user asks about a new English word, emphasizes a term, or asks to record vocabulary. Each entry includes the word, context-specific Chinese meaning, IPA pronunciation, a current-context example sentence, and the date.

## Verify

```bash
python3 -m unittest discover -s tests -p 'test_*.py'
```
