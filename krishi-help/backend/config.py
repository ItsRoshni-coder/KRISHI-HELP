import os
from dotenv import load_dotenv
load_dotenv()
KEY=os.getenv('GEMINI_API_KEY','')
MODEL=os.getenv('GEMINI_MODEL','gemini-2.0-flash')
