# Architecture 3: Memory-Enabled Agent

An agent with conversation history and persistent memory capabilities.

## Concept

This architecture demonstrates:
1. Maintaining conversation history across multiple turns
2. Persisting memory to disk/database
3. Retrieving and using context from previous interactions
4. Memory summarization and management

## Learning Objectives

- Understand different memory types (short-term, long-term)
- Compare memory persistence strategies
- Learn context window management
- Explore memory retrieval patterns

## Memory Types

- **Short-term**: Recent conversation turns
- **Long-term**: Persistent storage across sessions
- **Semantic**: Vector-based memory search
- **Episodic**: Specific past interactions

## Running Examples

```bash
python letta/memory_agent.py
python langchain/memory_agent.py
# etc.
```

## Complexity Comparison

| Framework | Memory Types | Persistence | Auto-management |
|-----------|-------------|-------------|-----------------|
| Letta | Core + Archival | Built-in | Yes |
| LangChain | Multiple types | Configurable | Partial |
| LlamaIndex | Chat history | Optional | Partial |
| AutoGen | Conversation | Optional | Partial |
| Baseline | Manual | DIY | No |
