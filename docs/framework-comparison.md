# Framework Comparison Matrix

Comprehensive comparison of agent frameworks across multiple dimensions.

## Overview Table

| Framework | Type | Complexity | Maturity | Best Use Case | License |
|-----------|------|------------|----------|---------------|---------|
| Letta | Stateful Agent | Medium | Early | Long-term memory apps | Apache 2.0 |
| smolagents | Simple Agent | Low | Early | Quick prototypes, HF models | Apache 2.0 |
| LangChain | General Purpose | High | Mature | Complex chains, integrations | MIT |
| LlamaIndex | Data Framework | Medium | Mature | RAG, knowledge bases | MIT |
| Ollama | Local LLM | Low | Mature | Privacy, local dev | MIT |
| CrewAI | Multi-Agent | Medium | Early | Team workflows | MIT |
| AutoGen | Multi-Agent | Medium-High | Mature | Conversational agents | MIT |
| Baseline | Raw API | Low | N/A | Learning, full control | N/A |

## Detailed Comparison

### 1. Letta (formerly MemGPT)

**Strengths:**
- Best-in-class memory management
- Built-in persistence
- Stateful by default
- Excellent for long-running conversations

**Weaknesses:**
- More setup than simple frameworks
- Smaller ecosystem
- Still maturing

**Use When:**
- You need persistent memory
- Building chatbots or assistants
- Context needs to span sessions

### 2. smolagents

**Strengths:**
- Extremely simple API
- Great HuggingFace integration
- Low learning curve
- Pythonic design

**Weaknesses:**
- Limited features
- Smaller community
- Newer framework

**Use When:**
- Quick prototypes
- Using HuggingFace models
- Simple tool-calling needs

### 3. LangChain

**Strengths:**
- Massive ecosystem
- Hundreds of integrations
- Very mature
- Great documentation

**Weaknesses:**
- Can be overwhelming
- Frequent API changes
- More boilerplate

**Use When:**
- Need lots of integrations
- Building production apps
- Want battle-tested solution

### 4. LlamaIndex

**Strengths:**
- Purpose-built for RAG
- Excellent indexing capabilities
- Strong data connectors
- Clean API

**Weaknesses:**
- Focused on specific use cases
- Learning curve for advanced features

**Use When:**
- Building RAG applications
- Need document Q&A
- Working with knowledge bases

### 5. Ollama

**Strengths:**
- Fully local
- No API costs
- Privacy-focused
- Easy model management

**Weaknesses:**
- Requires local resources
- Smaller models
- Limited advanced features

**Use When:**
- Privacy is critical
- Offline operation needed
- Cost is a concern
- Development/testing

### 6. CrewAI

**Strengths:**
- Built for multi-agent from ground up
- Clear role-based design
- Good orchestration
- Active development

**Weaknesses:**
- Opinionated structure
- Newer framework
- Smaller community

**Use When:**
- Multi-agent is primary use case
- Need role-based agents
- Want task delegation

### 7. AutoGen

**Strengths:**
- Microsoft backing
- Mature multi-agent design
- Code execution capabilities
- Strong documentation

**Weaknesses:**
- Complex for simple cases
- Verbose API

**Use When:**
- Need robust multi-agent
- Want code execution
- Building conversational systems

### 8. Baseline (Raw APIs)

**Strengths:**
- Complete control
- No framework overhead
- Direct API access
- Good for learning

**Weaknesses:**
- Everything is manual
- More code to write
- No abstractions

**Use When:**
- Learning fundamentals
- Need absolute control
- Frameworks are too opinionated

## Feature Matrix

| Feature | Letta | smol | Lang | Llama | Ollama | Crew | Auto | Base |
|---------|-------|------|------|-------|--------|------|------|------|
| Simple Setup | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| Memory | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐ |
| Tools | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| Multi-Agent | ⭐⭐ | ⭐ | ⭐⭐⭐⭐ | ⭐⭐ | ⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐ |
| RAG | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ |
| Integrations | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐ |
| Documentation | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | N/A |
| Community | ⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | N/A |

## Decision Tree

```
Need local/private? → Ollama
Need RAG primarily? → LlamaIndex or LangChain
Need multi-agent? → CrewAI or AutoGen
Need long-term memory? → Letta
Need simple/quick? → smolagents or Baseline
Need everything? → LangChain
```

## Cost Comparison

| Framework | API Costs | Compute | Complexity Tax |
|-----------|-----------|---------|----------------|
| Baseline | $$$ | Low | None |
| Ollama | $ (hardware) | High | None |
| smolagents | $$$ | Low | Low |
| Letta | $$$ | Medium | Medium |
| LangChain | $$$ | Low-Medium | Medium-High |
| LlamaIndex | $$$$ | Medium | Medium |
| CrewAI | $$$$ | Medium | Medium |
| AutoGen | $$$$ | Medium | High |

Note: More $ = higher costs. Complexity tax = overhead from framework abstractions.
