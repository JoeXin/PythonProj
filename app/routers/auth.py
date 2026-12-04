import jwt
from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, HTTPException

from app.config import SECRET_KEY
from app.schemas import LoginIn

router = APIRouter(tags=["登录"])

@router.post("/login")
def login(body: LoginIn):
    if body.username != "admin" or body.password != "123456":
        raise HTTPException(status_code=401, detail="账号或密码错误")
    payload = {
        "sub": body.username,
        "exp": datetime.now(timezone.utc) + timedelta(hours=2),
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    return {"access_token": token, "token_type": "bearer"}