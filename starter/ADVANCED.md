# Advanced Agent Patterns

Guide to customizing your agent with tools, external data, and workflows.

---

## Adding Tools (Function Calling)

Agents can call external functions to fetch data, compute results, or interact with APIs. Here's how:

### Basic Tool Example

```python
from agent_framework import Agent, Tool
from typing import Annotated

# Define a tool with proper type hints
@Tool
def get_carbon_emissions(country: Annotated[str, "Country name"]) -> str:
    """Get approximate annual CO2 emissions for a country."""
    # Simulate a data lookup (replace with real API call)
    emissions_db = {
        "Switzerland": "47 Mt CO2e",
        "Germany": "646 Mt CO2e",
        "France": "310 Mt CO2e",
    }
    return emissions_db.get(country, "Data not available")

# Create agent with the tool
async with Agent(
    client=client,
    name="ClimateAssistant",
    instructions="You are a climate expert. Use the tools available to answer questions.",
    tools=[get_carbon_emissions]  # Pass tools here
) as agent:
    response = await agent.run("What are Switzerland's emissions?")
    print(response)  # Agent will call the tool automatically
```

### Async Tool Example (Recommended)

Tools can be async for better performance:

```python
import aiohttp
from agent_framework import Tool

@Tool
async def search_climate_policies(region: Annotated[str, "EU region name"]) -> str:
    """Search for climate policies in a region using the Climate Policy Radar API."""
    async with aiohttp.ClientSession() as session:
        try:
            url = f"https://api.climatepolicyradar.org/api/v1/policies?region={region}"
            async with session.get(url, timeout=aiohttp.ClientTimeout(total=5)) as resp:
                if resp.status == 200:
                    data = await resp.json()
                    policies = [p["name"] for p in data["hits"][:5]]  # Top 5 policies
                    return f"Found {len(policies)} policies: {', '.join(policies)}"
                else:
                    return "Could not fetch policies"
        except Exception as e:
            return f"Error: {str(e)}"

# Use it in your agent
async with Agent(
    client=client,
    name="ClimateAssistant",
    instructions="You are an expert on climate policy. Use available tools to research.",
    tools=[search_climate_policies]
) as agent:
    response = await agent.run("What climate policies exist in the EU?")
```

---

## Integrating External Data (RAG Pattern)

### Scenario: Climate Intelligence Challenge

You have a CSV of climate policies and want the agent to ground responses in that data.

```python
import csv
from typing import Annotated
from agent_framework import Tool

# Load dataset once (at startup)
def load_climate_policies(file_path: str) -> list[dict]:
    """Load climate policies from CSV."""
    policies = []
    with open(file_path, 'r') as f:
        reader = csv.DictReader(f)
        policies = list(reader)
    return policies

# Create tool that searches the dataset
@Tool
def search_policies(
    query: Annotated[str, "Search query (e.g., 'renewable energy'"]
) -> str:
    """Search climate policies database."""
    policies = load_climate_policies("data/policies.csv")
    results = []
    
    for policy in policies:
        if query.lower() in policy["title"].lower() or \
           query.lower() in policy["description"].lower():
            results.append(policy["title"])
    
    if results:
        return f"Found {len(results)} policies: {', '.join(results[:5])}"
    return "No matching policies found"

# Use in agent
async with Agent(
    client=client,
    name="PolicyAssistant",
    instructions=(
        "You are a climate policy expert. "
        "When answering policy questions, search the policies database first. "
        "Always cite the policy names and sources."
    ),
    tools=[search_policies]
) as agent:
    response = await agent.run("What policies support renewable energy?")
```

---

## Vector Search (Advanced RAG)

For Challenge 01 (Climate Intelligence), you may want semantic search:

```python
# Requires: pip install langchain openai chromadb

from langchain.document_loaders import CSVLoader
from langchain.embeddings.openai import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from agent_framework import Tool

# Load and embed documents (run once at startup)
def setup_vector_store(csv_path: str):
    """Create vector database from CSV."""
    loader = CSVLoader(file_path=csv_path)
    docs = loader.load()
    
    embeddings = OpenAIEmbeddings()
    vector_store = Chroma.from_documents(docs, embeddings)
    return vector_store

# Tool that searches vectors
vector_store = setup_vector_store("data/climate_laws.csv")

@Tool
async def retrieve_climate_law(
    query: Annotated[str, "Natural language question about climate laws"]
) -> str:
    """Retrieve relevant climate laws using semantic search."""
    results = vector_store.similarity_search(query, k=3)
    if results:
        return "\n".join([f"- {doc.page_content}" for doc in results])
    return "No relevant laws found"

# Use in agent
async with Agent(
    client=client,
    name="ClimateIntelligenceBot",
    instructions=(
        "You are a climate compliance expert. "
        "Use the retrieve_climate_law tool to ground your answers in actual legislation."
    ),
    tools=[retrieve_climate_law]
) as agent:
    response = await agent.run("What are Switzerland's emissions targets?")
```

---

## Sensor Data Integration (Challenge 02 - Climate Observer)

For computer vision challenges, integrate image processing:

