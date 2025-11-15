from pydantic import BaseModel, Field
from enum import Enum

class ResponseType(str, Enum):
  WEATHER = "weather"
  MESSAGE = "message"

class WeatherResponse(BaseModel):
  """Respond to the user with this"""
  response_type: ResponseType
  error: str
  temperature: float = Field(description="The temperature in fahrenheit")
  wind_direction: str = Field(
      description="The direction of the wind in abbreviated form"
  )
  wind_speed: float = Field(description="The speed of the wind in km/h")
