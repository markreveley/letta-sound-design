# Stateful Sound Evolution

Track and learn from iterative sound design explorations using Letta's persistent memory.

## Concept

Sound design is inherently iterative. You tweak parameters, listen, adjust, repeat. But typically:
- **You forget** what worked and why
- **You lose track** of successful parameter combinations
- **You can't explain** why a sound is "better" than previous versions

**Letta's solution**: Track every iteration, correlate feedback with parameters, learn your aesthetic.

## How It Works

```
┌─────────────────────────────────────────────────┐
│  Iteration 1: Initial Sound                     │
│  Parameters: {cutoff: 800, res: 0.3}            │
│  Feedback: "Too muddy"                          │
│  Rating: 3/10                                   │
└─────────────────┬───────────────────────────────┘
                  │
                  │ Letta learns: "muddy" correlates with low cutoff
                  │
┌─────────────────▼───────────────────────────────┐
│  Iteration 2: Adjusted Sound                    │
│  Parameters: {cutoff: 1200, res: 0.3}           │
│  Feedback: "Better, but still not bright enough"│
│  Rating: 6/10                                   │
└─────────────────┬───────────────────────────────┘
                  │
                  │ Letta learns: user wants brighter → increase cutoff
                  │
┌─────────────────▼───────────────────────────────┐
│  Iteration 3: Further Adjusted                  │
│  Parameters: {cutoff: 2000, res: 0.5}           │
│  Feedback: "Perfect!"                           │
│  Rating: 9/10                                   │
└─────────────────┬───────────────────────────────┘
                  │
                  │ Letta stores: user's "bright" sweet spot
                  │ Future suggestions will use these parameters
```

## Features

### 1. **Parameter History Tracking**
Every iteration is stored with:
- Parameter values
- Audio features (spectral characteristics)
- User feedback (text + rating)
- Timestamp and context

### 2. **Correlation Learning**
Letta learns associations:
- "warm" → filter cutoff around 1200Hz
- "aggressive" → high resonance (>0.7)
- "smooth" → long attack envelope

### 3. **Intelligent Suggestions**
Based on history:
```
User: "Make it brighter"
Letta: [Searches memory for "bright" iterations]
       [Finds: successful "bright" sounds had cutoff > 2kHz]
       [Suggests: Increase cutoff to 2.5kHz]
```

### 4. **Evolution Visualization**
Track parameter evolution over time:
```
Iteration  Cutoff   Resonance  Rating
1          800      0.3        3
2          1200     0.3        6
3          2000     0.5        9
```

## Architecture

```python
┌────────────────────┐
│  Letta Agent       │
│  (Memory & Learn)  │
└─────────┬──────────┘
          │
          │ Stores iterations
          │ Learns correlations
          │ Suggests parameters
          │
┌─────────▼──────────┐
│  Evolution Tracker │
│  (Iteration Mgmt)  │
└─────────┬──────────┘
          │
          │ Records changes
          │ Analyzes audio
          │
┌─────────▼──────────┐
│  Sound Engine      │
│  (Synthesis)       │
└────────────────────┘
```

## Example Usage

### Basic Iteration Tracking

```python
from prototypes.stateful import SoundEvolutionTracker

# Create tracker with Letta agent
tracker = SoundEvolutionTracker(
    agent_name="sound_evolver",
    project_name="Dark Ambient Pad"
)

# Initial sound
params = {"cutoff": 800, "resonance": 0.3, "attack": 0.5}
tracker.try_parameters(params, feedback="Too muddy", rating=3)

# Iteration 2
params["cutoff"] = 1200
tracker.try_parameters(params, feedback="Better!", rating=6)

# Iteration 3
params["cutoff"] = 2000
params["resonance"] = 0.5
tracker.try_parameters(params, feedback="Perfect!", rating=9)

# Letta now knows your preferences
suggestion = tracker.suggest_next_for("I need another bright sound")
# → Suggests starting with cutoff=2000, res=0.5
```

### Conversational Evolution

```python
# Start a sound design session
session = EvolutionSession(tracker)

session.describe_goal("Create a warm bass sound")

# Agent generates initial parameters
session.generate_initial()

# Iterative refinement
session.refine("Too bright")
# → Agent reduces cutoff, adds chorus

session.refine("Good warmth, but add more punch")
# → Agent shortens attack, adds saturation

session.refine("Perfect!")
# → Agent stores successful parameters with learned associations
```

### Multi-Session Learning

```python
# Session 1: Monday
session1 = EvolutionSession(tracker, project="Track A")
session1.evolve_sound("warm pad")
# ... iterations ...
# Final parameters: cutoff=1200, chorus=0.3

# Session 2: Wednesday - Different project
session2 = EvolutionSession(tracker, project="Track B")
session2.evolve_sound("warm lead")
# Agent recalls: "warm" worked well with cutoff=1200 and chorus
# Suggests starting with similar parameters

# Session 3: Friday - Exploring
session3.ask_agent("What have we learned about 'warmth'?")
# Agent: "Based on our explorations, your 'warm' sounds typically have:
#         - Filter cutoff between 1000-1400 Hz
#         - Subtle chorus or detuning
#         - Moderate attack (0.3-0.7s)"
```

## Implementation

### Core Classes

#### `IterationRecord`
```python
@dataclass
class IterationRecord:
    iteration_id: str
    timestamp: datetime
    parameters: Dict[str, float]
    audio_features: AudioFeatures
    user_feedback: str
    rating: int  # 1-10
    context: Dict[str, Any]
```

