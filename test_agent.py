from browser_use import Agent, ChatBrowserUse
from dotenv import load_dotenv
import asyncio

load_dotenv()

async def main():
    llm = ChatBrowserUse()
    agent = Agent(
        task="Go to https://news.ycombinator.com and find the #1 post title",
        llm=llm,
    )
    result = await agent.run()
    print("\n--- Result ---")
    print(result.final_result())

if __name__ == "__main__":
    asyncio.run(main())
