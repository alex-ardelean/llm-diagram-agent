# LLM Diagram Generator

An intelligent diagram generation tool that uses Large Language Models (LLMs) to automatically create system architecture diagrams from natural language descriptions.

## Features

- **Natural Language Processing**: Describe your system architecture in plain English
- **AI-Powered Generation**: Uses Google's Generative AI to understand descriptions and create diagram schemas
- **Interactive Web Interface**: Clean, modern web UI for easy interaction
- **Real-time Chat**: Conversational interface with an AI assistant
- **Multiple Diagram Types**: Supports compute, network, and database components
- **Auto-browser Launch**: Automatically opens the web interface when starting the server

## Architecture

The application consists of several key components:

- **FastAPI Backend**: RESTful API with CORS support
- **LLM Integration**: Google Generative AI for natural language processing
- **Diagram Engine**: Uses the `diagrams` library for visual diagram generation
- **Web Interface**: Modern HTML/CSS/JavaScript frontend
- **Agent System**: Intelligent routing between chat and diagram generation

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd diagram-package
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up Google AI credentials**
   - Place your Google service account JSON file as `service-account.json` in the project root
   - Or configure your Google AI API key in environment variables

## Usage

### Starting the Application

```bash
python -m app.main
```

The application will:
- Start the FastAPI server on `http://127.0.0.1:8000`
- Automatically open your default browser to the web interface

### Web Interface

1. **Open your browser** to `http://127.0.0.1:8000`
2. **Describe your system** in the text area, for example:
   - "Create a web application with a load balancer, two web servers, and a database"
   - "Show me a microservices architecture with API gateway, user service, and payment service"
3. **Send your message** and the AI will either:
   - Generate a diagram if the description is clear
   - Ask clarifying questions if more information is needed
   - Provide explanations about system architecture

### API Endpoints

- `POST /generate` - Generate diagram from description
- `POST /assistant` - Chat with the AI assistant

## Supported Node Types

Currently supports AWS-style components:
- **Compute**: EC2 instances
- **Network**: Load balancers (ELB)
- **Database**: RDS instances

## Project Structure

```
app/
├── agent/           # AI agent logic and prompt engineering
├── api/            # FastAPI endpoints
├── interface/      # Web frontend
├── tools/          # Diagram generation tools
├── utils/          # Utility functions (LLM integration)
└── main.py         # Application entry point
```

## Dependencies

- **FastAPI**: Web framework
- **Uvicorn**: ASGI server
- **Diagrams**: Diagram generation library
- **Google Generative AI**: LLM integration
- **Pydantic**: Data validation
- **Google Cloud AI Platform**: Additional AI services

## Development

### Running Tests

```bash
python -m pytest tests/
```

### Adding New Node Types

To add support for new diagram components:

1. Import the new component in `app/tools/diagram_tool.py`
2. Add it to the `NODE_TYPE_MAP` dictionary
3. Update the prompt engineering to recognize the new type

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

[Add your license information here]

## Troubleshooting

### Common Issues

- **Empty LLM Response**: Check your Google AI API credentials
- **Invalid JSON**: The LLM might be returning malformed responses - check the prompt engineering
- **Missing Dependencies**: Ensure all packages from `requirements.txt` are installed
- **Port Conflicts**: If port 8000 is in use, modify the port in `app/main.py`

### Getting Help

If you encounter issues:
1. Check the console output for error messages
2. Verify your API credentials are correctly configured
3. Ensure all dependencies are installed
4. Check that the diagrams library can generate images (requires Graphviz)
