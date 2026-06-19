import subprocess

def validate_code() -> dict:
    """Runs linting and unit tests to ensure the AI fix didn't break the application."""
    try:
        # Run flake8 for syntax and style (ignoring strict style for autonomous fixes, focusing on syntax)
        flake8_result = subprocess.run(
            ["flake8", ".", "--select=E9,F63,F7,F82", "--show-source"], 
            capture_output=True, text=True
        )
        
        # Run pytest
        pytest_result = subprocess.run(["pytest"], capture_output=True, text=True)

        success = flake8_result.returncode == 0 and pytest_result.returncode == 0
        
        return {
            "success": success,
            "lint_output": flake8_result.stdout,
            "test_output": pytest_result.stdout
        }
    except Exception as e:
        return {"success": False, "error": str(e)}