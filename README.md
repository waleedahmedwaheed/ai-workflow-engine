# AI Workflow Engine

Declarative AI workflow engine starter for multi-step jobs with retries, branching, and human review.

Trending agent products are moving from one-shot prompts to durable workflows.

## Features

- Ordered step runner
- Retry placeholders
- Human review gate
- JSON workflow definition later

## Project layout

```text
src/
  workflow.py    # step runner demo
workflows/       # sample workflow defs
requirements.txt
```

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python -m src.workflow
```

## Example workflow

```text
collect -> reason -> tool -> review -> deliver
```

## Roadmap

- [ ] YAML/JSON workflow files
- [ ] Parallel branches
- [ ] Durable run state
- [ ] Webhooks on completion

## License

MIT
