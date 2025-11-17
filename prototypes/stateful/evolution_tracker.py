"""
Stateful Sound Evolution Tracker

Tracks iterations of sound design explorations and learns from feedback.
Integrates with Letta agents for persistent memory and intelligent suggestions.
"""

from dataclasses import dataclass, asdict
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime
import json
import uuid


@dataclass
class AudioFeatures:
    """
    Audio features extracted from a sound.
    These help Letta understand sonic characteristics beyond parameters.
    """
    spectral_centroid: float  # "Brightness"
    spectral_rolloff: float   # High-frequency content
    zero_crossing_rate: float # "Noisiness"
    rms_energy: float         # Overall loudness
    roughness: Optional[float] = None  # Perceived roughness/harshness

    def to_dict(self) -> Dict:
        return asdict(self)


@dataclass
class IterationRecord:
    """
    A single iteration in the sound design evolution.
    """
    iteration_id: str
    timestamp: datetime
    iteration_number: int
    parameters: Dict[str, float]
    audio_features: Optional[AudioFeatures]
    user_feedback: Optional[str]
    rating: Optional[int]  # 1-10 scale
    context: Dict[str, Any]
    previous_iteration: Optional[str] = None

    def to_dict(self) -> Dict:
        return {
            "iteration_id": self.iteration_id,
            "timestamp": self.timestamp.isoformat(),
            "iteration_number": self.iteration_number,
            "parameters": self.parameters,
            "audio_features": self.audio_features.to_dict() if self.audio_features else None,
            "user_feedback": self.user_feedback,
            "rating": self.rating,
            "context": self.context,
            "previous_iteration": self.previous_iteration
        }


