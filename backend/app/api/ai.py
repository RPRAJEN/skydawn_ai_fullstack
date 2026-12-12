
# Step 1: Import required libraries

import os
from pathlib import Path

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv

from openai import (
    OpenAI,
    RateLimitError,
    APIConnectionError
)


# Step 2: Load the external .env file

PROJECT_ROOT = Path(__file__).resolve().parents[3]

load_dotenv(PROJECT_ROOT / ".env")


# Step 3: Read API key

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise RuntimeError("OPENAI_API_KEY not found in .env")


# Step 4: Create OpenAI client

client = OpenAI(api_key=api_key)


# Step 5: Create API router

router = APIRouter(
    prefix="/api/ai",
    tags=["AI Chatbot"]
)


# Step 6: Define request structure

class ChatRequest(BaseModel):

    question: str


# Step 7: Define AI instructions

instructions = """
You are SkyDawn Logistics AI Assistant.

Help users with:
1. Delivery management
2. Logistics operations
3. Delivery delays
4. Transportation
5. Parcel delivery

Explain everything in simple language.
"""


# Step 8: Create chatbot endpoint

@router.post("/chat")
def chat_with_ai(request: ChatRequest):

    try:
        response = client.responses.create(
            model="gpt-5.5",
            instructions=instructions,
            input=request.question
        )

        return {
            "success": True,
            "question": request.question,
            "answer": response.output_text
        }

    except RateLimitError:

        raise HTTPException(
            status_code=429,
            detail="AI API credits are exhausted. Check API billing."
        )

    except APIConnectionError:

        raise HTTPException(
            status_code=503,
            detail="Unable to connect to the AI service."
        )

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Something went wrong while generating the AI response."
        )
