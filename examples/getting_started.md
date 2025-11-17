# Getting Started with Letta Sound Design

This guide will help you get started with the Letta Sound Design experiments.

## Prerequisites

### Required
- Python 3.10 or higher
- pip (Python package manager)

### Optional (for specific prototypes)
- **SuperCollider**: For SC integration ([download](https://supercollider.github.io/))
- **Rust**: For WASM experiments ([install](https://rustup.rs/))
- **Node.js**: For web interface demos

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/letta-sound-design.git
cd letta-sound-design
```

### 2. Install Python Dependencies

```bash
# Basic installation
pip install -r requirements.txt

# Or install with optional dependencies
pip install -e ".[all]"
```

### 3. Install Letta

```bash
pip install letta
```

### 4. Configure Letta

```bash
# Initialize Letta (first time setup)
letta configure

# Follow the prompts to set up your LLM provider (OpenAI, Anthropic, etc.)
```

## Quick Start Examples

### Example 1: Stateful Sound Evolution

Track iterations of sound design and learn from feedback.

```bash
cd prototypes/stateful
python evolution_tracker.py
```

This will demonstrate:
- Creating an evolution tracker
- Recording parameter iterations
- Learning from user feedback
- Analyzing evolution trends

### Example 2: SuperCollider Integration

Generate SuperCollider code from natural language descriptions.

**Prerequisites**: SuperCollider must be installed and running.

```python
from prototypes.supercollider.sc_tools import SuperColliderTools

# Create tools instance
sc_tools = SuperColliderTools()

# Generate a SynthDef
result = sc_tools.generate_synthdef(
    description="warm analog pad with slow filter modulation",
    context={"genre": "ambient", "mood": "calm"}
)

print(result)
```

### Example 3: Rust-WASM Audio

Build and run a WebAssembly audio experiment.

**Prerequisites**: Rust and wasm-pack must be installed.

```bash
cd prototypes/rust-wasm

# Build the WASM module
wasm-pack build --target web

# Serve the web demo
cd web
python -m http.server 8000

# Open http://localhost:8000 in your browser
```

## Creating Your First Letta Sound Designer Agent

### Step 1: Create an Agent

```python
from letta import create_client, LLMConfig, EmbeddingConfig

# Create Letta client
client = create_client()

# Create a sound designer agent
agent = client.create_agent(
    name="my_sound_designer",
    persona="""I am an expert sound designer specializing in synthesis.
    I help create and refine sounds through natural conversation.
    I remember your preferences and build upon previous work.""",
    human="""A musician and sound designer exploring creative sound synthesis.""",
)

print(f"Created agent: {agent.name}")
```

### Step 2: Have a Conversation

```python
# Start a sound design conversation
response = agent.send_message(
    "I need to create a warm bass sound for a downtempo track"
)
print(response)

# Iterative refinement
response = agent.send_message("Make it a bit brighter")
print(response)

# The agent remembers context
response = agent.send_message("Perfect! Save this for later")
print(response)
```

### Step 3: Add Custom Tools

```python
from letta import tool

# Define a custom tool for sound synthesis
@tool
def synthesize_sound(parameters: dict) -> str:
    """
    Synthesize a sound with given parameters.

    Args:
        parameters: Dictionary of synthesis parameters

    Returns:
        Status message
    """
    # Your synthesis code here
    print(f"Synthesizing with: {parameters}")
    return f"Sound generated with parameters: {parameters}"

# Register the tool with your agent
client.add_tool(synthesize_sound)
client.update_agent(agent.id, tools=[synthesize_sound.name])

# Now the agent can use this tool
response = agent.send_message(
    "Create a bass sound with cutoff at 800Hz and resonance at 0.3"
)
```

## Understanding the Project Structure

```
letta-sound-design/
├── docs/                      # Documentation and ideas
│   └── IDEAS.md               # Detailed concept explorations
│
├── prototypes/                # Experimental implementations
│   ├── supercollider/         # SuperCollider integration
│   │   ├── sc_tools.py        # Letta tools for SC
│   │   └── example_agent.py   # Example agent config
│   │
│   ├── rust-wasm/             # WebAssembly audio
│   │   ├── src/               # Rust source code
│   │   └── web/               # Web interface
│   │
│   └── stateful/              # Stateful evolution tracking
│       └── evolution_tracker.py
│
├── examples/                  # Usage examples
│   └── getting_started.md     # This file
│
└── requirements.txt           # Python dependencies
```

## Next Steps

### Explore the Ideas Document

Read [`docs/IDEAS.md`](../docs/IDEAS.md) for detailed explorations of creative possibilities at the intersection of Letta and sound design.

### Try the Prototypes

Each prototype directory has its own README with specific instructions:
- [`prototypes/supercollider/README.md`](../prototypes/supercollider/README.md)
- [`prototypes/rust-wasm/README.md`](../prototypes/rust-wasm/README.md)
- [`prototypes/stateful/README.md`](../prototypes/stateful/README.md)

### Build Your Own

Use these prototypes as starting points for your own experiments:
- Combine stateful tracking with SuperCollider
- Add your own synthesis algorithms to the WASM module
- Create specialized agents for specific sound design tasks

## Troubleshooting

### Letta Configuration Issues

```bash
# Reset Letta configuration
rm -rf ~/.letta
letta configure
```

### SuperCollider Connection Issues

Make sure SuperCollider server is running:
```bash
# In SuperCollider IDE
s.boot;  // Start the server
```

### WASM Build Errors

Make sure you have the WASM target:
```bash
rustup target add wasm32-unknown-unknown
```

## Resources

- [Letta Documentation](https://docs.letta.com/)
- [Letta GitHub](https://github.com/letta-ai/letta)
- [SuperCollider Documentation](https://doc.sccode.org/)
- [Rust Audio](https://github.com/rust-audio)

## Getting Help

- Open an issue on GitHub
- Check the Letta Discord community
- Read the detailed IDEAS.md document

## Contributing

This is an experimental research project. Contributions, ideas, and experiments are welcome!

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License - See LICENSE file for details
