# Architecture 2: Tool-Using Agent

An agent that can call functions/tools to perform actions beyond text generation.

## Concept

This architecture demonstrates:
1. Defining tools/functions for the agent
2. Agent deciding when to use tools
3. Executing tool calls
4. Incorporating tool results back into the conversation

## Example Tools

Each implementation includes these sample tools:
- **get_weather(location)** - Returns weather information for a location
- **calculate(expression)** - Performs mathematical calculations
- **get_current_time()** - Returns the current time

## Learning Objectives

- Understand function calling patterns
- Compare tool definition syntax across frameworks
- See how agents reason about tool usage
- Learn error handling for tool execution

## Implementations

- **letta/** - Letta's function/tool integration
- **smolagents/** - smolagents tool system
- **langchain/** - LangChain tools and agents
- **llamaindex/** - LlamaIndex function calling
- **ollama/** - Ollama with function calling (if supported)
- **crewai/** - CrewAI tools
- **autogen/** - AutoGen function registration
- **baseline/** - OpenAI function calling API

## Running Examples

```bash
python letta/tool_agent.py
python smolagents/tool_agent.py
python langchain/tool_agent.py
# etc.
```

## Key Concepts

### Tool Definition
Frameworks vary in how tools are defined:
- Schema-based (JSON schema)
- Decorator-based (Python decorators)
- Class-based (Tool classes)

### Tool Execution
- Automatic vs manual execution
- Error handling
- Result formatting

### Agent Reasoning
- How agents decide which tool to use
- Chaining multiple tool calls
- Handling tool failures

## Complexity Comparison

| Framework | Tool Definition | Auto-execution | Error Handling |
|-----------|----------------|----------------|----------------|
| Baseline | JSON Schema | Manual | Custom |
| Ollama | JSON Schema | Manual | Custom |
| smolagents | Decorators | Automatic | Built-in |
| Letta | Schema | Automatic | Built-in |
| LangChain | Tool classes | Configurable | Built-in |
| LlamaIndex | Decorators/Schema | Automatic | Built-in |
| CrewAI | Tool classes | Automatic | Built-in |
| AutoGen | Registration | Automatic | Built-in |

## Next Steps

- [03-memory-agent](../03-memory-agent/) - Add conversation history
- [04-multi-agent](../04-multi-agent/) - Multiple collaborating agents
