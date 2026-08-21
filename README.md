# costpilot-demo

A small app with a few LLM calls, used as a demo target for
[CostPilot](https://github.com/owain323/costpilot), the agent that only acts
on what it can prove.

The mix is deliberate:

- `classify_email` and `extract_entities` call `gpt-4o` (priced)
- `summarize_meeting` calls `claude-sonnet-4-5` (priced)
- `draft_reply` loads its model from `REPLY_MODEL` at deploy time, defaulting
  to a model CostPilot cannot price

Running CostPilot against this repo proposes downgrades for the three priced
calls (about 94% cheaper for the gpt-4o calls, about 73% for the claude call)
and leaves `draft_reply` untouched, because unknown pricing is never guessed.

## Run the tests

```bash
pip install openai anthropic
python -m unittest discover
```
