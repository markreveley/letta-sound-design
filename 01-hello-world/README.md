# Architecture 1: Hello World

The simplest possible agent implementation - a basic LLM interaction that responds to a single prompt.

## Concept

This architecture demonstrates the absolute minimum required to:
1. Initialize an agent/LLM with a framework
2. Send a prompt
3. Receive a response

## Learning Objectives

- Understand basic setup for each framework
- Compare initialization patterns
- See how frameworks handle simple prompts
- Identify minimum dependencies

## Implementations

Each subdirectory contains a hello world implementation for that framework:

- **letta/** - Letta's stateful agent with minimal configuration
- **smolagents/** - HuggingFace smolagents basic agent
- **langchain/** - LangChain's simplest chain
- **llamaindex/** - LlamaIndex query engine
- **ollama/** - Direct Ollama API calls
- **crewai/** - CrewAI single-agent task
- **autogen/** - AutoGen conversational agent
- **baseline/** - Raw OpenAI/Anthropic API calls

## Running Examples

```bash
# Letta
python letta/hello_world.py

# smolagents
python smolagents/hello_world.py

# LangChain
python langchain/hello_world.py

# LlamaIndex
python llamaindex/hello_world.py

# Ollama
python ollama/hello_world.py

# CrewAI
python crewai/hello_world.py

# AutoGen
python autogen/hello_world.py

# Baseline
python baseline/hello_world.py
```

## Complexity Comparison

| Framework | Lines of Code | Dependencies | Setup Complexity |
|-----------|---------------|--------------|------------------|
| Baseline | ~15 | 1 | Low |
| Ollama | ~20 | 1 | Low |
| smolagents | ~25 | 2 | Low |
| Letta | ~30 | 2 | Medium |
| LangChain | ~20 | 3+ | Medium |
| LlamaIndex | ~25 | 3+ | Medium |
| CrewAI | ~35 | 3+ | Medium |
| AutoGen | ~40 | 3+ | Medium-High |

## Key Differences

### Baseline (OpenAI/Anthropic)
- Direct API calls
- No abstraction layer
- Full control, minimal magic
- Good for understanding fundamentals

### Ollama
- Local model execution
- Privacy-focused
- No API keys needed
- Great for development/testing

### smolagents
- Minimal HuggingFace integration
- Simple, pythonic API
- Good for quick prototypes

### Letta
- Always stateful (even for hello world)
- Memory persistence built-in
- More setup but powerful foundation

### LangChain
- Chain-based abstraction
- Extensive ecosystem
- More boilerplate for simple tasks

### LlamaIndex
- Query engine paradigm
- Built for data applications
- Simple for Q&A patterns

### CrewAI
- Task-oriented from the start
- Agent has a role even in simple cases
- Good scalability path

### AutoGen
- Conversational agent pattern
- Multi-agent ready architecture
- More verbose for single interactions

## Next Steps

After mastering hello world, move to:
- [02-tool-using-agent](../02-tool-using-agent/) - Learn function calling
- [03-memory-agent](../03-memory-agent/) - Add conversation history