```python
import base64
from pathlib import Path
from agent_framework import Tool

@Tool
async def analyze_satellite_image(
    image_path: Annotated[str, "Path to satellite image"]
) -> str:
    """Analyze satellite image for climate features (deforestation, solar panels, etc.)."""
    # This is a mock - in reality, you'd call a vision model
    # For now, return analysis of what the model would detect
    
    # Example using Azure Computer Vision API:
    # from azure.ai.vision.imageanalysis import ImageAnalysisClient
    # client = ImageAnalysisClient(...)
    # result = client.analyze(image_url=image_path, visual_features=["objects"])
    
    return (
        "Detected features in satellite image:\n"
        "- Forest coverage: 75%\n"
        "- Urban area: 15%\n"
        "- Water bodies: 10%\n"
        "Confidence: High"
    )

@Tool
async def detect_deforestation(
    region: Annotated[str, "Geographic region"]
) -> str:
    """Detect recent deforestation in a region using satellite imagery."""
    # Integration point: connect to satellite data provider
    # Examples: Sentinel Hub, Google Earth Engine, Planet Labs
    return f"No significant deforestation detected in {region} (past 30 days)"

# Use in agent
async with Agent(
    client=client,
    name="ForestMonitor",
    instructions=(
        "You are a forest conservation expert. "
        "Use satellite imagery analysis to detect illegal logging and deforestation."
    ),
    tools=[analyze_satellite_image, detect_deforestation]
) as agent:
    response = await agent.run("Monitor forests in Brazil for deforestation")
```

---

## Multi-Step Workflows

For complex solutions, chain multiple agents or steps:

```python
from agent_framework import Agent, WorkflowBuilder

# Agent 1: Data retriever
async def create_data_retriever():
    return Agent(
        client=client,
        name="DataRetriever",
        instructions="Fetch climate data and policy information."
    )

# Agent 2: Analyst
async def create_analyst():
    return Agent(
        client=client,
        name="ClimateAnalyst",
        instructions="Analyze climate data and explain implications."
    )

# Workflow that chains them
async def run_workflow(user_query: str):
    retriever = await create_data_retriever()
    analyst = await create_analyst()
    
    # Step 1: Retrieve data
    data = await retriever.run(f"Get data for: {user_query}")
    
    # Step 2: Analyze
    analysis = await analyst.run(f"Analyze this data: {data}")
    
    return analysis
```

---

## Testing Your Agent

### Unit Testing

```python
import pytest
from src.main import get_carbon_emissions

@pytest.mark.asyncio
async def test_get_carbon_emissions():
    result = get_carbon_emissions("Switzerland")
    assert "47 Mt" in result

@pytest.mark.asyncio
async def test_invalid_country():
    result = get_carbon_emissions("InvalidCountry")
    assert "not available" in result
```

### Integration Testing

```python
@pytest.mark.asyncio
async def test_agent_climate_question():
    """Test agent with a climate question."""
    # Setup
    client = FoundryChatClient(...)
    agent = Agent(client=client, instructions="...", tools=[...])
    
    # Run
    response = await agent.run("What is climate change?")
    
    # Assert
    assert len(response) > 0
    assert "climate" in response.lower()
```

---

## Common Data Sources

### Challenge 01 (Climate Intelligence)

| Source | API | Type |
|--------|-----|------|
| Climate Policy Radar | https://climatepolicyradar.org | Climate policy search |
| Our World in Data | https://github.com/owid/datasets | Emissions, energy data |
| World Bank | https://api.worldbank.org | Climate vulnerability |
| EU Taxonomy | REST API available | Sustainable activities |

### Challenge 02 (Climate Observer)

| Source | API | Type |
|--------|-----|------|
| Sentinel Hub | REST API | Satellite imagery |
| Google Earth Engine | Python API | Geospatial analysis |
| Planet Labs | REST API | High-res imagery |
| OpenWeather | REST API | Weather/climate data |

### Challenge 03 (Climate Optimizer)

| Source | Format | Type |
|--------|--------|------|
| UN Climate Data | CSV/JSON | Historical emissions |
| IEA Statistics | CSV | Energy/emissions projections |
| Kaggle Datasets | CSV | Climate ML datasets |
| NOAA | NetCDF | Climate simulations |

---

## Deployment Checklist

Before submitting, ensure:

- [ ] Agent runs without errors locally
- [ ] Tools are properly implemented and tested
- [ ] External API calls have error handling
- [ ] Credentials are in `.env` (not hardcoded)
- [ ] Data is loaded efficiently (not repeated for each query)
- [ ] Agent instructions are clear and specific
- [ ] Response time is reasonable (<5 seconds typical)
- [ ] Code is documented
- [ ] Tests pass

---

## Resources

- [Agent Framework API Docs](https://aka.ms/agent-framework)
- [Azure Foundry Models](https://ai.azure.com)
- [LangChain RAG Patterns](https://python.langchain.com/docs/use_cases/qa_structured)
- [Async Python Guide](https://docs.python.org/3/library/asyncio.html)
- [Challenge Briefs](../challenges/)

---

**Questions?** Ask organisers or check the main [README.md](README.md).
