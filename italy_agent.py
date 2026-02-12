import asyncio
import os
from pathlib import Path

from browser_use import Agent, Browser, ChatAnthropic
from dotenv import load_dotenv
from prompts import build_task_prompt

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

# --- Applicant data (swap per-applicant) ---
APPLICANT = {
    "surname": "RAMESH",
    "given_name": "CHANDANA",
    "dob": "10/11/1997",
    "sex": "Female",
    "nationality": "Indian",
    "place_of_birth": "CHITRADURGA, KARNATAKA",
    "passport_number": "Z8145983",
    "passport_issue_date": "03/12/2024",
    "passport_expiry_date": "02/12/2034",
    "passport_place_of_issue": "BENGALURU",
    "father_name": "gcedwjcb yvce",
    "mother_name": "cwdjbc cdgcwu",
    "marital_status": "Single",
    "address": "Apartment 118, Westland Square, Pearse Street",
    "city": "Dublin",
    "postal_code": "D02HX98",
    "country": "Ireland",
    "phone": "+353 861678282",
    "email": "chandanaramesh.6683@gmail.com",
    "employer_name": "Microsoft",
    "employer_address": "One Microsoft Place, Leopardstown, Dublin, Ireland",
    "employer_postal_code": "D18HY56",
    "employer_country": "Ireland",
    "employer_phone": "+353 87630968",
    "occupation": "Computer Expert",
    "travel_doc_passport_number": "Z8555623",
    "travel_doc_issue_date": "05/11/2024",
    "travel_doc_expiry_date": "09/10/2034",
    "travel_doc_place_of_issue": "BENGALURU",
    "previous_passport_number": "N7589871",
    "previous_passport_issue_date": "25/02/2016",
    "previous_passport_place_of_issue": "BANGALORE",
}


def on_step(browser_state, agent_output, step_num):
    print(f"[Step {step_num}] {agent_output.current_state.next_goal}")


async def main():
    llm = ChatAnthropic(model="claude-sonnet-4-5-20250929", temperature=0.0)
    fallback_llm = ChatAnthropic(model="claude-haiku-4-5-20251001", temperature=0.0)

    browser = Browser(
        headless=False,
        allowed_domains=["applyvisa.um.dk"],
    )

    sensitive_data = {
        "applyvisa.um.dk": {
            "username": os.getenv("VISA_USERNAME"),
            "password": os.getenv("VISA_PASSWORD"),
        }
    }

    agent = Agent(
        task=build_task_prompt(APPLICANT),
        llm=llm,
        fallback_llm=fallback_llm,
        browser=browser,
        sensitive_data=sensitive_data,
        available_file_paths=[
            str(BASE_DIR / "passport_data.json"),
        ],
        use_thinking=True,
        use_judge=True,
        max_failures=5,
        generate_gif=True,
        save_conversation_path=str(BASE_DIR / "conversation.json"),
        register_new_step_callback=on_step,
    )

    result = await agent.run()
    print("\n--- Result ---")
    print(result.final_result())


if __name__ == "__main__":
    asyncio.run(main())
