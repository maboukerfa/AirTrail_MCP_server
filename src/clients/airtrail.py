from config import AirTrailConfig
from models.airtrial import FlightModel
from pydantic import BaseModel, Field, field_validator, validator
from typing import List, Optional, Literal
import requests
import json

airtrail_config = AirTrailConfig()

class AirtrailClient:
    def __init__(self):
        self.api_key = airtrail_config.airtrail_api_key
        self.base_url = airtrail_config.airtrail_base_url
        self.user_id = airtrail_config.airtrail_user_id
        self.adsbdb_url = airtrail_config.airtrail_adsbdb_url

    def get_flights(self):

        endpoint = f"{self.base_url}/flight/list"
        response = requests.get(
            endpoint, headers={"Authorization": f"Bearer {self.api_key}"}
        )

        # Check if request was successful
        if response.status_code == 200:
            try:
                trips = response.json()
            except requests.exceptions.JSONDecodeError:
                print("Response is not valid JSON")
                return None
            return trips
        else:
            print(f"Request failed with status {response.status_code}")
            return None

    def get_flight_itinerary(self, flight_number: str) -> Optional[str | dict]:
        """
        Get the itinerary for a specific flight

        Args:
            flight_number (str): The flight number to retrieve the itinerary for

        """
        endpoint = f"{self.adsbdb_url}/{flight_number.replace(' ', '')}"
        response = requests.get(endpoint)
        if response.status_code == 200:
            try:
                itinerary = response.json()
                return itinerary["response"]
            except requests.exceptions.JSONDecodeError:
                return "Response is not valid JSON"
        else:
            return f"Request failed with status {response.status_code}"
   
    def get_current_user(self) -> str:
        """
        Get the current user ID associated with the API key
    
        Returns:
            str: User ID if successful, empty string otherwise
        """
        endpoint = f"{self.base_url}/trpc/user.me"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        response = requests.get(
            endpoint, headers=headers
        )
    
        # Check if request was successful
        if response.status_code != 200:
            print(f"Request failed with status {response.status_code}")
            return ""
    
        try:
            print("Raw response text:", response.text)
            # Parse the main JSON response
            user_data = response.json()
            
            # Extract the data string from result.data
            data_string = user_data.get("result", {}).get("data", "")
            
            if not data_string:
                print("No data field found in response")
                return ""
            
            # Fix the string to be valid JSON by adding quotes to keys
            # Converts {username:"Amine",...} to {"username":"Amine",...}
            fixed_string = re.sub(r'(\w+):', r'"\1":', data_string)
            
            # Parse the fixed string as JSON
            parsed_data = json.loads(fixed_string)
            
            # Return the id field
            return parsed_data.get("id", "")
                
        except requests.exceptions.JSONDecodeError:
            print("Response is not valid JSON")
            return ""
        except json.JSONDecodeError as e:
            print(f"Data string is not valid JSON after fixing: {e}")
            return ""
        except Exception as e:
            print(f"Error parsing response: {e}")
            return ""
    
    def add_flight(self, flight_data: dict) -> Optional[str | dict]:
        """
        Add a new flight to Airtrail

        Args:
            flight_data (dict): Flight data matching the FlightModel structure

        Returns:
            Optional[dict]: Response data if successful, None otherwise
        """
        # # Validate the flight data using Pydantic model
        # try:
        #     validated_data = FlightModel(**flight_data)
        # except Exception as e:
        #     return (f"Data validation error: {e}")

        # Convert to JSON-serializable dict
        payload = flight_data

        endpoint = f"{self.base_url}/flight/save"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        try:
            response = requests.post(endpoint, headers=headers, json=payload)

            # Check if request was successful
            if response.status_code in [200, 201]:
                try:
                    result = response.json()
                    return result
                except requests.exceptions.JSONDecodeError:
                    return "Response is not valid JSON"
            else:
                return f"Request failed with status {response.status_code}: {response.text}"

        except requests.exceptions.RequestException as e:
            print(f"Request exception: {e}")
            return None
