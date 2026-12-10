import uuid

from fastapi import APIRouter, Request

from app.templates import templates

router = APIRouter()

@router.get("/users/search")
async def user_search(request: Request):

    users = []

    for i in range(1, 100):
        users.append({"no": str(i), "uid": uuid.uuid4(), "name": f"ユーザー{i}", "tag": f"TAG{i}"})

    return templates.TemplateResponse(
        request=request,
        name="partial/userrecord.html",
        context = {
            "users" : users
        },
    )