# Architecture Patterns Guide

Common patterns and best practices for building agent systems.

## 1. Single Agent Patterns

### Simple Request-Response
```
User → Agent → Response
```
- Stateless interaction
- One-off queries
- Use: Simple Q&A, commands

### Conversational Agent
```
User ⇄ Agent (with memory)
```
- Maintains conversation state
- Remembers context
- Use: Chatbots, assistants

### Tool-Using Agent
```
User → Agent → Tool → Agent → Response
```
- Agent has access to external functions
- Makes decisions about tool usage
- Use: Task automation, API interactions

## 2. Multi-Agent Patterns

### Sequential Pipeline
```
Agent A → Agent B → Agent C → Result
```
- Linear workflow
- Each agent processes and passes to next
- Use: Assembly line tasks, refinement pipelines

**Example**: Research → Analysis → Writing

### Hierarchical
```
Manager Agent
    ↓
Worker Agents
```
- One agent delegates to others
- Centralized coordination
- Use: Complex task breakdown

**Example**: PM agent → Developer + Designer + Tester

### Collaborative Discussion
```
Agent A ⇄ Agent B ⇄ Agent C
```
- Agents debate and converge on solution
- Democratic decision making
- Use: Complex problem solving, peer review

**Example**: Agents discuss best approach

### Competitive
```
Agent A →
Agent B → Evaluator → Best Result
Agent C →
```
- Multiple agents solve same problem
- Best solution selected
- Use: Optimization, creative tasks

## 3. RAG Patterns

### Basic RAG
```
Query → Retrieval → LLM with Context → Response
```
- Retrieve relevant documents
- Augment prompt with context
- Use: Knowledge base Q&A

### Iterative RAG
```
Query → Retrieve → Evaluate → Re-query → Retrieve → LLM
```
- Multiple retrieval rounds
- Refines search based on intermediate results
- Use: Complex research tasks

### Agentic RAG
```
Agent decides:
  - What to retrieve
  - When to retrieve
  - How to use retrieved info
```
- Agent controls retrieval process
- Dynamic retrieval strategy
- Use: Adaptive knowledge work

## 4. Memory Patterns

### Short-Term (Window)
```
Keep last N messages
```
- Simple, bounded memory
- Good for conversations
- Use: Chat applications

### Long-Term (Persistent)
```
Store all interactions
Retrieve relevant past context
```
- Unlimited storage
- Semantic retrieval
- Use: Long-running agents, personalization

### Hierarchical Memory
```
Recent → Buffer
Important → Long-term
Summarized → Archive
```
- Multi-tier storage
- Automatic summarization
- Use: Complex stateful applications

## 5. Hybrid Patterns

### Multi-Agent RAG
```
Retrieval Agent → Research Agent → Writing Agent
                ↓
        Knowledge Base
```
- Combines multi-agent with RAG
- Specialized retrieval agent
- Use: Complex knowledge work

### Memory-Enhanced Tools
```
Agent (with memory) → Tools → Update Memory
```
- Tool results inform future decisions
- Learning from past tool usage
- Use: Adaptive automation

### Supervised Agent Network
```
Human-in-the-loop
    ↓
Orchestrator
    ↓
Agent Network
```
- Human oversight of agent system
- Approval gates
- Use: Critical tasks, learning systems

## Best Practices

### 1. Start Simple
- Begin with single agent
- Add complexity as needed
- Don't over-engineer

### 2. Clear Roles
- Each agent has specific purpose
- Avoid overlapping responsibilities
- Define clear interfaces

### 3. Error Handling
- Agents should handle tool failures
- Fallback strategies
- Graceful degradation

### 4. Observability
- Log agent decisions
- Track tool usage
- Monitor costs

### 5. Iteration
- Test with simple cases first
- Gradually increase complexity
- Measure and optimize

## Common Pitfalls

### Over-Agenting
Using multiple agents when one would suffice.
- **Solution**: Start with single agent, split only when necessary

### Memory Bloat
Keeping too much in context.
- **Solution**: Implement summarization, relevance filtering

### Tool Overload
Too many tools confuse the agent.
- **Solution**: Group related tools, limit to essentials

### Infinite Loops
Agents calling same tools repeatedly.
- **Solution**: Implement max iterations, loop detection

### Poor Prompts
Vague agent instructions lead to poor performance.
- **Solution**: Clear, specific system prompts with examples

## Pattern Selection Guide

**Choose Single Agent when:**
- Task is straightforward
- No need for specialization
- Simplicity is priority

**Choose Multi-Agent when:**
- Tasks need different expertise
- Work can be parallelized
- Complex coordination needed

**Choose RAG when:**
- Need to ground in specific knowledge
- Working with documents
- Reducing hallucinations

**Choose Memory when:**
- Context spans multiple sessions
- Personalization needed
- Learning from past interactions

## Further Reading

- [Framework Comparison](framework-comparison.md)
- [Best Practices](best-practices.md)
- Individual architecture READMEs
