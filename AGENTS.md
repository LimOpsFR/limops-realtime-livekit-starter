# AGENTS.md

A voice agent built with LiveKit Agents (Python) and the LimOps Realtime API.

- `src/agent.py`: the whole agent, with its instructions, greeting, functions and session.
- `tests/test_agent.py`: the tests. Those that talk to LimOps need `LIMOPS_API_KEY`.

## Commands

```bash
uv sync                                  # install
uv run --env-file .env.local pytest      # test
uv run ruff check . && uv run ruff format .
```

`uv run src/agent.py console` talks through the microphone, so leave it to the developer.

## Rules

- LimOps is a speech-to-speech model: it detects turns, transcribes, thinks and speaks. Don't add an
  STT, TTS, VAD or turn detector to the session.
- `session.say()` speaks a text as written. `session.generate_reply()` lets the model choose its words.
- The agent is heard, not read. Ask for short replies in the instructions, without lists or formatting.
- A function's name, docstring and parameters are what the model sees. Return a short text that tells it
  what happened, errors included.
- Call `context.disallow_interruptions()` before an action that can't be undone.
- When you change what the agent does, add a test that has it do so.
- Never commit `.env.local`. If a key is missing, ask the developer.

## Documentation

- LimOps Realtime API: https://www.limops.net/api/docs/realtime
- LiveKit Agents: https://docs.livekit.io/agents/. It changes often, so check it rather than rely on
  memory.
