import asyncio
import os

os.environ["GOOGLE_API_KEY"] = "Your_API_KEY"

from google.adk.runners import Runner # type: ignore
from google.adk.sessions import InMemorySessionService # type: ignore
from google.genai import types # type: ignore

from agent.manager import manager_agent

APP_NAME = "project_manager"

USER_ID = "user"

SESSION_ID = "session"


async def main():

    session_service = InMemorySessionService()

    await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID,
    )

    runner = Runner(
        app_name=APP_NAME,
        agent=manager_agent,
        session_service=session_service,
    )

    print("=" * 50)
    print("AI SOFTWARE PROJECT MANAGER")
    print("=" * 50)

    while True:

        user = input("\nYou : ")

        if user.lower() == "exit":
            break

        message = types.Content(
            role="user",
            parts=[types.Part(text=user)]
        )

        async for event in runner.run_async(
            user_id=USER_ID,
            session_id=SESSION_ID,
            new_message=message,
        ):
            if event.is_final_response():
                print("\nAgent:")
                print(event.content.parts[0].text)


if __name__ == "__main__":
    asyncio.run(main())