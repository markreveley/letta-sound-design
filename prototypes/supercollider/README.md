# SuperCollider Integration Prototype

This prototype demonstrates Letta agents interfacing with SuperCollider for intelligent sound design.

## Concept

A Letta agent that:
- Translates natural language descriptions into SuperCollider code
- Remembers successful synthesis techniques across sessions
- Iteratively refines sounds based on conversational feedback
- Builds a growing library of SynthDefs

## Features

### 1. Natural Language → SynthDef
```
"Create a warm analog pad with slow filter modulation"
↓
[Letta generates SuperCollider SynthDef code]
```

### 2. Iterative Refinement
```
"Make it darker" → adjusts filter cutoff
"Add more movement" → increases modulation depth
"Perfect!" → stores successful parameters
```

### 3. Persistent Memory
- Remembers what "warm", "bright", "aggressive" mean to you
- Stores successful synthesis techniques
- Recalls which SynthDefs worked for which contexts

## Architecture

```
┌─────────────────┐
│  Letta Agent    │
│  (Sound Designer)│
└────────┬────────┘
         │
         │ Uses tools:
         │ - generate_synthdef()
         │ - execute_sclang()
         │ - modify_parameters()
         │
┌────────▼────────┐
│  SC Interface   │
│  (Python bridge)│
└────────┬────────┘
         │
         │ OSC/sclang
         │
┌────────▼────────┐
│  SuperCollider  │
│  (Synthesis)    │
└─────────────────┘
```

## Files

- `sc_tools.py` - Letta tools for SuperCollider interaction
- `sc_interface.py` - SuperCollider bridge/communication
- `agent_config.py` - Letta agent configuration
- `examples/` - Example interactions and use cases
- `synthdefs/` - Library of generated SynthDefs

## Usage

### Prerequisites
1. Install SuperCollider: https://supercollider.github.io/
2. Start SuperCollider server (`scsynth` or `supernova`)
3. Install Python dependencies: `pip install -r requirements.txt`

### Basic Example

```python
from prototypes.supercollider import create_sound_designer_agent

# Create agent
agent = create_sound_designer_agent()

# Design a sound
response = agent.run("Create a deep sub bass with a punchy envelope")

# Refine it
response = agent.run("Make the attack a bit slower")

# Save it
response = agent.run("Perfect! Save this as 'punchy_sub_bass'")
```

### Advanced: Conversational Sound Design Session

```python
# Start a sound design session
session = SoundDesignSession(agent)

session.new_project("Dark Ambient Track")

# Agent has context: dark ambient
session.ask("I need a foundation sound")
# → Agent suggests and creates dark pad

session.ask("Make it more unsettling")
# → Adds detuning, dissonance

session.ask("Add some movement")
# → Adds slow LFO modulation

# Agent remembers entire design process
session.ask("Why does this sound work?")
# → Explains the parameters and choices made
```

## Example Interactions

### Example 1: Learning User's Vocabulary

```
Session 1:
User: "Create a warm sound"
Agent: [Creates sound with low-pass filter @ 800Hz]
User: "Too muffled, warmer but brighter"
Agent: [Adjusts to 1200Hz, adds slight chorus]
User: "Perfect!"
Agent: [Stores: user's "warm" = LP@1200Hz + chorus, NOT 800Hz]

Session 2:
User: "I need warmth"
Agent: "I'll create a sound with the brightness we discovered last time"
       [Generates with learned parameters]
```

### Example 2: Building on Previous Work

```
User: "Remember that bass we made last week?"
Agent: [Searches archival memory]
       "Yes, the 'punchy_sub_bass' with the aggressive envelope"
User: "Make a variation that's more sustained"
Agent: [Recalls parameters, adjusts envelope]
       "Here's a variation with longer release..."
```

### Example 3: Context-Aware Suggestions

