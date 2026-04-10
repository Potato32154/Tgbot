import asyncio
import logging
import os
from os import environ
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
from db.database import engine, Base
from middlewares.db import DbSessionMiddleware

load_dotenv()
TOKEN = os.getenv('BOT_TOKEN')
dp = Dispatcher()

async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def main():
    logging.basicConfig(level=logging.INFO)
    bot = Bot(token=TOKEN)
    dp.update.middleware(DbSessionMiddleware)
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
