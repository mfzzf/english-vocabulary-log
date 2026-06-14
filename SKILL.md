---
name: english-vocabulary-log
description: Use when the user asks about an English word or phrase, asks for meaning/pronunciation/translation, or says to remember, record, highlight, emphasize, 标记, 重点强调, 记一下, 新词, 生词, 这个词, 单词, 词义, 读音, or 音标. Do not use for code identifiers unless the user frames them as English vocabulary.
---

# English Vocabulary Log

Use this skill to preserve English learning moments in `/home/jason.mei/study/English/vocabulary.md`.

## What to Record

Record an entry when the user is clearly treating an English word or phrase as vocabulary to learn. Capture:

- 词语: the exact English word or phrase
- 中文意义: the meaning that fits the current context, not every dictionary sense
- 读音音标: primary IPA pronunciation; use US IPA by default, and add UK IPA only when it differs in a useful way
- 语境例句: a concise English sentence based on the current conversation context
- 日期: the local date in `YYYY-MM-DD`

Do not record ordinary English inside code, package names, logs, or error messages unless the user explicitly asks about the English word itself.

## Recording Workflow

1. Identify the target word or phrase. If several are explicitly requested, record each one.
2. Infer the context-specific Chinese meaning from the user's current sentence or surrounding discussion.
3. Provide IPA. If you are not confident, verify with a reliable dictionary/source before recording instead of guessing.
4. Turn the current context into a natural English example sentence. Prefer the user's own English sentence when it is usable; otherwise write a short sentence that preserves the same usage.
5. Use today's local date. If the exact date is not already available, run `date +%F`.
6. Append the entry with the bundled script:

```bash
python3 /home/jason.mei/code/SKILLS/english-vocabulary-log/scripts/record_vocab.py \
  --word "pragmatic" \
  --meaning "务实的；讲求实际的" \
  --ipa "/præɡˈmætɪk/" \
  --context "A pragmatic engineer chooses the existing helper."
```

If this skill has moved, use the `scripts/record_vocab.py` next to this `SKILL.md`.

## Markdown Format

The script maintains this format:

```markdown
## YYYY-MM-DD

- **word** `/ipa/`：中文意义
  - 语境例句：Current-context example sentence.
```

Repeated words are allowed when the context differs. Avoid adding the exact same word with the exact same context twice in one day.

## Response Style

Answer the user's vocabulary question directly, then mention that the entry was recorded. Keep the reply short unless the user asks for a deeper explanation.
