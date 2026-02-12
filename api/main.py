import asyncio
import os
import uuid
from pathlib import Path

from browser_use import Agent, Browser, ChatBrowserUse
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

try:
    from request import VisaApplicationData
except ImportError:
    from api.request import VisaApplicationData

from prompts import generate_visa_task

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

app = FastAPI(
    title="Browser Use API",
    description="API for running browser automation tasks",
    version="1.0.0",
)

# Store task status
task_status: dict[str, dict] = {}


class TaskRequest(BaseModel):
    task: str
    headless: bool = True
    max_steps: int = 100


class TaskResponse(BaseModel):
    success: bool
    result: Optional[str] = None
    error: Optional[str] = None


class AsyncTaskResponse(BaseModel):
    task_id: str
    status: str
    message: str


def on_step(browser_state, agent_output, step_num):
    print(f"[Step {step_num}] {agent_output.current_state.next_goal}")


def _build_sensitive_data() -> dict:
    return {
        "applyvisa.um.dk": {
            "username": os.getenv("VISA_USERNAME"),
            "password": os.getenv("VISA_PASSWORD"),
        }
    }


@app.get("/")
async def root():
    return {"message": "Browser Use API is running"}


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.post("/run-task", response_model=TaskResponse)
async def run_task(request: TaskRequest):
    """Run a browser automation task"""
    try:
        llm = ChatBrowserUse()
        browser = Browser(headless=request.headless)

        agent = Agent(
            task=request.task,
            llm=llm,
            browser=browser,
        )

        result = await agent.run(max_steps=request.max_steps)

        return TaskResponse(
            success=result.is_successful() or False,
            result=result.final_result(),
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


async def run_visa_agent_task(task_id: str, headless: bool, max_steps: int, data: VisaApplicationData):
    """Background task to run the visa agent"""
    try:
        task_status[task_id] = {"status": "running", "result": None, "error": None}

        llm = ChatBrowserUse()
        fallback_llm = ChatBrowserUse()

        browser = Browser(
            headless=headless,
            allowed_domains=["applyvisa.um.dk"],
        )

        agent = Agent(
            task=generate_visa_task(data),
            llm=llm,
            fallback_llm=fallback_llm,
            browser=browser,
            sensitive_data=_build_sensitive_data(),
            use_thinking=True,
            use_judge=True,
            max_failures=5,
            generate_gif=True,
            save_conversation_path=str(BASE_DIR / "conversation.json"),
            register_new_step_callback=on_step,
        )

        result = await agent.run(max_steps=max_steps)

        task_status[task_id] = {
            "status": "completed",
            "success": result.is_successful() or False,
            "result": result.final_result(),
            "error": None,
        }
    except Exception as e:
        task_status[task_id] = {
            "status": "failed",
            "success": False,
            "result": None,
            "error": str(e),
        }


@app.post("/run-visa-agent", response_model=AsyncTaskResponse)
async def run_visa_agent(
    data: VisaApplicationData,
    headless: bool = False,
    max_steps: int = 150,
):
    """Start the Denmark Visa Application agent (non-blocking)"""
    task_id = str(uuid.uuid4())

    asyncio.create_task(run_visa_agent_task(task_id, headless, max_steps, data))

    return AsyncTaskResponse(
        task_id=task_id,
        status="started",
        message="Visa agent started successfully. Use /task-status/{task_id} to check progress.",
    )


@app.get("/task-status/{task_id}")
async def get_task_status(task_id: str):
    """Get the status of a running task"""
    if task_id not in task_status:
        raise HTTPException(status_code=404, detail="Task not found")
    return task_status[task_id]


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
