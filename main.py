import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import phonenumbers
from phonenumbers import NumberParseException, PhoneNumberFormat, geocoder, carrier, timezone

app = FastAPI(
    title="Number Info API",
    description="Returns basic numbering-plan metadata. It does not identify the owner or track a phone.",
    version="1.0.0",
)

# For production, replace "*" with your app's actual origin if it has one.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

class LookupRequest(BaseModel):
    number: str = Field(..., min_length=3, max_length=30, description="Phone number, preferably with country code (e.g. +14155552671)")
    default_region: str | None = Field(default=None, min_length=2, max_length=2, description="ISO country code if number has no + prefix, e.g. IN")

@app.get("/")
def home():
    return {"name": "Number Info API", "status": "online", "docs": "/docs"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/api/lookup")
def lookup(payload: LookupRequest):
    raw = payload.number.strip()
    try:
        parsed = phonenumbers.parse(raw, payload.default_region)
    except NumberParseException as exc:
        raise HTTPException(status_code=400, detail=f"Could not parse number: {exc}")

    possible = phonenumbers.is_possible_number(parsed)
    valid = phonenumbers.is_valid_number(parsed)

    return {
        "input": raw,
        "international_format": phonenumbers.format_number(parsed, PhoneNumberFormat.INTERNATIONAL),
        "national_format": phonenumbers.format_number(parsed, PhoneNumberFormat.NATIONAL),
        "e164": phonenumbers.format_number(parsed, PhoneNumberFormat.E164),
        "country_calling_code": parsed.country_code,
        "region_code": phonenumbers.region_code_for_number(parsed),
        "possible_number": possible,
        "valid_number": valid,
        "number_type": str(phonenumbers.number_type(parsed)).replace("PhoneNumberType.", ""),
        "carrier_from_numbering_data": carrier.name_for_number(parsed, "en") or None,
        "geographic_description": geocoder.description_for_number(parsed, "en") or None,
        "time_zones": list(timezone.time_zones_for_number(parsed)),
        "privacy_note": "This is numbering-plan metadata only. It does not reveal the subscriber's identity, live location, address, or private records."
    }
