# Letta Sound Design - Quick Start

**TL;DR**: Exploring how Letta's persistent memory agents can revolutionize sound design workflows.

## What is This?

An experimental repository exploring the intersection of:
- **Letta** (AI agent framework with persistent memory)
- **Sound Design** (synthesis, audio processing, generative music)

## Why?

Sound design is iterative and relies heavily on memory:
- "What parameters made that sound 'warm'?"
- "Which synthesis technique worked for that texture?"
- "How did I achieve that effect last week?"

**Letta agents remember everything.** Imagine a sound design assistant that:
- Learns your sonic vocabulary
- Remembers successful techniques
- Suggests parameters based on previous explorations
- Builds knowledge across sessions

## Key Ideas

### 1. **SuperCollider Co-Designer**
Natural language → SuperCollider code
```
You: "Create a warm analog pad with slow filter modulation"
Agent: [Generates SuperCollider SynthDef]
You: "Make it brighter"
Agent: [Adjusts filter cutoff, remembers you prefer brightness]
```

### 2. **Rust-WASM Experiments**
High-performance audio in the browser + Letta managing creative state
- Real-time granular synthesis
- Intelligent parameter exploration
- Agent learns which parameters create which textures

### 3. **Stateful Sound Evolution**
Track every iteration, learn what works
```
Iteration 1: cutoff=800, resonance=0.3 → "too muddy" (rating: 3)
Iteration 2: cutoff=1200, resonance=0.3 → "better" (rating: 6)
Iteration 3: cutoff=2000, resonance=0.5 → "perfect!" (rating: 9)

Agent learns: Your "bright" = cutoff around 2000Hz
```

## Installation

```bash
# Clone
git clone https://github.com/yourusername/letta-sound-design.git
cd letta-sound-design

# Install
pip install -r requirements.txt

# Configure Letta
letta configure
```

## Quick Examples

### Example 1: Run the Stateful Tracker

```bash
cd prototypes/stateful
python evolution_tracker.py
```

### Example 2: Explore SuperCollider Tools

```python
from prototypes.supercollider.sc_tools import SuperColliderTools

tools = SuperColliderTools()
result = tools.generate_synthdef("warm bass sound")
print(result)
```

### Example 3: Build WASM Audio Module

```bash
cd prototypes/rust-wasm
wasm-pack build --target web
```

## Project Structure

```
letta-sound-design/
├── README.md              # Full vision and overview
├── QUICKSTART.md          # This file
├── docs/
│   └── IDEAS.md           # Deep dive into creative concepts
├── prototypes/
│   ├── supercollider/     # SC integration prototype
│   ├── rust-wasm/         # WASM audio experiments
│   └── stateful/          # Evolution tracking
└── examples/
    └── getting_started.md # Detailed getting started guide
```

## What Makes This Interesting?

**Traditional Sound Design Tools**: Forget everything between sessions

**With Letta**:
- ✅ Remembers your preferences across sessions
- ✅ Learns your sonic vocabulary ("warm", "bright", "aggressive")
- ✅ Builds knowledge over time
- ✅ Suggests based on previous successes
- ✅ Explains why sounds work

## Creative Applications

1. **Conversational Sound Design**: Describe sounds, get them made
2. **Evolving Generative Music**: Agent manages long-term compositional memory
3. **Sonic Palette Curator**: Intelligent sound library that understands your aesthetic
4. **Parameter Space Explorer**: Agent guides exploration, avoiding dead ends
5. **Collaborative Sound Design**: Shared agent memory across team members

## Next Steps

1. **Read** [`docs/IDEAS.md`](docs/IDEAS.md) for detailed concept explorations
2. **Try** the prototypes in `prototypes/`
3. **Experiment** with your own ideas
4. **Share** what you create!

## Philosophy

> "Sound design is as much about memory as it is about the present moment. What if our tools could remember with us?"

This project explores **augmenting** human creativity with persistent AI agents, not replacing it.

## Resources

- [Letta Documentation](https://docs.letta.com/)
- [SuperCollider](https://supercollider.github.io/)
- [Rust Audio](https://github.com/rust-audio)

## License

MIT - See LICENSE file

---

**Start exploring**: `cd prototypes/stateful && python evolution_tracker.py`
