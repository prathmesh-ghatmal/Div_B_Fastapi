from enum import Enum
from typing import Optional

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

app = FastAPI(title="Basic FastAPI Demo")


@app.get("/")
def test():
    return {"Hellooooooo this is the Main Page "}


@app.get("/health")
def health():
    return {"Server is Healthy"}