from dotenv import load_dotenv
from livekit import agents
from livekit.agents import (
    AgentSession,
    Agent,
    RoomInputOptions,
    ChatContext
)
from livekit.plugins import google, noise_cancellation

from Jarvis_prompts import instructions_prompt
from memory_loop import MemoryExtractor
from jarvis_reasoning import thinking_capability

load_dotenv()


class Assistant(Agent):
    def __init__(self, chat_ctx: ChatContext) -> None:
        super().__init__(
            chat_ctx=chat_ctx,
            instructions=instructions_prompt,
            llm=google.beta.realtime.RealtimeModel(
                voice="Charon"
            ),
            tools=[thinking_capability],
        )


async def entrypoint(ctx: agents.JobContext):
    session = AgentSession(
        preemptive_generation=True
    )

    chat_ctx = ChatContext(
        messages=session.history.items
    )

    await session.start(
        room=ctx.room,
        agent=Assistant(chat_ctx=chat_ctx),
        room_input_options=RoomInputOptions(
            noise_cancellation=noise_cancellation.BVC()
        ),
    )

    # Memory extraction AFTER conversation updates
    memory = MemoryExtractor()
    await memory.run(session.history.items)


if __name__ == "__main__":
    agents.cli.run_app(
        agents.WorkerOptions(
            entrypoint_fnc=entrypoint
        )
    )
