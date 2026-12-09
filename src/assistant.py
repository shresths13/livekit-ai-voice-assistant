from dotenv import load_dotenv
from livekit import agents
from livekit.agents import Agent, AgentSession
from livekit.plugins import openai

load_dotenv()


class VoiceAssistant(Agent):
    def __init__(self):
        super().__init__(
            instructions=(
                "You are a helpful real-time AI voice assistant. "
                "Provide accurate, concise and conversational answers. "
                "Ask clarifying questions when necessary. "
                "Acknowledge uncertainty rather than inventing facts."
            )
        )


async def entrypoint(ctx: agents.JobContext):
    await ctx.connect()

    session = AgentSession(
        llm=openai.realtime.RealtimeModel(
            voice="alloy"
        )
    )

    await session.start(
        room=ctx.room,
        agent=VoiceAssistant()
    )

    await session.generate_reply(
        instructions="Greet the user and offer assistance."
    )


if __name__ == "__main__":
    agents.cli.run_app(
        agents.WorkerOptions(entrypoint_fnc=entrypoint)
    )
