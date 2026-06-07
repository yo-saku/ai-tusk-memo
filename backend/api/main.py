from fastapi import FastAPI

from api.router import memos


app = FastAPI()

# ルーターを読み込む
app.include_router(memos.router)
