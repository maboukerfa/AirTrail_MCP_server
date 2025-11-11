from clients.airtrail import AirtrailClient
from typing import Optional


class AirtrailTools:
    def __init__(self, mcp):
        self.mcp = mcp
        self.airtrail_client = AirtrailClient()
        self._register_tools()

    def _register_tools(self):
        @self.mcp.tool()
        def list_flights():
            """List all flights from Airtrail"""
            return self.airtrail_client.get_flights()

        @self.mcp.tool()
        def get_flight_itinerary(flight_number: str):
            """Retrieve flight itinerary information including departure and arrival ICAO airport codes for a specific flight number. Returns airport codes in ICAO format. """
            return self.airtrail_client.get_flight_itinerary(
                flight_number=flight_number
            )

        @self.mcp.tool()
        def add_flight(
            departure_airport_icao_code: str,
            arrival_airport_icao_code: str,
            departure: str,
            departureTime: Optional[str] = None,
            seats: Optional[list] = None,
        ):

            if seats is None:
                seats = [{"userId": self.airtrail_client.user_id}]

            flight_data = {
                "from": departure_airport_icao_code,
                "to": arrival_airport_icao_code,
                "departure": departure,
                "departureTime": departureTime,
                "seats": seats,
            }
            
            return self.airtrail_client.add_flight(flight_data)