#### `SoundEvolutionTracker`
```python
class SoundEvolutionTracker:
    def __init__(self, letta_agent, project_name):
        self.agent = letta_agent
        self.project = project_name
        self.iterations = []

    def try_parameters(self, params, feedback=None, rating=None):
        # Generate sound with parameters
        # Analyze audio features
        # Store in Letta's archival memory
        # Update correlations

    def suggest_next(self, goal: str = None):
        # Use Letta to suggest next parameters
        # Based on history and goal

    def analyze_evolution(self):
        # Visualize parameter changes over time
        # Show correlation between parameters and ratings
```

#### `CorrelationLearner`
```python
class CorrelationLearner:
    def learn_feedback_patterns(self, iterations):
        # Analyze feedback text + parameters
        # Build associations: "bright" → high cutoff
        # Store in agent's memory

    def suggest_adjustment(self, current_params, desired_change):
        # "Make it brighter" + current params
        # → Suggest specific parameter changes
```

## Letta Agent Configuration

```python
EVOLVER_AGENT_CONFIG = {
    "persona": """I am a sound design evolution assistant.
    I track every iteration of your sound design process and learn your preferences.
    I understand the relationship between parameters and sonic characteristics.
    I help you explore the parameter space efficiently.""",

    "tools": [
        "store_iteration",
        "search_similar_sounds",
        "analyze_parameter_trends",
        "suggest_parameter_adjustment",
        "explain_evolution",
    ],

    "memory_schema": {
        "core_memory": {
            "current_project": "...",
            "learned_correlations": {
                "bright": "cutoff > 2000",
                "warm": "cutoff 1000-1400 + chorus",
                "aggressive": "resonance > 0.7"
            },
            "user_preferences": {
                "favorite_filter_range": [1000, 2000],
                "preferred_envelope": "slow attack"
            }
        },
        "archival_memory": [
            # All iterations from all projects
            # Searchable by parameters, feedback, ratings
        ]
    }
}
```

## Advanced Features

### Parameter Space Exploration

```python
# Letta suggests unexplored regions
suggestions = tracker.suggest_explorations()
# → "We haven't tried high resonance with slow attack yet"

# Grid search guided by Letta
tracker.explore_parameter_grid(
    param_ranges={"cutoff": [500, 2000], "resonance": [0.1, 0.9]},
    guided_by_agent=True  # Agent prioritizes promising regions
)
```

### Regression Analysis

```python
# Learn parameter→rating relationships
model = tracker.build_preference_model()

# Predict rating for unseen parameters
predicted_rating = model.predict({"cutoff": 1500, "resonance": 0.4})

# Find optimal parameters
optimal = model.find_maximum_rating()
```

### Evolution Replay

```python
# Recreate the entire evolution
tracker.replay_evolution(speed=2.0)  # 2x speed
# Plays back all iterations with parameter changes

# Explain the evolution
explanation = tracker.explain_evolution()
# → "We started with muddy sound (low cutoff),
#     increased brightness by raising cutoff,
#     added resonance for character"
```

## Memory Schema

### Archival Memory Entry Example

```json
{
  "type": "iteration",
  "iteration_id": "iter_2024_001_003",
  "project": "Dark Ambient Pad",
  "parameters": {
    "filter_cutoff": 2000,
    "filter_resonance": 0.5,
    "envelope_attack": 0.5,
    "envelope_release": 2.0,
    "lfo_rate": 0.3
  },
  "audio_features": {
    "spectral_centroid": 1850,
    "brightness": 0.72,
    "roughness": 0.35
  },
  "feedback": "Perfect! This is exactly what I wanted",
  "rating": 9,
  "timestamp": "2024-01-15T14:30:00Z",
  "iteration_number": 3,
  "previous_iteration": "iter_2024_001_002"
}
```

### Core Memory Updates

```json
{
  "learned_correlations": {
    "bright": {
      "parameters": {"cutoff": "> 1800"},
      "confidence": 0.85,
      "sample_size": 12
    },
    "warm": {
      "parameters": {"cutoff": "1000-1400", "chorus_depth": "> 0.2"},
      "confidence": 0.92,
      "sample_size": 18
    }
  }
}
```

## Use Cases

### 1. Learning Your Aesthetic
Build a model of your sonic preferences over time.

### 2. Explaining Choices
"Why does this sound work?" → Agent explains parameter choices.

### 3. Recreating Sounds
"Make something like that sound from last week" → Agent recalls parameters.

### 4. Efficient Exploration
Agent suggests promising parameter regions, avoids dead ends.

### 5. Knowledge Transfer
Share learned correlations between projects or collaborators.

## Future Enhancements

- [ ] Visual parameter space exploration (3D plots)
- [ ] Genetic algorithm guided by Letta's memory
- [ ] Multi-objective optimization (brightness + warmth)
- [ ] Export evolution as a tutorial/walkthrough
- [ ] Collaborative learning (pool knowledge from multiple users)

## Integration with Other Prototypes

### With SuperCollider
- Track SynthDef parameter evolution
- Learn which synthesis techniques work best

### With Rust-WASM
- Track web-based granular synthesis explorations
- Share parameter learnings across platforms

## Philosophy

> **"Sound design is a conversation between intention and discovery."**
>
> Letta helps you remember the conversation, learn from it, and build upon it.

The goal is not to automate sound design, but to augment your memory and accelerate your exploration of the parameter space.
