from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from agent import run_agent

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/chat")
async def chat(data: dict):

    user_query = data["message"]

    answer = run_agent(user_query)

    return {"response": answer}


@app.get("/tasks")
async def get_tasks_list():
    from tools import tasks
    return {"tasks": tasks}


@app.delete("/tasks/{index}")
async def delete_task(index: int):
    from tools import tasks
    if 0 <= index < len(tasks):
        removed = tasks.pop(index)
        return {"status": "success", "removed": removed}
    return {"status": "error", "message": "Index out of range"}


@app.post("/tasks/clear")
async def clear_tasks():
    from tools import tasks
    tasks.clear()
    return {"status": "success"}
