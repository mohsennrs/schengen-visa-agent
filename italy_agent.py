from browser_use import Agent, Browser, ChatGoogle
from dotenv import load_dotenv
import asyncio
import os

load_dotenv()

# Base directory for file paths
BASE_DIR = "/home/mohsen/code/browser-use"

async def main():
    llm = ChatGoogle(model="gemini-2.0-flash", temperature=0.0)

    browser = Browser(
        headless=False,  # Show browser so you can see the login
    )

    agent = Agent(
        task=f"""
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

**Document Type:** Passport
**Country of Issue:** India (IND)

**Personal Details:**
- Surname: RAMESH
- Given Name: CHANDANA
- Date of Birth: 10/11/1997 (format as required by form - 9 December 1994)
- Sex: Female
- Nationality: Indian
- Place of Birth: CHITRADURGA, KARNATAKA

**Passport Details:**
- Passport Number: Z8145983
- Date of Issue: 03/12/2024 (3 December 2024)
- Date of Expiry: 02/12/2034 (2 December 2034)
- Place of Issue: BENGALURU

**Family Details:**
- Father's Name: gcedwjcb yvce
- Mother's Name: cwdjbc cdgcwu
- Marital Status: Single (select this option)

**Current Address (Ireland):**
- Address: Apartment 118, Westland Square, Pearse Street
- City: Dublin
- Postal Code: D02HX98
- Country: Ireland
- Phone: +353 861678282
- Email: chandanaramesh.6683@gmail.com

### Step 4: Tick Required Checkbox
Find and tick any declaration/confirmation checkbox on the page

### Step 5: Proceed to Next Section
Click proceed/next/continue button

### Step 6: Employment Section
- If asked "Do you work?" → Select YES
- If asked "Do you go to school?" → Select NO

Fill in employment details:
- Occupation Type: Computer Expert (or IT Professional/IT Specialist if Computer Expert not available)
- Employer Name: Microsoft
- Employer Address: One Microsoft Place, Leopardstown, Dublin, Ireland
- Employer Postal Code: D18HY56
- Employer Country: Ireland
- Employer Contact Number: +353 87630968

Proceed to next section after completing employment details.

### Step 7: Travel Document Section
Fill using the passport details provided earlier:

- Travel Document Type: Ordinary Passport
- Passport Number: Z8555623
- Country of Issue: India
- Date of Issue: 05/11/2024 (3 December 2024)
- Date of Expiry: 09/10/2034 (2 December 2034)
- Place of Issue: BENGALURU
- Issued By: Republic of India / Government of India (select appropriate option)

If asked about previous passports:
- Previous Passport: Yes
- Previous Passport Number: N7589871
- Previous Passport Date of Issue: 25/02/2016 (25 February 2016)
- Previous Passport Place of Issue: BANGALORE

### Step 8: Pause and Report
After completing the travel document section, STOP and tell me:
- What page you are now on
- What information is being requested next
- Summary of all fields filled so far
- Any fields that could not be filled or had issues

### Rules:
- Do not proceed beyond the travel document section without my confirmation
- If any field is unclear or has unexpected options, pause and ask me
- If date format is different, convert accordingly (DD/MM/YYYY or select from dropdowns)
- If a dropdown doesn't have an exact match, select the closest option and note it
        """,
        llm=llm,
        browser=browser,
        available_file_paths=[
            f"{BASE_DIR}/passport_data.json",
            f"{BASE_DIR}/.env",
        ],
        use_thinking=True,  # Enable explicit reasoning steps
    )

    result = await agent.run()
    print("\n--- Result ---")
    print(result.final_result())

if __name__ == "__main__":
    asyncio.run(main())
