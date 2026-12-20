import os
from datetime import date

import pytest
from livekit.agents import AgentSession, utils
from livekit.plugins import limops

from agent import LANGUAGE, Receptionist

talks_to_limops = pytest.mark.skipif(
    not os.environ.get("LIMOPS_API_KEY"), reason="LIMOPS_API_KEY isn't set"
)


def test_the_agent_knows_the_date():
    assert f"{date.today():%B %d, %Y}" in Receptionist().instructions


@talks_to_limops
async def test_the_opening_hours_come_from_the_tool():
    async with (
        utils.http_context.open(),
        AgentSession(llm=limops.realtime.RealtimeModel(language=LANGUAGE)) as session,
    ):
        await session.start(Receptionist())
        result = await session.run(user_input="What are your opening hours?")

    result.expect.contains_function_call(name="get_opening_hours")


@talks_to_limops
async def test_nothing_is_booked_without_the_details():
    async with (
        utils.http_context.open(),
        AgentSession(llm=limops.realtime.RealtimeModel(language=LANGUAGE)) as session,
    ):
        await session.start(Receptionist())
        result = await session.run(user_input="I would like to book a table, please.")

    assert not [e for e in result.events if e.type == "function_call"]
