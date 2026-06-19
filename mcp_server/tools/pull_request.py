from github import Github
from app.config import Config

def create_pull_request(branch_name: str, error_message: str, error_cause: str, files_modified: str, ai_explanation: str, validation_results: str) -> dict:
    """Creates a Pull Request on GitHub with detailed AI annotations."""
    try:
        g = Github(Config.GITHUB_TOKEN)
        repo = g.get_repo(Config.GITHUB_REPO)

        error_summary = error_message[:50] + "..." if len(error_message) > 50 else error_message
        title = f"AI Fix: Resolve {error_cause[:40]}"
        
        body = f"""## Autonomous AI Fix Deployment

### Error Summary
```text
{error_summary}
```

### Cause
{error_cause}

### Files Modified
{files_modified}

### AI Explanation
{ai_explanation}

### Validation Results
{validation_results}

> This pull request was generated automatically by the AI DevOps Agent.
"""

        pr = repo.create_pull(
            title=title,
            body=body,
            head=branch_name,
            base=repo.default_branch
        )

        return {
            "pr_url": pr.html_url,
            "pr_number": pr.number,
            "title": title,
        }
    except Exception as e:
        return {"error": str(e)}
