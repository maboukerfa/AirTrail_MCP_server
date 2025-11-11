from pydantic import BaseModel, Field, field_validator, validator
from typing import List, Optional, Literal


class SeatModel(BaseModel):
    """Model for individual seat data"""

    userId: str
    # guestName: Optional[str] = Field(None, description="Name of the guest if userId is not provided")


class FlightModel(BaseModel):
    """Model for flight data"""

    from_: str = Field(
        ...,
        alias="from",
        description="The ICAO a four-letter code assigned by the International Civil Aviation Organization to identify airports of the departure airport",
    )
    to: str = Field(..., description="The ICAO code of the arrival airport")
    departure: str = Field(..., description="The departure date in ISO 8601 format")
    departureTime: Optional[str] = Field(
        None, description="The departure time in HH:MM format"
    )
    seats: List[SeatModel] = Field(..., description="The seats on the flight")
