# QA course

A QA mentoring course in Russian, from zero to Junior QA. It is written for any student working with a mentor. The site is built with Material for MkDocs and deployed to GitHub Pages.

## Layout

- `docs/index.md` - course plan: lesson order, topics, resources
- `docs/lessons/N.M-slug.md` - lessons, Latin slugs
- `mkdocs.yml` - site config. `nav` is written by hand
- `hooks/student_version.py` - strips mentor material at build time
- `.github/workflows/deploy.yml` - strict build on PRs, deploy on push to `main`

## Commands

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs serve            # student version, the one that is published
MENTOR=1 .venv/bin/mkdocs serve   # full version, local only
```

After any change to docs, config or the hook, both builds must pass:

```bash
.venv/bin/mkdocs build --strict
MENTOR=1 .venv/bin/mkdocs build --strict
```

`site/` holds the last build. Never publish a `MENTOR=1` build.

## Mentor material must not reach the student

The student version hides only these:

- sections «Подготовка ментора», «Разминка», «Код для ментора», «Что подготовить заранее»
- every `??? example` block
- everything between `<!-- mentor -->` and `<!-- /mentor -->`, each on its own line

Put answers, spoilers and mentor notes only there, never in plain paragraphs. For a collapsible block the student should see, use another type, such as `??? note`. The repo is public by the owner's choice, so answers are readable in the sources and hidden only on the site. Never commit secrets or personal details about students. Don't link to the repo from the site.

## Writing lessons

- Write in Russian. Use a plain hyphen « - », not an em dash, and «» quotes. Explain with everyday analogies (официант и кухня, охранник)
- The course is for anyone: never assume who the reader is or their gender. Student-facing text says «ты» in the present tense or imperative, with no gendered forms (not «сделала», «сама», «уверена»). Mentor notes say «ученик». Lesson goals start with «После урока ты:»
- Findings format: «что сделано → что произошло → что ожидалось»
- Section order: header line → Цель урока → «Что сегодня не разбираем» → Подготовка ментора → Разминка → Теория → Практика → Домашнее задание → Вопросы для самопроверки → Связь со следующими уроками. Use an existing lesson as the model, for example `4.5-auth.md`
- Give timings: 10-20 min of theory, 30-60 min of practice
- Introduce a concept before any lesson relies on it
- No programming code (JS, `pm.test`, console snippets) in new lessons for now: it is too early at this point in the course. JSON request bodies are fine
- Don't base new lessons on community practice sites (saucedemo, restful-booker, automationintesting.online and similar). The plan is to use something custom, not designed yet. Existing lessons still use those sites
- There is no lesson 4.2 on purpose. Don't fill the gap or renumber lessons

When adding a lesson, also:

1. add it to `nav` in `mkdocs.yml`
2. link it from its row in the `docs/index.md` table
3. update «Следующий урок» in the previous lesson
4. add new tools or sites to the resources table in `docs/index.md`

## Markdown rules

This is Python-Markdown, not Obsidian or GitHub:

- blank line before every list and table
- 4 spaces for nested lists and for content inside a list item
- callouts: `!!! tip "Title"`, collapsible `??? note "Title"`, body indented 4 spaces
- normal relative links, `[2.4 Тест-кейс](2.4-test-case.md)`, no `[[wiki links]]`
- a single line break in the source is a line break on the page
