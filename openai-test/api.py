import os
from typing import Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI, OpenAIError



class ChatRequest(BaseModel):
    message: str
    system_prompt: Optional[str] = "あなたは有能な日本語アシスタントです。簡潔に回答してください。"



class ChatResponse(BaseModel):
    reply: str



api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("環境変数 OPENAI_API_KEY が設定されていません。")

client = OpenAI(api_key=api_key)

app = FastAPI(title="Simple Chat API", version="0.1.0")



@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    """
    OpenAI API を呼び出してシンプルなチャット応答を返すエンドポイント。
    """
    try:
        completion = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {"role": "system", "content": request.system_prompt},
                {"role": "user", "content": request.message},
            ],
        )
    except OpenAIError as e:
        raise HTTPException(status_code=500, detail=f"OpenAI API error: {e}") from e

    reply = completion.choices[0].message.content or ""
    return ChatResponse(reply=reply.strip())