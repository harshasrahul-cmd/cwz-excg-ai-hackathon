# Azure Agent Framework Starter Kit

A ready-to-run Python starter for building **agentic AI solutions** for the EarthXCG AI Climate Hackathon using Microsoft Agent Framework and Azure Foundry.

---

## What's Included

- ✅ **Working agent example** — A climate assistant agent that demonstrates core Agent Framework patterns
- ✅ **Foundry integration** — Configured for Azure Foundry model deployments
- ✅ **Debug tooling** — VS Code launch configurations for debugging with `agentdev` CLI and Agent Inspector
- ✅ **Pinned dependencies** — Correct SDK versions to avoid breaking changes
- ✅ **Environment setup** — `.env.template` to guide configuration

---

## Quick Start

### 1. Clone and Install

```bash
git clone https://github.com/yourusername/cwz-excg-ai-hackathon.git
cd starter
```

### 2. Set Up Python Environment

```bash
# Create virtual environment (Python 3.10+ required)
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
# Install in this order (important for SDK compatibility)
pip install -r requirements.txt
```

### 4. Configure Foundry Connection

Copy `.env.template` to `.env` and fill in your Foundry details:

```bash
cp .env.template .env
```

Edit `.env`:

```
FOUNDRY_PROJECT_ENDPOINT=https://your-foundry-project.ai.azure.com
FOUNDRY_MODEL_DEPLOYMENT_NAME=your-model-deployment
```

**Where to find these:**
- Log into [Azure Foundry](https://ai.azure.com)
- Go to your project → **Models & endpoints**
- Copy the Project URI (endpoint) and model deployment name

### 5. Run the Agent

```bash
python src/main.py
```

You should see:

```
Agent running on http://localhost:8000
POST /v1/chat/completions to send messages
```

### 6. Test It (New Terminal)

```bash
curl -X POST http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"messages": [{"role": "user", "content": "What is climate change?"}]}'
```

---

## Project Structure

```
starter/
├── src/
│   └── main.py              Your agent code (edit this!)
├── .vscode/
│   ├── launch.json          Debug configuration
│   └── tasks.json           VS Code tasks
├── .env.template            Environment variables (copy to .env)
├── .env                     (local, not in git)
├── requirements.txt         Python dependencies
└── README.md                This file
```

---

## How It Works

The starter provides a **Climate Assistant** — a simple agentic AI system that:

1. **Listens** on an HTTP server (port 8000)
2. **Receives** chat messages from users
3. **Routes** them through the Agent Framework
4. **Returns** responses from Foundry LLM

### Anatomy of an Agent

```python
from agent_framework import Agent
from agent_framework.foundry import FoundryChatClient

# Create the AI client (points to your Foundry model)
client = FoundryChatClient(
    project_endpoint=os.getenv("FOUNDRY_PROJECT_ENDPOINT"),
    model=os.getenv("FOUNDRY_MODEL_DEPLOYMENT_NAME"),
    credential=credential,
)

# Create the agent with a system prompt (instructions)
async with Agent(
    client=client,
    name="ClimateAssistant",
    instructions="You are a helpful climate expert..."
) as agent:
    # Run the agent with user input
    response = await agent.run("What is climate change?")
    print(response)
```

---

## Customization

### Change the Agent's Personality

Edit `src/main.py` and modify the `instructions` parameter:

```python
async with Agent(
    client=client,
    name="MyAgent",
    instructions="You are a domain expert in [YOUR DOMAIN]. "
                 "Always cite your sources. Be concise."
) as agent:
```

### Add Tools (Functions) to Your Agent

Agents can call external functions. Here's a template:

```python
from agent_framework import Agent, Tool

# Define a tool
@tool
async def get_climate_data(region: str) -> str:
    """Fetch climate data for a region."""
    # Your implementation here
    return f"Climate data for {region}"

# Create agent with tools
async with Agent(
    client=client,
    name="ClimateAssistant",
    instructions="...",
    tools=[get_climate_data]  # Pass tools here
) as agent:
    response = await agent.run("What's the climate in Switzerland?")
```

### Connect to External APIs

Agents can fetch live data. Example:

```python
@tool
async def search_climate_policy(country: str) -> str:
    """Search climate policies for a country."""
    async with aiohttp.ClientSession() as session:
        # Call an API (e.g., Climate Policy Radar)
        response = await session.get(f"https://api.climatepolicyradar.org/policies?country={country}")
        return await response.text()
```

### Use a Different Model

Update `.env`:

```
FOUNDRY_MODEL_DEPLOYMENT_NAME=gpt-4o  # or any other deployed model
```

The agent will automatically use the new model.

---

## Debugging

### Option 1: VS Code Integrated Debugger

1. Press `F5` in VS Code (or go to **Run → Start Debugging**)
2. Set breakpoints in `src/main.py`
3. Step through your code

### Option 2: Agent Inspector (VS Code Extension)

1. Install the **AI Toolkit** extension from the VS Code marketplace
2. Open **AI Toolkit → Agent Inspector**
3. Send test messages and see real-time traces

### Option 3: Manual Testing

Use `curl` or Postman to test:

```bash
curl -X POST http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"role": "user", "content": "How do I reduce my carbon footprint?"}
    ]
  }'
```

---

## Deployment

When ready to submit, you can deploy this agent to Azure in several ways:

### Option 1: Azure Container Instances (ACI)

1. Build a Docker image (create `Dockerfile` in root)
2. Push to Azure Container Registry (ACR)
3. Deploy to ACI

### Option 2: Azure App Service

1. Deploy directly from this repo using `azd up`
2. The HTTP server will run on Azure

### Option 3: Azure Functions

Adapt `main.py` to run as a Function trigger instead of an HTTP server.

See the [hackathon wiki](../wiki/) for detailed deployment instructions.

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError: No module named 'agent_framework'` | Run `pip install -r requirements.txt` again; ensure venv is activated |
| `FOUNDRY_PROJECT_ENDPOINT not found` | Create `.env` and fill in Foundry details from Azure AI Foundry |
| Connection timeout on `localhost:8000` | Ensure the agent is running and port 8000 is not in use |
| `AuthenticationError` | Check your Foundry credentials and that your identity has access |
| Agent doesn't respond | Check system prompt (instructions) — it may need clarification on what it should do |

---

## Next Steps

1. **Modify the system prompt** (`instructions` in `main.py`) for your challenge
2. **Add tools** to integrate with climate datasets
3. **Test locally** using curl or the Agent Inspector
4. **Deploy to Azure** when ready
5. **Submit** as a pull request before 16:45

---

## Resources

- [Microsoft Agent Framework Docs](https://aka.ms/agent-framework)
- [Azure Foundry Setup Guide](https://aka.ms/azure-ai-foundry)
- [Hackathon Challenge Briefs](../challenges/)
- [Judging Criteria](../JUDGING.md)

---

**Questions?** Ask the organisers at the venue or email info@earthxcg.com

Happy hacking! 🚀