```
Agent Core Memory: {current_project: "Dark Ambient", bpm: 80}

User: "I need a percussion element"
Agent: "For dark ambient, I'd suggest a subtle, textural hit
       rather than traditional percussion. How about a
       filtered noise burst with reverb?"
User: "Yes, perfect"
Agent: [Generates contextually appropriate sound]
```

## Technical Details

### Tool Implementations

#### `generate_synthdef(description: str) → str`
Uses Letta's LLM to translate natural language to SuperCollider code.
Accesses archival memory to incorporate learned techniques.

#### `execute_sclang(code: str) → dict`
Sends code to SuperCollider server via OSC or sclang pipe.
Returns execution results, errors, or audio output path.

#### `modify_parameters(synthdef_name: str, changes: dict) → str`
Updates specific parameters in an existing SynthDef.
Useful for iterative refinement without regenerating entire code.

#### `analyze_synthdef(code: str) → dict`
Extracts parameters, structure, synthesis technique from SynthDef.
Enables semantic search and comparison.

#### `store_synthdef(name: str, code: str, tags: list, context: dict)`
Stores SynthDef in agent's archival memory with:
- The code itself
- Semantic tags
- Context (what project, what goal)
- Parameter values
- User feedback

### Memory Schema

**Core Memory**:
```json
{
  "current_project": {
    "name": "Dark Ambient Track",
    "genre": "ambient",
    "bpm": 80,
    "key": "D minor"
  },
  "user_vocabulary": {
    "warm": "low-pass @ 1200Hz + chorus",
    "bright": "high-shelf boost + sparkle",
    "aggressive": "resonance > 0.7 + distortion"
  },
  "preferred_techniques": [
    "subtractive synthesis",
    "filtered noise",
    "slow modulation"
  ]
}
```

**Archival Memory** (examples):
```json
{
  "type": "synthdef",
  "name": "warm_analog_pad",
  "code": "SynthDef(\\warmPad, { |out=0, freq=440| ... })",
  "tags": ["pad", "warm", "analog", "modulated"],
  "parameters": {
    "filter_cutoff": 1200,
    "resonance": 0.3,
    "lfo_rate": 0.5
  },
  "context": {
    "project": "Dark Ambient Track",
    "user_feedback": "Perfect!"
  },
  "created_at": "2024-01-15T10:30:00Z"
}
```

## SuperCollider Code Examples

### Example Generated SynthDef

Based on: "Create a warm analog pad with slow filter modulation"

```supercollider
SynthDef(\warmAnalogPad, { |out=0, freq=440, amp=0.5, gate=1|
    var sig, env, filterEnv, lfo;

    // Multiple detuned oscillators for analog warmth
    sig = Mix([
        Saw.ar(freq * 1.0),
        Saw.ar(freq * 1.01),  // Slight detune
        Saw.ar(freq * 0.99)
    ]);

    // Slow LFO for filter modulation
    lfo = SinOsc.kr(0.3).range(0.3, 1.0);

    // Low-pass filter for warmth
    sig = MoogFF.ar(sig, freq * 2 * lfo, 0.3);

    // Chorus for width
    sig = sig + CombC.ar(sig, 0.1, 0.03, 0.2);

    // Envelope
    env = EnvGen.kr(Env.asr(1.5, 1, 2), gate, doneAction: 2);

    sig = sig * env * amp;

    Out.ar(out, sig ! 2);  // Stereo
}).add;
```

## Future Enhancements

- [ ] Real-time parameter control via OSC
- [ ] Audio analysis feedback loop (generate → analyze → refine)
- [ ] Multi-agent collaboration (one generates, another mixes)
- [ ] Visual representation of synthesis architecture
- [ ] Export to other formats (Pure Data, Max/MSP)
- [ ] Integration with DAWs via OSC/MIDI

## Resources

- [SuperCollider Documentation](https://doc.sccode.org/)
- [Letta Documentation](https://docs.letta.com/)
- [OSC Protocol](https://opensoundcontrol.stanford.edu/)
