import os
from dotenv import load_dotenv
from livekit import api, rtc
import asyncio
from openai import OpenAI

load_dotenv()

LIVEKIT_URL = os.getenv("LIVEKIT_URL")
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=OPENAI_API_KEY)

knowledge_base = {
    "what are your hours": "We are open from 9 AM to 6 PM every day.",
    "where is the salon located": "We are located at 123 Main Street.",
}

def generate_token(room_name="AI_LOOP", identity="SalonAssistant"):
    api_key = os.getenv("LIVEKIT_API_KEY")
    api_secret = os.getenv("LIVEKIT_API_SECRET")
    room_name = "AI_LOOP"

    token = api.AccessToken(api_key=api_key, api_secret=api_secret)
    token.identity = "SalonAI_Agent"   
    video_grant = api.VideoGrants(room_join=True)
    token.video = video_grant
    
    return token.to_jwt()

async def run_ai_agent():
    room = rtc.Room()
    token = generate_token()
    await room.connect(LIVEKIT_URL, token)

    print("✅ AI agent connected to LiveKit room and ready.")

    @room.on("participant_connected")
    def on_participant_connected(participant):
        print(f"👋 Customer joined: {participant.identity}")
    @room.on("track_subscribed")
    async def on_track_subscribed(track, publication, participant):
        print(f"🎧 Listening to {participant.identity}...")
        question = "Do you offer hair coloring?"

        print(f"Customer: {question}")
        response = handle_question(question)
        print(f"AI: {response}")
    await asyncio.sleep(600)

def handle_question(text):
    text = text.lower().strip()
    for key in knowledge_base:
        if key in text:
            return knowledge_base[key]
    create_help_request(text)
    return "Let me check with my supervisor and get back to you."

def create_help_request(question):
    print(f"📩 Help request created for supervisor: '{question}'")

if __name__ == "_main_":
    asyncio.run(run_ai_agent())