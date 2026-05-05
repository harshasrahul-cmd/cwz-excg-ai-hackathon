"""
Azure Agent Framework Starter - Climate Assistant Agent

A working example of a climate-focused agent using Microsoft Agent Framework
and Azure Foundry. Serves as an HTTP server that handles chat messages.

Usage:
    python src/main.py

Then test with:
    curl -X POST http://localhost:8000/v1/chat/completions \
      -H "Content-Type: application/json" \
      -d '{"messages": [{"role": "user", "content": "What is climate change?"}]}'
"""

import os
import asyncio
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential

# Agent Framework imports
from agent_framework import Agent
from agent_framework.foundry import FoundryChatClient
from azure.ai.agentserver.agentframework import from_agent_framework


# Load environment variables (override=False means Foundry runtime vars take precedence)
load_dotenv(override=False)


async def main():
    """Initialize and run the Climate Assistant agent."""
    
    # Get Foundry configuration from environment
    foundry_endpoint = os.getenv("FOUNDRY_PROJECT_ENDPOINT")
    model_deployment = os.getenv("FOUNDRY_MODEL_DEPLOYMENT_NAME")
    
    if not foundry_endpoint or not model_deployment:
        raise ValueError(
            "Missing Foundry configuration. "
            "Please set FOUNDRY_PROJECT_ENDPOINT and FOUNDRY_MODEL_DEPLOYMENT_NAME in .env"
        )
    
    # Initialize Azure identity (uses DefaultAzureCredential for authentication)
    credential = DefaultAzureCredential()
    
    # Create the Foundry AI client
    client = FoundryChatClient(
        project_endpoint=foundry_endpoint,
        model=model_deployment,
        credential=credential,
    )
    
    # Create the agent with system instructions
    async with Agent(
        client=client,
        name="ClimateAssistant",
        instructions=(
            "You are a knowledgeable and helpful climate expert. "
            "Your role is to answer questions about climate science, "
            "climate action, climate policy, and environmental sustainability. "
            "Be concise, accurate, and cite credible sources when possible. "
            "If you don't know something, say so honestly. "
            "Always encourage users to take climate action."
        ),
    ) as agent:
        # Serve the agent as an HTTP server
        # This creates a REST API endpoint at http://localhost:8000/v1/chat/completions
        await from_agent_framework(agent).run_async()


if __name__ == "__main__":
    # Run the agent
    asyncio.run(main())
