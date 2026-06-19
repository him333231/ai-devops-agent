import git
from datetime import datetime

def manage_git(error_cause: str) -> dict:
    """Creates a branch, commits the fix, and pushes to GitHub."""
    try:
        repo = git.Repo('.')
        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        branch_name = f"ai-fix/{timestamp}"

        # Create and checkout new branch
        new_branch = repo.create_head(branch_name)
        new_branch.checkout()

        # Add all modified tracked files
        repo.git.add(update=True)
        
        # Determine error name for commit
        error_name = error_cause[:30].replace(" ", "-").lower() if error_cause else "unknown-error"
        commit_message = f"fix(ai): automatically resolve {error_name}"
        
        repo.git.commit('-m', commit_message)
        
        # Push to origin
        origin = repo.remote(name='origin')
        origin.push(branch_name)

        # Revert back to main/master so the agent environment is stable
        repo.git.checkout('main')

        return {"branch_name": branch_name, "commit_message": commit_message}
    except Exception as e:
        return {"error": str(e)}