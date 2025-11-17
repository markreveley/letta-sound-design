# Agentic Architectures Comparison

A comprehensive comparison of different agent frameworks and architectures, from simple "Hello World" implementations to advanced multi-agent systems with RAG capabilities.

## 🎯 Purpose

This repository provides side-by-side implementations of 5 different agent architectures using 7+ popular frameworks, allowing developers to:
- Compare framework capabilities and complexity
- Choose the right framework for their use case
- Learn agent patterns across different tools
- Understand trade-offs between frameworks

## 🏗️ Frameworks Compared

1. **Letta** - Memory-focused agent framework with built-in conversation persistence
2. **smolagents** - HuggingFace's lightweight, simple agent framework
3. **LangChain** - Comprehensive framework with extensive integrations
4. **LlamaIndex** - Data framework specialized in RAG and knowledge retrieval
5. **Ollama** - Local LLM runtime with simple agent patterns
6. **CrewAI** - Multi-agent collaboration framework
7. **AutoGen** - Microsoft's conversational agent framework
8. **Baseline** - Raw API implementations (OpenAI/Anthropic) for reference

## 📊 Architecture Progression

### 1. Hello World (`01-hello-world/`)
The simplest possible agent that can respond to a single prompt.
- **Complexity**: Beginner
- **Concepts**: Basic LLM interaction, prompt/response
- **Use Case**: Understanding framework basics

### 2. Tool-Using Agent (`02-tool-using-agent/`)
An agent that can call functions/tools to perform actions.
- **Complexity**: Intermediate
- **Concepts**: Function calling, tool integration, action execution
- **Use Case**: Agents that need to interact with external systems

### 3. Memory-Enabled Agent (`03-memory-agent/`)
An agent with conversation history and persistent memory.
- **Complexity**: Intermediate
- **Concepts**: State management, conversation history, context windows
- **Use Case**: Chatbots, assistants, ongoing conversations

### 4. Multi-Agent System (`04-multi-agent/`)
Multiple agents collaborating to solve complex tasks.
- **Complexity**: Advanced
- **Concepts**: Agent orchestration, role assignment, collaboration
- **Use Case**: Complex workflows, specialized tasks, team simulation

### 5. Advanced RAG Agent (`05-rag-agent/`)
Agent with retrieval-augmented generation for knowledge-based tasks.
- **Complexity**: Advanced
- **Concepts**: Vector databases, embeddings, retrieval, grounding
- **Use Case**: Knowledge bases, documentation Q&A, research

## 🚀 Quick Start

### Prerequisites
```bash
python 3.10+
pip or uv
```

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd letta-sound-design
```

2. Install dependencies for all frameworks:
```bash
pip install -r requirements.txt
```

Or install specific framework dependencies:
```bash
pip install -r requirements-letta.txt
pip install -r requirements-langchain.txt
# etc.
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your API keys
```

### Running Examples

Each architecture directory contains implementations for each framework:

```bash
# Run Letta hello world
python 01-hello-world/letta/hello_world.py

# Run LangChain tool-using agent
python 02-tool-using-agent/langchain/tool_agent.py

# Run CrewAI multi-agent system
python 04-multi-agent/crewai/multi_agent.py
```

## 📁 Repository Structure

```
.
├── README.md
├── requirements.txt                 # All dependencies
├── requirements-{framework}.txt     # Framework-specific dependencies
├── .env.example                     # Environment variable template
├── 01-hello-world/
│   ├── README.md
│   ├── letta/
│   ├── smolagents/
│   ├── langchain/
│   ├── llamaindex/
│   ├── ollama/
│   ├── crewai/
│   ├── autogen/
│   └── baseline/
├── 02-tool-using-agent/
│   ├── README.md
│   └── {framework}/
├── 03-memory-agent/
│   ├── README.md
│   └── {framework}/
├── 04-multi-agent/
│   ├── README.md
│   └── {framework}/
├── 05-rag-agent/
│   ├── README.md
│   └── {framework}/
└── docs/
    ├── framework-comparison.md
    ├── architecture-patterns.md
    └── best-practices.md
```

## 📚 Documentation

- [Framework Comparison Matrix](docs/framework-comparison.md)
- [Architecture Patterns Guide](docs/architecture-patterns.md)
- [Best Practices](docs/best-practices.md)

## 🔑 Configuration

Most examples require API keys. Create a `.env` file:

```env
# OpenAI
OPENAI_API_KEY=your_key_here

# Anthropic
ANTHROPIC_API_KEY=your_key_here

# HuggingFace (for smolagents)
HF_TOKEN=your_token_here

# Letta
LETTA_API_KEY=your_key_here  # if using hosted version
```

## 🎓 Learning Path

1. **Start with `01-hello-world/`** - Understand basic setup for each framework
2. **Move to `02-tool-using-agent/`** - Learn function calling patterns
3. **Explore `03-memory-agent/`** - Understand state management
4. **Study `04-multi-agent/`** - See agent orchestration in action
5. **Master `05-rag-agent/`** - Combine everything with knowledge retrieval

## 🤔 Choosing a Framework

| Framework | Best For | Complexity | Multi-Agent | Memory | RAG |
|-----------|----------|------------|-------------|---------|-----|
| Letta | Long-term memory, stateful agents | Medium | Limited | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| smolagents | Simple tasks, HF models | Low | No | ⭐⭐ | ⭐⭐ |
| LangChain | General purpose, many integrations | High | Yes | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| LlamaIndex | RAG, data indexing | Medium | Limited | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Ollama | Local models, privacy | Low | No | ⭐⭐ | ⭐⭐ |
| CrewAI | Multi-agent workflows | Medium | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |
| AutoGen | Conversational agents | Medium | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| Baseline | Full control, learning | Low | No | ⭐ | ⭐ |

## 🤝 Contributing

Contributions welcome! Feel free to:
- Add new frameworks
- Improve existing implementations
- Add more architecture examples
- Enhance documentation

## 📝 License

MIT License - See LICENSE file for details

## 🔗 Resources

- [Letta Documentation](https://docs.letta.ai/)
- [smolagents Documentation](https://huggingface.co/docs/smolagents)
- [LangChain Documentation](https://python.langchain.com/)
- [LlamaIndex Documentation](https://docs.llamaindex.ai/)
- [Ollama Documentation](https://ollama.ai/docs)
- [CrewAI Documentation](https://docs.crewai.com/)
- [AutoGen Documentation](https://microsoft.github.io/autogen/)
