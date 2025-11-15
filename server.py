import os
import uvicorn
import httpx
from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from google.adk.cli.fast_api import get_fast_api_app
from pydantic import BaseModel

import logging
logging.basicConfig(level=logging.DEBUG)

AGENT_DIR = os.path.dirname(os.path.abspath(__file__))
ALLOWED_ORIGINS = ["http://localhost:8080", "http://localhost", "*"]
SERVE_WEB_INTERFACE = True

app: FastAPI = get_fast_api_app(
  agents_dir=AGENT_DIR,
  allow_origins=ALLOWED_ORIGINS,
  web=SERVE_WEB_INTERFACE,
)

# uncomment this middleware if you want to enforce token checks
# @app.middleware("http")
# async def check_token_in_header(request, call_next):
#   token = request.headers.get("Authorization")
#   if not token or not token.startswith("Bearer "):
#     return {"error": "Unauthorized access. Please provide a valid token."}
  
#   # Proceed with the request if the token is valid
#   response = await call_next(request)
#   return response

class QueryRequest(BaseModel):
  text: str

@app.post("/weather-info/{session_id}")
async def get_weather_info(session_id: str, query: QueryRequest):
  """
  Endpoint to create a session for the specified app.
  """
  print(f"Received query: {query.text} for session: {session_id}")
  # ideally, this email would come from a secure source or user token
  # timeout of 10 seconds
  async with httpx.AsyncClient(timeout=10) as client:
    response = await client.post(
      f"http://localhost:8000/run",
      json={
        "appName": "weather-agent",
        "userId": "user",
        "sessionId": session_id,
        "newMessage": {
          "role": "user",
          "parts": [
            { "text": query.text }
          ]
        }
      }
    )
    response_data = response.json()
    # get last item in array
    last_item = response_data[-1] if response_data else None
    # inside last item, get actions.stateDelta.weather_info
    weather_info = last_item.get("actions", {}).get("stateDelta", {}).get("weather_info", {}) if last_item else {}
    print("Weather info extracted:", weather_info)
    if weather_info.get("response_type") == "message":
      error = weather_info.get("error", "No error message provided.")
      # return response_type and error only
      weather_info = {
        "response_type": "message",
        "error": error
      }
    else:
      # return response_type, temperature, wind_direction and wind_speed only
      weather_info = {
        "response_type": "weather",
        "temperature": weather_info.get("temperature"),
        "wind_direction": weather_info.get("wind_direction"),
        "wind_speed": weather_info.get("wind_speed"),
      }
    print("Response data:", response_data)
    return JSONResponse(content=weather_info, status_code=response.status_code)

if __name__ == "__main__":
  uvicorn.run(app, host="localhost", port=8000)
