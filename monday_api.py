from fastapi import FastAPI

app=FastAPI()

#1.HomePage
@app.get("/")
def home():
    return {"message":"My First API APP !"}

#2.Get user by id (Path parameter)
@app.get("/user/{user_id}")
def get_user(user_id: int):
    return {
        "user_id": user_id,
        "name": f"user {user_id}",
        "active": True
            }
# 3. Search items with filters (query parameters)
@app.get("/items")
def search_items(q: str=" ",limit: int=10):
    return{
        "search":q,
        "limit":limit,
        "results":[f"Item matching '{q}' " ] if q else []
    }