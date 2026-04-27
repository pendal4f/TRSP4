from __future__ import annotations

from itertools import count
from threading import Lock
from typing import Any

from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.responses import JSONResponse
from pydantic import ValidationError

from .exceptions import CustomExceptionA, CustomExceptionB
from .schemas import ErrorResponse, UserIn, UserOut, ValidatedUser

app = FastAPI(title="TRSP4 KR4")

# ----------------------------
# In-memory users storage (11.2)
# ----------------------------
db: dict[int, dict[str, Any]] = {}

_id_seq = count(start=1)
_id_lock = Lock()


def reset_users_state() -> None:
    global _id_seq
    db.clear()
    _id_seq = count(start=1)


def next_user_id() -> int:
    with _id_lock:
        return next(_id_seq)


@app.post("/users", response_model=UserOut, status_code=201)
def create_user(user: UserIn):
    user_id = next_user_id()
    db[user_id] = user.model_dump()
    return {"id": user_id, **db[user_id]}


@app.get("/users/{user_id}", response_model=UserOut)
def get_user(user_id: int):
    if user_id not in db:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user_id, **db[user_id]}


@app.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int):
    if db.pop(user_id, None) is None:
        raise HTTPException(status_code=404, detail="User not found")
    return Response(status_code=204)


# ----------------------------
# Custom exceptions + handlers (10.2)
# ----------------------------
@app.exception_handler(CustomExceptionA)
def handle_custom_a(_: Request, exc: CustomExceptionA):
    payload = ErrorResponse(error="CustomExceptionA", detail=exc.detail).model_dump()
    return JSONResponse(status_code=418, content=payload)


@app.exception_handler(CustomExceptionB)
def handle_custom_b(_: Request, exc: CustomExceptionB):
    payload = ErrorResponse(error="CustomExceptionB", detail=exc.detail).model_dump()
    return JSONResponse(status_code=409, content=payload)


@app.get("/demo/a", response_model=None)
def demo_a(trigger: bool = True):
    if trigger:
        raise CustomExceptionA(detail="A was triggered")
    return {"ok": True}


@app.get("/demo/b", response_model=None)
def demo_b(found: bool = False):
    if not found:
        raise CustomExceptionB(detail="Resource not found")
    return {"ok": True}


# ----------------------------
# Validation + validation error handler (11.1)
# ----------------------------
@app.exception_handler(ValidationError)
def handle_pydantic_validation(_: Request, exc: ValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "error": "ValidationError",
            "detail": exc.errors(),
        },
    )


@app.post("/validate-user")
def validate_user(user: ValidatedUser):
    return {"ok": True, "user": user.model_dump()}

