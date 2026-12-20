# LimOps starter for LiveKit Agents

A voice agent to build on, made with [LiveKit Agents](https://docs.livekit.io/agents/) and the
[LimOps Realtime API](https://www.limops.net/api/docs/realtime).

The agent is the receptionist of a restaurant: it greets the caller, gives the opening hours and books a
table. LimOps listens, thinks and speaks over one connection, so there is no speech-to-text, language
model or text-to-speech service to set up.

## Get started

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/).
2. [Create a LimOps account](https://www.limops.net/inscription), then
   [an API key](https://www.limops.net/settings/api-tokens) with the `voiceai:realtime` scope, which
   isn't granted by default.
3. Create your project with **Use this template** at the top of this page, or clone the repository.
4. Install the dependencies and create your `.env.local` file:

   ```bash
   uv sync
   cp .env.example .env.local
   ```

5. Set `LIMOPS_API_KEY` in `.env.local`, then talk to the agent in your terminal, with a headset:

   ```bash
   uv run src/agent.py console
   ```

## Make it yours

Everything is in [`src/agent.py`](src/agent.py):

| To change | Edit |
| --- | --- |
| What the agent does | `INSTRUCTIONS` |
| What it says first | `GREETING` |
| The language it starts in | `LANGUAGE`, with one of the [supported languages](https://www.limops.net/api/docs/realtime). The agent follows the caller if they speak another one. |
| Its voice | `voice` |
| What it can do | The functions. Their name, description and parameters tell the model when and how to call them. |

The booking is a placeholder: `book_table` confirms every table without saving anything. Call your
booking system there.

If you use a coding agent, [`AGENTS.md`](AGENTS.md) tells it how the project works.

## Connect it to LiveKit

To reach the agent from a web page, a mobile app or a phone number, set `LIVEKIT_URL`,
`LIVEKIT_API_KEY` and `LIVEKIT_API_SECRET` in `.env.local`. They come from your
[LiveKit Cloud](https://cloud.livekit.io/) project or your own LiveKit server. Then run:

```bash
uv run src/agent.py dev
```

The agent is registered as `limops-receptionist`, and joins the rooms that
[ask for it by name](https://docs.livekit.io/agents/server/agent-dispatch/). The quickest way to try it
is the [Agent Console](https://docs.livekit.io/testing/agent-console/). Next, add a
[frontend](https://docs.livekit.io/frontends/) or a [phone number](https://docs.livekit.io/telephony/).

## Test it

```bash
uv run pytest
```

The tests that check what the agent answers talk to LimOps, and are skipped if `LIMOPS_API_KEY` isn't
in your environment. To run them too:

```bash
uv run --env-file .env.local pytest
```

GitHub runs the tests on every change. Add `LIMOPS_API_KEY` to the secrets of your repository to include
these.

## Deploy it

Build the image and run it on your server:

```bash
docker build -t my-agent .
docker run --env-file .env.local my-agent
```

The agent connects to LiveKit by itself, so it needs no open port. To host it on LiveKit Cloud instead,
see [their guide](https://docs.livekit.io/deploy/agents/).

Keep your API keys on your server: never put them in a web page or a mobile app.

## License

[MIT](LICENSE). Based on LiveKit's starter, whose license is in
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
