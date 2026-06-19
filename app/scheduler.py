import logging
from app.config import Config
from mcp_server.tools.log_monitor import monitor_logs
from mcp_server.tools.root_cause import analyze_root_cause
from mcp_server.tools.ai_fixer import generate_ai_fix
from mcp_server.tools.validator import validate_code
from mcp_server.tools.git_manager import manage_git
from mcp_server.tools.pull_request import create_pull_request

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger("AgentOrchestrator")

def agent_workflow():
    """Main autonomous loop executing the MCP toolchain."""
    logger.info("Starting log monitoring cycle...")
    
    # 1. Monitor Logs
    log_status = monitor_logs(Config.LOG_FILE_PATH)
    if not log_status.get("error_found"):
        return

    error_message = log_status["error_message"]
    logger.info(f"Detected new error: {error_message[:100]}...")

    # 2. Root Cause Analysis
    rca_result = analyze_root_cause(error_message)
    target_file = rca_result.get("file")
    cause = rca_result.get("cause")
    
    if not target_file or target_file == "unknown":
        logger.error("Could not determine source file. Aborting fix.")
        return

    logger.info(f"Root cause identified in {target_file}: {cause}")

    # Retry Mechanism: Up to 3 attempts
    max_retries = 3
    fix_successful = False
    ai_explanation = ""

    for attempt in range(1, max_retries + 1):
        logger.info(f"Attempting AI Fix (Attempt {attempt}/{max_retries})...")
        
        # 3. AI Fix Generation
        fix_result = generate_ai_fix(target_file, cause, error_message)
        if "error" in fix_result:
            logger.error(f"Fix generation failed: {fix_result['error']}")
            continue
            
        ai_explanation = fix_result.get("explanation", "Resolved via AI rewriting.")

        # 4. Validation
        validation_result = validate_code()
        if validation_result.get("success"):
            logger.info("Validation successful. No syntax or test failures.")
            fix_successful = True
            break
        else:
            logger.warning(f"Validation failed on attempt {attempt}.")
            # Append failure back into the context for the next retry (simplified here)
            error_message = validation_result.get("test_output", "Validation tests failed.")

    if not fix_successful:
        logger.error("All AI fix attempts failed. Escalating to human operator.")
        return

    # 5. Git Manager
    logger.info("Committing changes to a new branch...")
    git_result = manage_git(cause)
    if "error" in git_result:
        logger.error(f"Git operations failed: {git_result['error']}")
        return
        
    branch_name = git_result["branch_name"]

    # 6. Pull Request
    logger.info("Creating Pull Request...")
    pr_result = create_pull_request(
        branch_name=branch_name,
        error_message=error_message,
        error_cause=cause,
        files_modified=target_file,
        ai_explanation=ai_explanation,
        validation_results="All Pytest and Flake8 checks passed automatically."
    )
    
    if "error" in pr_result:
        logger.error(f"PR creation failed: {pr_result['error']}")
    else:
        logger.info(f"Success! PR Created: {pr_result.get('pr_url')}")
        
    # Handle Auto-Approve constraint
    if not Config.AUTO_APPROVE:
        logger.info("AUTO_APPROVE is false. PR generated, waiting for human review.")