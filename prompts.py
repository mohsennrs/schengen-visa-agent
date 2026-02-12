from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from api.request import VisaApplicationData


def build_task_prompt(data: dict) -> str:
    return f"""\
## Task: Denmark Visa Application - Complete Form Fill

### Step 1: Login
1. Navigate to https://applyvisa.um.dk/NVP.App/login
2. Click on Login button
3. Enter credentials using the provided sensitive_data for applyvisa.um.dk
4. If CAPTCHA or 2FA appears, pause and ask user to complete it

### Step 2: Start Application
1. Select application city: Dublin
2. Proceed to Personal Information page

### Step 3: Fill Personal Information Form
Use the following passport details:

**Document Type:** Passport
**Country of Issue:** India (IND)

**Personal Details:**
- Surname: {data["surname"]}
- Given Name: {data["given_name"]}
- Date of Birth: {data["dob"]}
- Sex: {data["sex"]}
- Nationality: {data["nationality"]}
- Place of Birth: {data["place_of_birth"]}

**Passport Details:**
- Passport Number: {data["passport_number"]}
- Date of Issue: {data["passport_issue_date"]}
- Date of Expiry: {data["passport_expiry_date"]}
- Place of Issue: {data["passport_place_of_issue"]}

**Family Details:**
- Father's Name: {data["father_name"]}
- Mother's Name: {data["mother_name"]}
- Marital Status: {data["marital_status"]} (select this option)

**Current Address (Ireland):**
- Address: {data["address"]}
- City: {data["city"]}
- Postal Code: {data["postal_code"]}
- Country: {data["country"]}
- Phone: {data["phone"]}
- Email: {data["email"]}

### Step 4: Tick Required Checkbox
Find and tick any declaration/confirmation checkbox on the page

### Step 5: Proceed to Next Section
Click proceed/next/continue button

### Step 6: Employment Section
- If asked "Do you work?" → Select YES
- If asked "Do you go to school?" → Select NO

Fill in employment details:
- Occupation Type: {data["occupation"]} (or IT Professional/IT Specialist if not available)
- Employer Name: {data["employer_name"]}
- Employer Address: {data["employer_address"]}
- Employer Postal Code: {data["employer_postal_code"]}
- Employer Country: {data["employer_country"]}
- Employer Contact Number: {data["employer_phone"]}

Proceed to next section after completing employment details.

### Step 7: Travel Document Section
- Travel Document Type: Ordinary Passport
- Passport Number: {data["travel_doc_passport_number"]}
- Country of Issue: India
- Date of Issue: {data["travel_doc_issue_date"]}
- Date of Expiry: {data["travel_doc_expiry_date"]}
- Place of Issue: {data["travel_doc_place_of_issue"]}
- Issued By: Republic of India / Government of India (select appropriate option)

If asked about previous passports:
- Previous Passport: Yes
- Previous Passport Number: {data["previous_passport_number"]}
- Previous Passport Date of Issue: {data["previous_passport_issue_date"]}
- Previous Passport Place of Issue: {data["previous_passport_place_of_issue"]}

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
"""


def generate_visa_task(data: VisaApplicationData) -> str:
    """Generate the visa application task prompt from request data"""
    return f"""\
## Task: Denmark Visa Application - Complete Form Fill

### Step 1: Login
1. Navigate to https://applyvisa.um.dk/NVP.App/login
2. Click on Login button
3. Enter credentials using the provided sensitive_data for applyvisa.um.dk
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
