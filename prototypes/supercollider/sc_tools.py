"""
Letta tools for SuperCollider integration.

These tools allow a Letta agent to interact with SuperCollider for sound design.
"""

from typing import Optional, Dict, List, Any
import json
import subprocess
import tempfile
from pathlib import Path
from datetime import datetime


class SuperColliderTools:
    """Collection of tools for Letta agents to interact with SuperCollider."""

    def __init__(self, sclang_path: str = "sclang", scsynth_path: str = "scsynth"):
        self.sclang_path = sclang_path
        self.scsynth_path = scsynth_path
        self.temp_dir = Path(tempfile.gettempdir()) / "letta-sc"
        self.temp_dir.mkdir(exist_ok=True)

    def generate_synthdef(
        self,
        description: str,
        context: Optional[Dict[str, Any]] = None,
        reference_code: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Generate a SuperCollider SynthDef from a natural language description.

        This function would typically use the Letta agent's LLM to translate
        the description into SuperCollider code, using context from memory.

        Args:
            description: Natural language description of desired sound
            context: Optional context (project info, previous sounds, etc.)
            reference_code: Optional existing code to build upon

        Returns:
            Dict containing:
                - code: Generated SuperCollider code
                - synthdef_name: Name of the SynthDef
                - parameters: Extracted parameters
                - analysis: Description of synthesis technique
        """
        # This is a simplified example. In practice, the Letta agent would
        # use its LLM to generate this code based on the description and
        # its archival memory of successful techniques.

        prompt = f"""Generate a SuperCollider SynthDef based on this description:

Description: {description}

Context: {json.dumps(context or {}, indent=2)}

Reference code: {reference_code or 'None'}

Generate complete SuperCollider code for a SynthDef. Include:
- Meaningful parameter names with defaults
- Appropriate synthesis technique for the description
- Envelope with gate for note control
- Stereo output
"""

        # In a real implementation, this would call the agent's LLM
        # For now, return a template that would be filled in
        return {
            "prompt": prompt,
            "description": description,
            "status": "ready_for_llm",
            "instructions": "Use Letta agent's LLM to generate SuperCollider code from this prompt"
        }

    def execute_sclang(self, code: str, timeout: int = 10) -> Dict[str, Any]:
        """
        Execute SuperCollider code via sclang.

        Args:
            code: SuperCollider code to execute
            timeout: Timeout in seconds

        Returns:
            Dict containing:
                - success: Whether execution succeeded
                - output: stdout from sclang
                - error: stderr from sclang (if any)
                - audio_file: Path to rendered audio (if applicable)
        """
        # Write code to temporary file
        code_file = self.temp_dir / f"exec_{datetime.now().timestamp()}.scd"
        code_file.write_text(code)

        try:
            # Execute sclang
            result = subprocess.run(
                [self.sclang_path, str(code_file)],
                capture_output=True,
                text=True,
                timeout=timeout
            )

            return {
                "success": result.returncode == 0,
                "output": result.stdout,
                "error": result.stderr if result.returncode != 0 else None,
                "code_file": str(code_file)
            }

        except subprocess.TimeoutExpired:
            return {
                "success": False,
                "error": f"Execution timed out after {timeout} seconds",
                "code_file": str(code_file)
            }
        except FileNotFoundError:
            return {
                "success": False,
                "error": f"sclang not found at {self.sclang_path}. Is SuperCollider installed?",
                "code_file": str(code_file)
            }

    def modify_parameters(
        self,
        synthdef_code: str,
        parameter_changes: Dict[str, float]
    ) -> Dict[str, Any]:
        """
        Modify parameters in an existing SynthDef.

        Args:
            synthdef_code: Original SuperCollider code
            parameter_changes: Dict of parameter name → new value

        Returns:
            Dict containing:
                - modified_code: Updated SuperCollider code
                - changes_applied: List of changes made
                - warnings: Any issues encountered
        """
        modified_code = synthdef_code
        changes_applied = []
        warnings = []

        # Simple regex-based parameter modification
        # In practice, might want a more robust parser
        import re

        for param_name, new_value in parameter_changes.items():
            # Try to find parameter in arg list
            pattern = rf'(\|[^|]*\b{param_name}\s*=\s*)([0-9.]+)'
            match = re.search(pattern, modified_code)

            if match:
                old_value = match.group(2)
                modified_code = re.sub(pattern, f'\\g<1>{new_value}', modified_code)
                changes_applied.append({
                    "parameter": param_name,
                    "old_value": old_value,
                    "new_value": new_value
                })
            else:
                warnings.append(f"Parameter '{param_name}' not found in SynthDef args")

        return {
            "modified_code": modified_code,
            "changes_applied": changes_applied,
            "warnings": warnings
        }

    def analyze_synthdef(self, code: str) -> Dict[str, Any]:
        """
        Analyze a SynthDef to extract its structure and characteristics.

        Args:
            code: SuperCollider SynthDef code

        Returns:
            Dict containing:
                - synthdef_name: Name of the SynthDef
                - parameters: List of parameters with defaults
                - synthesis_technique: Detected technique (additive, subtractive, etc.)
                - components: List of UGens used
        """
        import re

        analysis = {
            "synthdef_name": None,
            "parameters": [],
            "synthesis_technique": "unknown",
            "components": []
        }

        # Extract SynthDef name
        name_match = re.search(r'SynthDef\s*\(\s*\\(\w+)', code)
        if name_match:
            analysis["synthdef_name"] = name_match.group(1)

        # Extract parameters
        params_match = re.search(r'\|([^|]+)\|', code)
        if params_match:
            params_str = params_match.group(1)
            param_pairs = re.findall(r'(\w+)\s*=\s*([0-9.]+)', params_str)
            analysis["parameters"] = [
                {"name": name, "default": float(value)}
                for name, value in param_pairs
            ]

        # Detect UGens (simplified)
        ugen_patterns = [
            "Saw", "Pulse", "SinOsc", "LFNoise", "LFSaw",
            "MoogFF", "RLPF", "RHPF", "BPF",
            "CombC", "FreeVerb", "GVerb",
            "EnvGen", "Env",
        ]

        for ugen in ugen_patterns:
            if ugen in code:
                analysis["components"].append(ugen)

        # Guess synthesis technique
        if any(osc in code for osc in ["Saw", "Pulse", "SinOsc"]):
            if any(filt in code for filt in ["MoogFF", "RLPF", "LPF"]):
                analysis["synthesis_technique"] = "subtractive"
            else:
                analysis["synthesis_technique"] = "additive"
        elif "GrainBuf" in code or "GrainSin" in code:
            analysis["synthesis_technique"] = "granular"
        elif "Pluck" in code or "Klank" in code:
            analysis["synthesis_technique"] = "physical_modeling"

        return analysis

    def store_synthdef(
        self,
        name: str,
        code: str,
        tags: List[str],
        context: Optional[Dict[str, Any]] = None,
        user_feedback: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Store a SynthDef in agent's archival memory.

        This would typically be called by the Letta agent to save a successful sound.

        Args:
            name: SynthDef name
            code: SuperCollider code
            tags: Semantic tags (e.g., ["warm", "pad", "analog"])
            context: Project context, parameters, etc.
            user_feedback: User's feedback on this sound

        Returns:
            Dict with storage confirmation and metadata
        """
        # Analyze the code
        analysis = self.analyze_synthdef(code)

        # Prepare memory entry
        memory_entry = {
            "type": "synthdef",
            "name": name,
            "code": code,
            "tags": tags,
            "analysis": analysis,
            "context": context or {},
            "user_feedback": user_feedback,
            "created_at": datetime.now().isoformat()
        }

        # In practice, this would be stored in Letta's archival memory
        # For now, also save to local file as backup
        storage_path = self.temp_dir / f"synthdef_{name}_{datetime.now().timestamp()}.json"
        storage_path.write_text(json.dumps(memory_entry, indent=2))

        return {
            "success": True,
            "name": name,
            "storage_path": str(storage_path),
            "memory_entry": memory_entry,
            "instructions": "Store this memory_entry in Letta archival memory"
        }

    def search_synthdefs(
        self,
        query: str,
        tags: Optional[List[str]] = None,
        limit: int = 5
    ) -> Dict[str, Any]:
        """
        Search for SynthDefs in archival memory.

        Args:
            query: Semantic search query
            tags: Optional tag filters
            limit: Maximum results to return

        Returns:
            Dict containing search results
        """
        return {
            "query": query,
            "tags": tags,
            "limit": limit,
            "instructions": "Use Letta's archival memory search with this query",
            "search_string": f"type:synthdef {query} {' '.join(f'tag:{t}' for t in tags or [])}"
        }


# Tool functions for Letta agent registration
# These would be registered with @tool decorator in actual Letta implementation

def tool_generate_synthdef(description: str, context: str = "") -> str:
    """
    Generate a SuperCollider SynthDef from natural language description.

    Args:
        description: Natural language description of the desired sound
        context: Optional JSON string with additional context

    Returns:
        JSON string with generation result
    """
    tools = SuperColliderTools()
    context_dict = json.loads(context) if context else None
    result = tools.generate_synthdef(description, context_dict)
    return json.dumps(result, indent=2)


def tool_execute_sclang(code: str) -> str:
    """
    Execute SuperCollider code.

    Args:
        code: SuperCollider code to execute

    Returns:
        JSON string with execution result
    """
    tools = SuperColliderTools()
    result = tools.execute_sclang(code)
    return json.dumps(result, indent=2)


def tool_modify_synthdef_parameters(synthdef_code: str, changes: str) -> str:
    """
    Modify parameters in a SynthDef.

    Args:
        synthdef_code: Original SuperCollider code
        changes: JSON string of parameter changes {"param_name": new_value}

    Returns:
        JSON string with modified code
    """
    tools = SuperColliderTools()
    changes_dict = json.loads(changes)
    result = tools.modify_parameters(synthdef_code, changes_dict)
    return json.dumps(result, indent=2)


def tool_analyze_synthdef(code: str) -> str:
    """
    Analyze a SynthDef's structure and characteristics.

    Args:
        code: SuperCollider SynthDef code

    Returns:
        JSON string with analysis
    """
    tools = SuperColliderTools()
    result = tools.analyze_synthdef(code)
    return json.dumps(result, indent=2)


def tool_store_synthdef(name: str, code: str, tags: str, context: str = "", feedback: str = "") -> str:
    """
    Store a SynthDef in archival memory.

    Args:
        name: SynthDef name
        code: SuperCollider code
        tags: Comma-separated tags
        context: Optional JSON context
        feedback: Optional user feedback

    Returns:
        JSON string with storage confirmation
    """
    tools = SuperColliderTools()
    tags_list = [t.strip() for t in tags.split(",")]
    context_dict = json.loads(context) if context else None
    result = tools.store_synthdef(name, code, tags_list, context_dict, feedback or None)
    return json.dumps(result, indent=2)
