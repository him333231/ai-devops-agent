import os
import json
from services.ai_service import AIService
from app.config import Config

def generate_ai_fix(file_path: str, error_cause: str, error_message: str) -> dict:
    """Reads the source code, sends to AI for a fix, and applies the generated code."""
    # Safety Check: Prevent modifying protected files/directories
    if any(protected in file_path for protected in Config.PROTECTED_FILES):
        return {"error": f"Security violation: Attempted to modify protected file {file_path}"}

    if not os.path.exists(file_path):
        return {"error": f"File {file_path} does not exist in the repository."}

    with open(file_path, "r") as f:
        original_code = f.read()

    ai = AIService()
    system_prompt = (
        "You are an AI code healer. You will receive an error description and the original source code. "
        "Provide a fixed version of the code that resolves the error. "
        "Return ONLY a JSON object with two keys: 'fixed_code' (the complete rewritten code) "
        "and 'explanation' (why the fix works). No markdown blocks."
    )
    user_prompt = f"Error: {error_message}\nCause: {error_cause}\nCode:\n{original_code}"

    response = ai.generate_response(system_prompt, user_prompt)
    try:
        clean_response = response.replace("```json", "").replace("```", "").strip()
        result = json.loads(clean_response)
        
        # Apply the fix directly to the file system
        with open(file_path, "w") as f:
            f.write(result.get("fixed_code", original_code))
            
        return {
            "fixed_code": result.get("fixed_code"),
            "explanation": result.get("explanation")
        }
    except Exception as e:
        return {"error": f"Failed to generate or apply fix: {str(e)}"}