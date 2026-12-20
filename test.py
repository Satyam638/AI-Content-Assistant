
import asyncio
import selectors

from sqlalchemy import text
from databases.connection import engine


async def test_connection():

    async with engine.connect() as connection:

        result = await connection.execute(
            text("SELECT version()")
        )

        print("Database connected successfully!")
        print(result.scalar())


if __name__ == "__main__":
    asyncio.run(
        test_connection(),
        loop_factory=lambda: asyncio.SelectorEventLoop(
            selectors.SelectSelector()
        )
    )
