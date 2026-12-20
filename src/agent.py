"""A restaurant receptionist that speaks through the LimOps Realtime API."""

import logging
from datetime import date

from dotenv import load_dotenv
from livekit.agents import (
    Agent,
    AgentServer,
    AgentSession,
    JobContext,
    RunContext,
    cli,
    function_tool,
)
from livekit.plugins import limops

logger = logging.getLogger("agent")

load_dotenv(".env.local")

# The language of the conversation, and a greeting in that language
LANGUAGE = "en"
GREETING = "Blue Harbor, hello! How can I help you?"

INSTRUCTIONS = """\
You answer the phone for Blue Harbor, a seafood restaurant. Today is {today}.

- Keep your replies to one or two short sentences, and ask one question at a time.
- To book a table, you need the date, the time, the number of guests and a name.
- Repeat these details and wait for the caller to confirm before you book.
- Only say that a table is booked once the tool has confirmed it.
- If you don't know something, say so.
"""


class Receptionist(Agent):
    def __init__(self) -> None:
        super().__init__(instructions=INSTRUCTIONS.format(today=f"{date.today():%A, %B %d, %Y}"))

    async def on_enter(self) -> None:
        # Spoken as written. To let the model choose its words instead:
        # await self.session.generate_reply(instructions="Greet the caller.")
        await self.session.say(GREETING)

    @function_tool
    async def get_opening_hours(self, context: RunContext) -> str:
        """Get the opening hours of the restaurant."""
        return "Every day, 12:00 to 14:30 and 19:00 to 22:30."

    @function_tool
    async def book_table(
        self, context: RunContext, day: str, time: str, guests: int, name: str
    ) -> str:
        """Book a table, once the caller has confirmed the details.

        Args:
            day: The date, as YYYY-MM-DD.
            time: The time, as HH:MM.
            guests: The number of guests.
            name: The name for the booking.
        """
        # A booking can't be undone, so the caller can't interrupt it
        context.disallow_interruptions()
        logger.info("booking a table", extra={"day": day, "time": time, "guests": guests})
        # Call your booking system here
        return f"Booked: {guests} guests on {day} at {time}, under the name {name}."


server = AgentServer()


@server.rtc_session(agent_name="limops-receptionist")
async def receptionist(ctx: JobContext) -> None:
    # LimOps detects turns, transcribes the caller, runs the model and speaks, so the
    # session needs no STT, TTS or turn detector. It reads LIMOPS_API_KEY.
    session = AgentSession(
        llm=limops.realtime.RealtimeModel(voice="limops", language=LANGUAGE),
    )
    await session.start(agent=Receptionist(), room=ctx.room)
    await ctx.connect()


if __name__ == "__main__":
    cli.run_app(server)
