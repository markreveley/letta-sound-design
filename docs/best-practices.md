# Best Practices for Agent Development

Guidelines for building robust, efficient, and maintainable agent systems.

## Development Workflow

### 1. Start with Baseline
```python
# Begin with raw API calls
# Understand the fundamentals
# Then adopt a framework
```

Benefits:
- Understand what frameworks abstract
- Easier debugging
- Better framework choice

### 2. Prototype Quickly
- Use smolagents or simple LangChain for POCs
- Validate approach before committing
- Don't optimize prematurely

### 3. Iterate Based on Metrics
- Measure: latency, cost, accuracy
- Track agent decision quality
- A/B test different approaches

## Prompt Engineering

### System Prompts
```python
# Good: Specific, with examples
system_prompt = """
You are a Python coding assistant.
You help users write clean, idiomatic Python code.

When asked to write code:
1. Include docstrings
2. Use type hints
3. Follow PEP 8

Example:
User: "write a function to add two numbers"
You: 
def add(a: int, b: int) -> int:
    \"\"\"Add two integers and return the result.\"\"\"
    return a + b
"""

# Bad: Vague, no structure
system_prompt = "You are a helpful coding assistant."
```

### Tool Descriptions
```python
# Good: Clear purpose and parameters
@tool
def get_weather(location: str) -> str:
    """Get current weather for a specific location.
    
    Args:
        location: City name or "City, State" format (e.g., "San Francisco, CA")
    
    Returns:
        Weather description with temperature
    """
    
# Bad: Vague description
@tool
def get_weather(location: str) -> str:
    """Get weather"""
```

## Cost Management

### 1. Use Appropriate Models
```python
# Simple tasks
model = "gpt-3.5-turbo"  # Cheaper

# Complex reasoning
model = "gpt-4-turbo-preview"  # More capable but expensive

# Local/free
model = "ollama/llama3.2"  # No API costs
```

### 2. Limit Context Size
```python
# Summarize long conversations
if len(messages) > 10:
    messages = summarize_and_keep_recent(messages, keep_last=5)

# Use RAG instead of large context
# Retrieve only relevant chunks
```

### 3. Cache When Possible
```python
# Cache embeddings
# Cache common queries
# Reuse tool results
```

## Error Handling

### Graceful Degradation
```python
def agent_query(query: str) -> str:
    try:
        return agent.run(query)
    except RateLimitError:
        return "I'm experiencing high load. Please try again shortly."
    except ToolError as e:
        return f"I encountered an error with my tools: {e}. Let me try a different approach."
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return "I encountered an unexpected error. Please try rephrasing your question."
```

### Retry Logic
```python
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=4, max=10)
)
def call_llm(messages):
    return client.chat.completions.create(
        model="gpt-4-turbo-preview",
        messages=messages
    )
```

## Security

### 1. Validate Tool Inputs
```python
def execute_code(code: str) -> str:
    # Bad: Direct execution
    # result = eval(code)
    
    # Good: Sandboxed execution
    if not is_safe_code(code):
        raise ValueError("Code contains unsafe operations")
    
    return execute_in_sandbox(code, timeout=5)
```

### 2. Protect API Keys
```python
# Use environment variables
import os
api_key = os.getenv("OPENAI_API_KEY")

# Never hardcode
# api_key = "sk-..." ❌

# Use secret management in production
# from azure.keyvault import SecretsClient
```

### 3. Rate Limiting
```python
from ratelimit import limits, sleep_and_retry

@sleep_and_retry
@limits(calls=10, period=60)  # 10 calls per minute
def call_agent(query: str):
    return agent.run(query)
```

## Testing

### Unit Tests
```python
def test_tool_execution():
    result = get_weather("San Francisco")
    assert "sunny" in result.lower() or "cloudy" in result.lower()
    assert "°F" in result or "°C" in result

def test_agent_memory():
    agent = create_agent()
    agent.chat("My name is Alice")
    response = agent.chat("What's my name?")
    assert "Alice" in response
```

### Integration Tests
```python
def test_multi_agent_workflow():
    crew = setup_research_crew()
    result = crew.kickoff("Research Python asyncio")
    
    assert len(result) > 100  # Substantial response
    assert "asyncio" in result.lower()
    assert crew.tasks_completed == len(crew.tasks)
```

### Cost Tests
```python
def test_within_cost_budget():
    with CostTracker() as tracker:
        agent.run("Summarize this document")
    
    assert tracker.total_cost < 0.10  # Less than 10 cents
```

## Observability

### Logging
```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def agent_workflow(query: str):
    logger.info(f"Starting workflow for query: {query}")
    
    result = agent.run(query)
    
    logger.info(f"Workflow completed. Tokens used: {agent.tokens_used}")
    logger.info(f"Tools called: {agent.tools_called}")
    
    return result
```

### Tracing
```python
from langsmith import Client

# LangChain + LangSmith
os.environ["LANGCHAIN_TRACING_V2"] = "true"

# Track full agent execution
# See decision tree, tool calls, latency
```

## Performance

### Async for Parallelization
```python
import asyncio

async def process_multiple_queries(queries: list[str]):
    tasks = [agent.arun(q) for q in queries]
    results = await asyncio.gather(*tasks)
    return results

# 10 queries in parallel instead of sequential
queries = ["query1", "query2", ..., "query10"]
results = asyncio.run(process_multiple_queries(queries))
```

### Streaming Responses
```python
# For better UX, stream responses
for chunk in agent.stream("Long query requiring detailed response"):
    print(chunk, end="", flush=True)
```

## Documentation

### Document Agent Behavior
```markdown
# Weather Agent

## Purpose
Provides current weather information for any location.

## Capabilities
- Current weather conditions
- Temperature (F and C)
- 5-day forecast

## Limitations
- Historical weather not supported
- Accuracy depends on external API

## Example Usage
```python
agent = WeatherAgent()
result = agent.query("What's the weather in Tokyo?")
```

## Costs
~$0.01 per query (API + LLM costs)
```

### Keep Examples Updated
- Include runnable examples
- Update when APIs change
- Test examples in CI

## Maintenance

### Version Control
```
# Pin dependencies
langchain==0.1.0
openai==1.0.0

# Document breaking changes
# Provide migration guides
```

### Monitoring in Production
```python
# Track key metrics
- Queries per second
- Average latency
- Error rate
- Cost per query
- User satisfaction scores

# Alert on anomalies
if error_rate > 5%:
    send_alert()
```

### Regular Updates
- Review and update prompts
- Retrain/fine-tune periodically
- Update knowledge bases
- Refresh embeddings

## Summary Checklist

- [ ] Start simple, add complexity as needed
- [ ] Write clear, specific prompts
- [ ] Handle errors gracefully
- [ ] Validate and sanitize inputs
- [ ] Protect API keys and secrets
- [ ] Log important events
- [ ] Test thoroughly
- [ ] Monitor costs
- [ ] Document behavior and limitations
- [ ] Keep dependencies updated
