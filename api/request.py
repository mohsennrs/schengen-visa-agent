from pydantic import BaseModel
from typing import Optional


class VisaApplicationData(BaseModel):
    # Passport fields
    passportSurname: str
    passportFirstName: str
    passportDateOfBirth: str
    passportPlaceOfBirth: str
    passportCountryOfBirth: str
    passportNationality: str
    passportSex: str
    passportNumber: str
    passportDateOfIssue: str
    passportDateOfExpiry: str
    passportIssuingAuthority: str
    passportType: str
   
    # IRP fields
    irpCardNumber: str
    irpRegistrationNumber: int
    irpSurname: Optional[str] = None
    irpForenames: Optional[str] = None
    irpSex: Optional[str] = None
    irpNationality: Optional[str] = None
    irpDateOfBirth: Optional[str] = None
    irpStampType: str
    irpCardExpiry: str
    irpDateOfIssue: str
    irpPlaceOfIssue: str
    irpPlaceOfBirth: Optional[str] = None
   
    # Flight fields
    flightBookingReference: Optional[str] = None
    flightPassengerName: Optional[str] = None
    flightDepartureDate: Optional[str] = None
    flightDepartureAirport: Optional[str] = None
    flightDepartureCity: Optional[str] = None
    flightDestinationAirport: Optional[str] = None
    flightDestinationCity: Optional[str] = None
    flightDestinationCountry: Optional[str] = None
    flightReturnDate: Optional[str] = None
    flightAirline: Optional[str] = None
    flightTotalPrice: Optional[str] = None
    durationOfStay: Optional[int] = None
   
    # Bank statement fields
    bankAccountHolder: Optional[str] = None
    bankName: Optional[str] = None
    bankAddress: Optional[str] = None
    bankIBAN: Optional[str] = None
    bankStatementPeriod: Optional[str] = None
    bankOpeningBalance: Optional[str] = None
    bankClosingBalance: Optional[str] = None
