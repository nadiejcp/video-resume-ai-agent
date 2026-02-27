from agent import AI_Agent
import subprocess
from dotenv import load_dotenv
import os

load_dotenv()

if __name__ == "__main__":
  agent = AI_Agent(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
    model=os.getenv("MODEL"),
    temperature=os.getenv("TEMPERATURE")
  )
  