from fastapi import FastAPI, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import Optional
import asyncio
import os

from browser_use import Agent, Browser, ChatBrowserUse
from dotenv import load_dotenv
try:
    from request import VisaApplicationData
except ImportError:
    from api.request import VisaApplicationData

load_dotenv()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

app = FastAPI(
    title="Browser Use API",
    description="API for running browser automation tasks",
    version="1.0.0",
)

# Store task status
task_status = {}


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


def generate_visa_task(data: VisaApplicationData) -> str:
    """Generate the visa application task prompt from request data"""
    return f"""
## Task: Denmark Visa Application - Complete Form Fill

### Step 1: Login
1. Navigate to https://applyvisa.um.dk/NVP.App/login
2. Click on Login button
3. Enter credentials:
   - Username: chandanaramesh.6683@gmail.com
   - Password: RameshKCC@6683
4. If CAPTCHA or 2FA appears, pause and ask user to complete it

### Step 2: Start Application
1. Select application city: Dublin
2. Proceed to Personal Information page

### Step 3: Fill Personal Information Form
Use the following passport details:

**Document Type:** {data.passportType}
**Country of Issue:** {data.passportNationality}

**Personal Details:**
- Surname: {data.passportSurname}
- Given Name: {data.passportFirstName}
- Date of Birth: {data.passportDateOfBirth}
- Sex: {data.passportSex}
- Nationality: {data.passportNationality}
- Place of Birth: {data.passportPlaceOfBirth}, {data.passportCountryOfBirth}

**Passport Details:**
- Passport Number: {data.passportNumber}
- Date of Issue: {data.passportDateOfIssue}
- Date of Expiry: {data.passportDateOfExpiry}
- Issuing Authority: {data.passportIssuingAuthority}

**IRP Card Details:**
- IRP Card Number: {data.irpCardNumber}
- Registration Number: {data.irpRegistrationNumber}
- Stamp Type: {data.irpStampType}
- Card Expiry: {data.irpCardExpiry}
- Date of Issue: {data.irpDateOfIssue}
- Place of Issue: {data.irpPlaceOfIssue}

### Step 4: Fill Travel Details (if applicable)
**Flight Information:**
- Booking Reference: {data.flightBookingReference or 'N/A'}
- Passenger Name: {data.flightPassengerName or 'N/A'}
- Departure Date: {data.flightDepartureDate or 'N/A'}
- Departure Airport: {data.flightDepartureAirport or 'N/A'} ({data.flightDepartureCity or 'N/A'})
- Destination Airport: {data.flightDestinationAirport or 'N/A'} ({data.flightDestinationCity or 'N/A'}, {data.flightDestinationCountry or 'N/A'})
- Return Date: {data.flightReturnDate or 'N/A'}
- Airline: {data.flightAirline or 'N/A'}
- Duration of Stay: {data.durationOfStay or 'N/A'}

### Step 5: Fill Financial Details (if applicable)
**Bank Statement:**
- Account Holder: {data.bankAccountHolder or 'N/A'}
- Bank Name: {data.bankName or 'N/A'}
- Bank Address: {data.bankAddress or 'N/A'}
- IBAN: {data.bankIBAN or 'N/A'}
- Statement Period: {data.bankStatementPeriod or 'N/A'}
- Opening Balance: {data.bankOpeningBalance or 'N/A'}
- Closing Balance: {data.bankClosingBalance or 'N/A'}

### Step 6: Tick Required Checkbox
Find and tick any declaration/confirmation checkbox on the page

### Step 7: Proceed and Report
After completing the form sections, STOP and tell me:
- What page you are now on
- What information is being requested next
- Summary of all fields filled so far
- Any fields that could not be filled or had issues

### Rules:
- If any field is unclear or has unexpected options, pause and ask me
- If date format is different, convert accordingly (DD/MM/YYYY or select from dropdowns)
- If a dropdown doesn't have an exact match, select the closest option and note it
"""


async def run_visa_agent_task(task_id: str, headless: bool, max_steps: int, data: VisaApplicationData):
    """Background task to run the visa agent"""
    try:
        task_status[task_id] = {"status": "running", "result": None, "error": None}

        llm = ChatBrowserUse()
        browser = Browser(headless=headless)

        task_prompt = generate_visa_task(data)

        agent = Agent(
            task=task_prompt,
            llm=llm,
            browser=browser,
            use_thinking=True,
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
    import uuid
    task_id = str(uuid.uuid4())

    # Start the agent in the background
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
