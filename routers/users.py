from fastapi import APIRouter

router = APIRouter(
    prefix="/users",
    tags=["users"]
)

@router.get("/")
def get_all_users():
    return {"Users": ["User1", "User2"]}

@router.get("/{user_id}")
def get_user_id(user_id: int):
    return {"user_id": user_id}

