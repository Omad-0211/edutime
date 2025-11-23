import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    ADMIN_ID = int(os.getenv("ADMIN_ID", 0))
    CHANNEL_USERNAME = os.getenv("CHANNEL_USERNAME", "@edutime_channel")
    VOTING_END_DATE = os.getenv("VOTING_END_DATE", "2024-12-31 23:59:59")
    DB_NAME = os.getenv("DB_NAME", "edutime_votes.db")

config = Config()