class SoundEvolutionTracker:
    """
    Tracks the evolution of sound design iterations and integrates with Letta agents.
    """

    def __init__(
        self,
        agent_name: str = "sound_evolver",
        project_name: str = "Untitled Project",
        letta_agent = None  # Would be actual Letta agent instance
    ):
        self.agent_name = agent_name
        self.project_name = project_name
        self.letta_agent = letta_agent
        self.iterations: List[IterationRecord] = []
        self.current_iteration_number = 0

    def try_parameters(
        self,
        parameters: Dict[str, float],
        audio_features: Optional[AudioFeatures] = None,
        feedback: Optional[str] = None,
        rating: Optional[int] = None,
        context: Optional[Dict[str, Any]] = None
    ) -> IterationRecord:
        """
        Try a set of parameters and record the iteration.

        Args:
            parameters: Sound parameters (e.g., {"cutoff": 1200, "resonance": 0.3})
            audio_features: Extracted audio features (optional)
            feedback: User's textual feedback (optional)
            rating: Numerical rating 1-10 (optional)
            context: Additional context (optional)

        Returns:
            The created IterationRecord
        """
        self.current_iteration_number += 1

        iteration = IterationRecord(
            iteration_id=f"iter_{uuid.uuid4().hex[:8]}",
            timestamp=datetime.now(),
            iteration_number=self.current_iteration_number,
            parameters=parameters.copy(),
            audio_features=audio_features,
            user_feedback=feedback,
            rating=rating,
            context=context or {"project": self.project_name},
            previous_iteration=self.iterations[-1].iteration_id if self.iterations else None
        )

        self.iterations.append(iteration)

        # Store in Letta's archival memory
        if self.letta_agent:
            self._store_in_letta_memory(iteration)

        # Learn from this iteration
        self._learn_from_iteration(iteration)

        return iteration

    def _store_in_letta_memory(self, iteration: IterationRecord):
        """
        Store iteration in Letta's archival memory.
        In a real implementation, this would use Letta's API.
        """
        memory_entry = {
            "type": "sound_iteration",
            **iteration.to_dict()
        }

        # Pseudo-code for Letta integration
        # self.letta_agent.archival_memory_insert(json.dumps(memory_entry))

        print(f"[Letta] Stored iteration {iteration.iteration_id} in archival memory")

    def _learn_from_iteration(self, iteration: IterationRecord):
        """
        Learn patterns from this iteration.
        Updates the agent's understanding of parameter-feedback correlations.
        """
        if not iteration.user_feedback or iteration.rating is None:
            return

        # Analyze feedback sentiment and keywords
        feedback_lower = iteration.user_feedback.lower()

        # Extract descriptive words
        descriptors = []
        descriptor_keywords = {
            "bright": ["bright", "brilliant", "sparkling"],
            "dark": ["dark", "murky", "muddy"],
            "warm": ["warm", "cozy", "smooth"],
            "harsh": ["harsh", "aggressive", "sharp"],
            "smooth": ["smooth", "silky", "creamy"],
        }

        for descriptor, keywords in descriptor_keywords.items():
            if any(kw in feedback_lower for kw in keywords):
                descriptors.append(descriptor)

        # If high rating, learn positive associations
        if iteration.rating >= 7 and descriptors:
            for descriptor in descriptors:
                self._update_learned_correlation(descriptor, iteration.parameters, positive=True)

        # If low rating, learn negative associations
        if iteration.rating <= 4 and descriptors:
            for descriptor in descriptors:
                self._update_learned_correlation(descriptor, iteration.parameters, positive=False)

    def _update_learned_correlation(
        self,
        descriptor: str,
        parameters: Dict[str, float],
        positive: bool
    ):
        """
        Update learned correlations between descriptors and parameters.
        In a real implementation, this would update Letta's core memory.
        """
        sentiment = "positive" if positive else "negative"
        print(f"[Learning] '{descriptor}' has {sentiment} correlation with {parameters}")

        # Pseudo-code for Letta integration
        # self.letta_agent.core_memory_append(
        #     f"Learned: {descriptor} → {parameters} ({sentiment})"
        # )

    def suggest_next(
        self,
        goal: Optional[str] = None,
        constraints: Optional[Dict[str, Any]] = None
    ) -> Dict[str, float]:
        """
        Suggest next parameters to try based on history.

        Args:
            goal: Optional goal description (e.g., "make it brighter")
            constraints: Optional parameter constraints

        Returns:
            Suggested parameters
        """
        if not self.iterations:
            return self._suggest_initial_parameters(goal)

        # Get recent successful iterations
        successful = [it for it in self.iterations if it.rating and it.rating >= 7]

        if not successful:
            # No successful iterations yet, try variations
            last = self.iterations[-1]
            return self._suggest_variation(last.parameters, goal)

        # Use Letta agent to suggest based on goal and history
        if self.letta_agent and goal:
            return self._agent_suggest(goal, successful)

        # Fallback: Return parameters from best iteration
        best = max(successful, key=lambda it: it.rating or 0)
        return best.parameters.copy()

    def _suggest_initial_parameters(self, goal: Optional[str]) -> Dict[str, float]:
        """Suggest initial parameters for first iteration."""
        # Default safe starting point
        defaults = {
            "cutoff": 1000,
            "resonance": 0.3,
            "attack": 0.5,
            "release": 1.0
        }

        # Adjust based on goal if provided
        if goal:
            goal_lower = goal.lower()
            if "bright" in goal_lower:
                defaults["cutoff"] = 2000
            elif "warm" in goal_lower or "dark" in goal_lower:
                defaults["cutoff"] = 800

            if "aggressive" in goal_lower or "sharp" in goal_lower:
                defaults["resonance"] = 0.7

        return defaults

    def _suggest_variation(
        self,
        current_params: Dict[str, float],
        goal: Optional[str]
    ) -> Dict[str, float]:
        """Suggest a variation of current parameters."""
        variation = current_params.copy()

        if goal:
            goal_lower = goal.lower()

            # Simple heuristics for parameter adjustment
            if "bright" in goal_lower and "cutoff" in variation:
                variation["cutoff"] *= 1.3

            if "dark" in goal_lower and "cutoff" in variation:
                variation["cutoff"] *= 0.7

            if "more" in goal_lower and "resonance" in variation:
                variation["resonance"] = min(0.95, variation["resonance"] * 1.2)

            if "less" in goal_lower and "resonance" in variation:
                variation["resonance"] = max(0.1, variation["resonance"] * 0.8)

        return variation

    def _agent_suggest(
        self,
        goal: str,
        successful_iterations: List[IterationRecord]
    ) -> Dict[str, float]:
        """
        Use Letta agent to suggest parameters based on goal and history.
        In a real implementation, this would query the Letta agent.
        """
        # Pseudo-code for Letta integration
        # prompt = f"Based on our previous successful sounds, suggest parameters for: {goal}"
        # response = self.letta_agent.run(prompt)
        # return parse_parameters_from_response(response)

        # Fallback
        return successful_iterations[-1].parameters.copy()

    def analyze_evolution(self) -> Dict[str, Any]:
        """
        Analyze the evolution of parameters over iterations.

        Returns:
            Analysis including trends, correlations, insights
        """
        if not self.iterations:
            return {"error": "No iterations to analyze"}

        analysis = {
            "total_iterations": len(self.iterations),
            "rated_iterations": len([it for it in self.iterations if it.rating]),
            "average_rating": self._calculate_average_rating(),
            "rating_trend": self._calculate_rating_trend(),
            "parameter_evolution": self._analyze_parameter_evolution(),
            "best_iteration": self._find_best_iteration(),
        }

        return analysis

    def _calculate_average_rating(self) -> Optional[float]:
        """Calculate average rating across all rated iterations."""
        rated = [it.rating for it in self.iterations if it.rating is not None]
        return sum(rated) / len(rated) if rated else None

    def _calculate_rating_trend(self) -> str:
        """Determine if ratings are improving, declining, or stable."""
        rated = [it for it in self.iterations if it.rating is not None]

        if len(rated) < 2:
            return "insufficient_data"

        # Simple trend: compare first half vs second half
        midpoint = len(rated) // 2
        first_half_avg = sum(it.rating for it in rated[:midpoint]) / midpoint
        second_half_avg = sum(it.rating for it in rated[midpoint:]) / (len(rated) - midpoint)

        if second_half_avg > first_half_avg + 1:
            return "improving"
        elif second_half_avg < first_half_avg - 1:
            return "declining"
        else:
            return "stable"

    def _analyze_parameter_evolution(self) -> Dict[str, Dict[str, float]]:
        """Analyze how parameters have changed over time."""
        if not self.iterations:
            return {}

        # Get all parameter names
        all_params = set()
        for it in self.iterations:
            all_params.update(it.parameters.keys())

        evolution = {}
        for param in all_params:
            values = [it.parameters.get(param) for it in self.iterations if param in it.parameters]
            if values:
                evolution[param] = {
                    "initial": values[0],
                    "final": values[-1],
                    "min": min(values),
                    "max": max(values),
                    "average": sum(values) / len(values),
                    "change": values[-1] - values[0]
                }

        return evolution

    def _find_best_iteration(self) -> Optional[Dict]:
        """Find the highest-rated iteration."""
        rated = [it for it in self.iterations if it.rating is not None]
        if not rated:
            return None

        best = max(rated, key=lambda it: it.rating)
        return best.to_dict()

    def export_evolution(self, filepath: str):
        """Export all iterations to JSON file."""
        data = {
            "project_name": self.project_name,
            "total_iterations": len(self.iterations),
            "iterations": [it.to_dict() for it in self.iterations],
            "analysis": self.analyze_evolution()
        }

        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2, default=str)

        print(f"Evolution exported to {filepath}")

    def explain_evolution(self) -> str:
        """
        Generate a human-readable explanation of the evolution.
        In a real implementation, this would use the Letta agent's LLM.
        """
        if not self.iterations:
            return "No iterations to explain."

        analysis = self.analyze_evolution()

        explanation = f"""Sound Design Evolution for '{self.project_name}'

Total Iterations: {analysis['total_iterations']}
Rating Trend: {analysis['rating_trend']}
"""

        if analysis.get('best_iteration'):
            best = analysis['best_iteration']
            explanation += f"\nBest Iteration: #{best['iteration_number']} (Rating: {best['rating']})"
            explanation += f"\nFeedback: {best['user_feedback']}"
            explanation += f"\nParameters: {json.dumps(best['parameters'], indent=2)}"

        return explanation


