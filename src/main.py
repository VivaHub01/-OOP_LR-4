from fastapi import FastAPI
from contextlib import asynccontextmanager

from src.db.db import get_async_session


async def lifespan(app: FastAPI):
    print(f'server is starting ...')
    async for session in get_async_session():
        yield
    print(f'server is stopped')

app = FastAPI(lifespan=lifespan)