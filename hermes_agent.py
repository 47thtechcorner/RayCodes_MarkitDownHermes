import os
from run_agent import AIAgent as OriginalAIAgent

class AIAgent(OriginalAIAgent):
    def __init__(self, *args, **kwargs):
        # Resolve the chosen model if not explicitly specified
        model = kwargs.get("model", "")
        if not model or model == "<YOUR_CHOSEN_MODEL>":
            kwargs["model"] = "granite4.1:3b"

            
        # Ensure Ollama works out-of-the-box by providing default dummy key/url if missing
        if kwargs.get("provider") == "ollama":
            if not kwargs.get("api_key"):
                kwargs["api_key"] = "none"
            if not kwargs.get("base_url"):
                kwargs["base_url"] = "http://localhost:11434/v1"
                
        # Disable toolsets to optimize speed for text generation tasks
        if "enabled_toolsets" not in kwargs:
            kwargs["enabled_toolsets"] = []
            
        super().__init__(*args, **kwargs)