# Example usage
if __name__ == "__main__":
    print("Stateful Sound Evolution Tracker Example")
    print("=" * 60)

    # Create tracker
    tracker = SoundEvolutionTracker(
        project_name="Dark Ambient Pad"
    )

    # Iteration 1: Initial attempt
    print("\n--- Iteration 1 ---")
    params1 = {"cutoff": 800, "resonance": 0.3, "attack": 0.5}
    tracker.try_parameters(
        params1,
        feedback="Too muddy and dark",
        rating=3
    )

    # Iteration 2: Brighten it up
    print("\n--- Iteration 2 ---")
    params2 = {"cutoff": 1200, "resonance": 0.3, "attack": 0.5}
    tracker.try_parameters(
        params2,
        feedback="Better, but still not bright enough",
        rating=6
    )

    # Iteration 3: More brightness
    print("\n--- Iteration 3 ---")
    params3 = {"cutoff": 2000, "resonance": 0.5, "attack": 0.5}
    tracker.try_parameters(
        params3,
        feedback="Perfect! This is exactly what I wanted",
        rating=9
    )

    # Analyze evolution
    print("\n--- Evolution Analysis ---")
    print(tracker.explain_evolution())

    # Suggest next parameters for similar goal
    print("\n--- Suggestion for New Sound ---")
    suggestion = tracker.suggest_next(goal="create a bright lead sound")
    print(f"Suggested parameters: {suggestion}")

    # Export
    tracker.export_evolution("/tmp/evolution_example.json")
