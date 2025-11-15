from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
from .tools import get_weather_forecast
from .schema import WeatherResponse

root_agent = Agent(
	model=LiteLlm(
		model="gpt-4.1-mini",
	),
	name='root_agent',
  tools=[get_weather_forecast],
  output_schema=WeatherResponse, # Enforce JSON output
	output_key="weather_info",
	description='A helpful assistant for answering questions about weather.',
	instruction="""You are a helpful assistant that provides weather information.
If the user asks about the weather, use the tool to get the forecast.
If not, respond with a message indicating that you can only provide weather information.
When providing weather information, ensure your response adheres to the WeatherResponse schema.
If providing weather information, response_type should be "weather".
If not providing weather information, response_type should be "message" and include an appropriate error message.
""",
)
