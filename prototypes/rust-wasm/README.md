# Rust-WASM Audio Experiments

High-performance web audio experiments using Rust compiled to WebAssembly, with Letta agents managing creative exploration and state.

## Concept

Combine the performance of Rust DSP code with the intelligence of Letta agents:
- **Rust/WASM**: Real-time audio processing in the browser
- **Letta Agent**: Manages parameter exploration, remembers successful experiments
- **Web Interface**: Interactive control and visualization

## Why Rust-WASM for Audio?

1. **Performance**: Near-native speed in the browser
2. **Safety**: Rust's memory safety prevents audio glitches
3. **Portability**: Runs anywhere with a modern browser
4. **Real-time**: Audio Worklets for glitch-free processing

## Architecture

```
┌─────────────────────┐
│   Web UI            │
│   (React/Svelte)    │
└──────────┬──────────┘
           │
           │ WebSocket / HTTP
           │
┌──────────▼──────────┐
│   Letta Agent       │
│   (Parameter Brain) │
└──────────┬──────────┘
           │
           │ Manages experiments
           │ Suggests parameters
           │ Remembers successes
           │
┌──────────▼──────────┐
│   Rust WASM Module  │
│   (DSP Engine)      │
└──────────┬──────────┘
           │
┌──────────▼──────────┐
│   Web Audio API     │
│   (Audio Output)    │
└─────────────────────┘
```

## Experiments

### 1. Evolving Granular Synthesizer

**Concept**: Letta guides exploration of granular synthesis parameters.

**User Flow**:
```
User: "Make this more glitchy"
Letta: [Reduces grain size, increases density randomness]
User: "Interesting! But less harsh"
Letta: [Adds low-pass filtering, reduces grain overlap]
User: "Perfect!"
Letta: [Stores: user's "glitchy but smooth" = small grains + filtering]
```

**Rust DSP**: Efficient granular synthesis engine
**Letta Role**: Learns aesthetic preferences, suggests parameter directions

### 2. Interactive Feedback Network

**Concept**: Complex feedback delays with Letta managing the chaos.

**Rust DSP**: Multi-tap feedback delay network
**Letta Role**:
- Prevents uncontrolled feedback (stability monitoring)
- Suggests interesting feedback routings
- Remembers which topologies create which textures

### 3. Spectral Transformation Playground

**Concept**: FFT-based spectral effects with intelligent parameter evolution.

**Rust DSP**: Real-time FFT processing (spectral freeze, blur, morph)
**Letta Role**:
- Suggests complementary spectral transformations
- Tracks which effects work for which source material
- Evolves effect chains over time

## Project Structure

```
rust-wasm/
├── Cargo.toml                # Rust dependencies
├── src/
│   ├── lib.rs                # WASM bindings
│   ├── granular.rs           # Granular synthesis
│   ├── feedback.rs           # Feedback network
│   ├── spectral.rs           # Spectral effects
│   └── utils.rs              # Audio utilities
├── web/
│   ├── index.html            # Web interface
│   ├── app.js                # UI logic
│   ├── audio-worklet.js      # Audio Worklet processor
│   └── style.css             # Styles
├── letta-backend/
│   ├── agent.py              # Letta agent configuration
│   ├── server.py             # WebSocket/HTTP server
│   └── tools.py              # Custom tools for audio experiments
└── examples/
    └── evolving_granular.py  # Usage examples
```

## Getting Started

### Prerequisites

```bash
# Install Rust
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh

# Add WASM target
rustup target add wasm32-unknown-unknown

# Install wasm-pack
cargo install wasm-pack

# Install Python dependencies
pip install letta fastapi uvicorn websockets
```

### Build the WASM Module

```bash
cd prototypes/rust-wasm
wasm-pack build --target web
```

### Run the Backend

```bash
cd letta-backend
python server.py
```

### Open the Web Interface

```bash
cd web
python -m http.server 8000
# Open http://localhost:8000
```

## Example: Evolving Granular Synthesizer

### Rust Code (src/granular.rs)

```rust
use wasm_bindgen::prelude::*;

#[wasm_bindgen]
pub struct GranularSynth {
    grain_size: usize,      // In samples
    grain_density: f32,     // Grains per second
    pitch_variation: f32,   // 0.0 to 1.0
    position_jitter: f32,   // 0.0 to 1.0
    buffer: Vec<f32>,
    // ... internal state
}

#[wasm_bindgen]
impl GranularSynth {
    #[wasm_bindgen(constructor)]
    pub fn new(sample_rate: f32) -> GranularSynth {
        // Initialize synthesizer
    }

    pub fn set_grain_size(&mut self, size_ms: f32) {
        self.grain_size = (size_ms * self.sample_rate / 1000.0) as usize;
    }

    pub fn set_density(&mut self, density: f32) {
        self.grain_density = density.clamp(0.1, 100.0);
    }

    pub fn process(&mut self, output: &mut [f32]) {
        // Generate grains and fill output buffer
    }
}
```

