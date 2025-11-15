# Weather Agent API

A FastAPI-based weather information service built with Google's Agent Development Kit (ADK), featuring an AI-powered weather agent that provides real-time weather forecasts using the National Weather Service API.

## Features

- 🤖 AI-powered weather agent using GPT-4 Mini
- 🌦️ Real-time weather data from the National Weather Service (NWS) API
- 📊 Structured JSON responses with temperature, wind direction, and wind speed
- 🔄 Session-based interactions
- 🌐 FastAPI web interface and REST API endpoints
- 📝 Pydantic schema validation for consistent responses

## Project Structure

```
json-ai-api-adk/
├── main.py                 # Entry point
├── server.py              # FastAPI server and weather endpoint
├── pyproject.toml         # Project configuration and dependencies
├── uv.lock               # Lock file for dependencies
└── weather-agent/        # Weather agent module
    ├── __init__.py       # Module initialization
    ├── agent.py          # AI agent configuration
    ├── schema.py         # Pydantic response schemas
    └── tools.py          # Weather API integration tools
```

## Installation

### Prerequisites

- Python 3.13.3 or higher
- UV package manager (recommended) or pip

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd json-ai-api-adk
```

2. Install dependencies using UV:
```bash
uv sync
```

Or using pip:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root and add your configuration:
```env
# Add any required environment variables here
# Example: API keys, database URLs, etc.
```

## Usage

### Running the Server

Start the FastAPI server:

```bash
python server.py
```

The server will start on `http://localhost:8000` by default.

### API Endpoints

#### Weather Information Endpoint

**POST** `/weather-info/{session_id}`

Get weather information for a specific location.

**Parameters:**
- `session_id` (path): Unique identifier for the session

**Request Body:**
```json
{
  "text": "What's the weather like in San Francisco?"
}
```

**Response:**

For weather information:
```json
{
  "response_type": "weather",
  "temperature": 72.5,
  "wind_direction": "NW",
  "wind_speed": 15.3
}
```

For non-weather queries:
```json
{
  "response_type": "message",
  "error": "I can only provide weather information. Please ask about the weather."
}
```

### Web Interface

Visit `http://localhost:8000` to access the interactive web interface provided by Google ADK.

## Configuration

### Agent Configuration

The weather agent is configured in `weather-agent/agent.py`:

- **Model**: GPT-4 Mini via LiteLLM
- **Tools**: Weather forecast retrieval from NWS API
- **Output Schema**: Structured weather responses
- **Instructions**: Focused on weather-related queries only

### Allowed Origins

Configure CORS origins in `server.py`:
```python
ALLOWED_ORIGINS = ["http://localhost:8080", "http://localhost", "*"]
```

### Authentication (Optional)

The server includes commented middleware for token-based authentication. Uncomment and modify as needed:

```python
@app.middleware("http")
async def check_token_in_header(request, call_next):
    # Your authentication logic here
```

## Weather Data Source

This application uses the **National Weather Service (NWS) API**, which provides:

- Real-time weather data for locations in the United States
- Reliable, official weather information
- No API key required
- Proper attribution and user-agent requirements

## Development

### Project Dependencies

Key dependencies include:

- **FastAPI**: Web framework for building APIs
- **Google ADK**: Agent Development Kit for AI agents
- **LiteLLM**: LLM integration library
- **Pydantic**: Data validation using Python type annotations
- **HTTPX**: Async HTTP client for API calls
- **Uvicorn**: ASGI server for running the application

### Adding New Features

1. **New Tools**: Add functions to `weather-agent/tools.py`
2. **Schema Updates**: Modify response models in `weather-agent/schema.py`
3. **Agent Behavior**: Update instructions in `weather-agent/agent.py`
4. **API Endpoints**: Add new routes in `server.py`

## Troubleshooting

### Common Issues

1. **Port Already in Use**: Change the port in `server.py` if 8000 is occupied
2. **NWS API Errors**: Check your internet connection and coordinates
3. **Model Errors**: Verify LiteLLM configuration and API access

### Debug Mode

Enable debug logging by ensuring this line is in your code:
```python
logging.basicConfig(level=logging.DEBUG)
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

[Add your license information here]

## Support

For issues and questions:
- Check the troubleshooting section above
- Review the Google ADK documentation
- Create an issue in this repository

---

**Note**: This application is designed for educational and development purposes. For production use, ensure proper authentication, error handling, and rate limiting are implemented.
