import os

from dotenv import load_dotenv

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from openai import AsyncOpenAI

from fastapi.responses import StreamingResponse

from pydantic import BaseModel

load_dotenv()

client = AsyncOpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Message(BaseModel):
    role: str
    content: str


class ChatIn(BaseModel):
    messages: list[Message]


async def token_stream(messages):

    stream = await client.chat.completions.create(
        model="gemma-4-E4B-it",
        messages=[m.model_dump() for m in messages],
        stream=True
    )

    async for chunk in stream:

        token = chunk.choices[0].delta.content or ""

        if token:
            yield f"data: {token}\n\n"

    yield "data: [DONE]\n\n"


@app.post("/api/chat")
async def chat(body: ChatIn):

    return StreamingResponse(
        token_stream(body.messages),
        media_type="text/event-stream"
    )