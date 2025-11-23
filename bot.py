import asyncio
import logging
from loader import dp, bot
from handlers.start import dp
from services.services import db

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def main():
    logger.info("EDUTIME Bot ishga tushmoqda...")
    
    await db.init_db()
    logger.info("Ma'lumotlar bazasi ishga tushirildi")
    
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot to'xtatildi")