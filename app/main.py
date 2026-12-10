from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routes.init import routers

app = FastAPI(
    title="My Admin"
)

app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)

for router in routers:
    app.include_router(router)