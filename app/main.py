import logging
from fastapi import FastAPI
from apscheduler.schedulers.background import BackgroundScheduler
from contextlib import asynccontextmanager
from app.scheduler import agent_workflow

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("DevOpsAgentAPI")

# Setup APScheduler
scheduler = BackgroundScheduler()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Run the agent workflow every 60 seconds
    scheduler.add_job(agent_workflow, 'interval', seconds=60, id='agent_job', replace_existing=True)
    scheduler.start()
    logger.info("Autonomous AI DevOps Agent scheduler started.")
    yield
    scheduler.shutdown()
    logger.info("Scheduler shutdown.")

app = FastAPI(title="Autonomous AI DevOps Agent", lifespan=lifespan)

@app.get("/health")
def health_check():
    return {"status": "Agent is running locally and watching logs."}

@app.post("/trigger-manual")
def trigger_manual():
    """Allows manual trigger of the agent loop via API."""
    scheduler.get_job('agent_job').modify(next_run_time=None) # triggers immediately
    return {"status": "Manual agent loop triggered."}