### Letta Agent Integration

```python
from letta import create_agent

# Create agent for granular exploration
agent = create_agent(
    name="granular_explorer",
    persona="""I help explore granular synthesis parameters.
    I learn what sounds you like and suggest interesting directions.
    I remember successful parameter combinations."""
)

# Agent has custom tools:
@tool
def set_granular_parameters(grain_size: float, density: float, jitter: float):
    """Set granular synthesis parameters"""
    # Send to WASM module via WebSocket
    send_to_wasm({
        "grain_size": grain_size,
        "density": density,
        "position_jitter": jitter
    })

@tool
def analyze_current_sound():
    """Get audio analysis of current output"""
    # Analyze spectral characteristics
    # Return features for agent to reason about

# Agent conversation
response = agent.run("Make this sound more textured")
# Agent adjusts parameters based on learned associations
```

### Web Interface

```javascript
// app.js
import init, { GranularSynth } from './pkg/rust_wasm_audio.js';

// Initialize WASM
await init();

// Create Audio Worklet
const audioContext = new AudioContext();
await audioContext.audioWorklet.addModule('audio-worklet.js');

// Create granular synth
const granularNode = new AudioWorkletNode(audioContext, 'granular-processor');

// WebSocket connection to Letta backend
const ws = new WebSocket('ws://localhost:8001/ws');

ws.onmessage = (event) => {
    const params = JSON.parse(event.data);
    // Update WASM parameters
    granularNode.port.postMessage(params);
};

// User feedback
document.getElementById('feedback-btn').onclick = () => {
    const feedback = document.getElementById('feedback-input').value;
    fetch('http://localhost:8001/feedback', {
        method: 'POST',
        body: JSON.stringify({ feedback, current_params: getCurrentParams() })
    });
};
```

## Letta Agent Capabilities

### Memory Structure

**Core Memory**:
```json
{
  "current_experiment": "granular_texture",
  "user_preferences": {
    "glitchy": "grain_size < 20ms, high density variation",
    "smooth": "grain_size > 100ms, low jitter",
    "ethereal": "long grains, low density, high pitch variation"
  },
  "exploration_mode": "guided"  // or "random", "evolutionary"
}
```

**Archival Memory**:
- Parameter sets with user ratings
- Successful experiments with context
- Failed experiments (to avoid repeating)
- Source material characteristics

### Agent Behaviors

**1. Guided Exploration**
```
User: "Make it more interesting"
Agent: [Searches memory for "interesting" parameters]
       [Suggests: increase grain size variation]
       [Applies change, monitors user reaction]
```

**2. Learning Aesthetics**
```
User: "Too harsh" (for 3rd time about high frequencies)
Agent: [Updates model: user is sensitive to high frequencies]
       [Future suggestions: includes low-pass filtering]
```

**3. Contextual Suggestions**
```
Agent: [Analyzes current audio: mostly low frequencies]
       [Suggests: "Want to add some high-frequency shimmer?"]
User: "Yes!"
Agent: [Adds high-passed grain layer]
```

## Advanced Features

### Multi-Agent Collaboration

```python
# Granular Agent: Manages grain parameters
granular_agent = create_agent("granular_explorer", ...)

# Filter Agent: Manages filtering/EQ
filter_agent = create_agent("filter_designer", ...)

# Coordinator Agent: High-level aesthetic decisions
coordinator = create_agent("sound_coordinator", ...)

# User: "Create an evolving ambient texture"
# Coordinator delegates:
#   - Granular agent: Creates base texture
#   - Filter agent: Adds spectral evolution
#   - Both report back, coordinator ensures coherence
```

### Evolutionary Parameter Search

```python
class EvolutionaryExplorer:
    def __init__(self, letta_agent):
        self.agent = letta_agent
        self.population = []

    def evolve(self, user_feedback):
        # Generate parameter variations
        # User rates sounds
        # Letta agent guides mutations based on memory
        # Converges on user's aesthetic
```

## Future Experiments

- [ ] Neural network-controlled audio (tiny ML models in WASM)
- [ ] Collaborative multi-user experiments (shared Letta memory)
- [ ] Live coding interface with Letta suggestions
- [ ] Audio-reactive visuals (Rust-WASM for graphics too)
- [ ] Mobile support (Progressive Web App)

## Technical Notes

### Performance Optimization

- Use `wasm-opt` for size/speed optimization
- Audio Worklet runs on separate thread (no main thread blocking)
- Minimize WebSocket message frequency (batch parameter updates)
- Use `SharedArrayBuffer` for zero-copy audio data (where supported)

### Browser Compatibility

- Requires Audio Worklet support (Chrome 66+, Firefox 76+)
- WASM is widely supported
- `SharedArrayBuffer` requires special headers (security)

## Resources

- [Rust Audio Libraries](https://github.com/rust-audio)
- [wasm-bindgen Book](https://rustwasm.github.io/wasm-bindgen/)
- [Web Audio API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API)
- [Audio Worklet](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorklet)
