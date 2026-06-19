import json
from services.ai_service import AIService

def analyze_root_cause(error_message: str) -> dict:
    """Uses AI to parse the stack trace, identify the source file, and probable cause."""
    ai = AIService()
    system_prompt = (
        "You are an expert DevOps engineer. Analyze the following error log. "
        "Return ONLY a JSON object with 'file' (the suspected source code file path) "
        "and 'cause' (a brief explanation of the root cause). Do not wrap in markdown blocks."
    )
    
    response = ai.generate_response(system_prompt, error_message)
    try:
        # Clean response if AI adds markdown backticks
        clean_response = response.replace("```json", "").replace("```", "").strip()
        result = json.loads(clean_response)
        return result
    except json.JSONDecodeError:
        return {"file": "unknown", "cause": "Failed to parse AI root cause response."}