from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import subprocess
import logging
import os
from typing import Dict, Any

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.get("/task")
async def run_task(q: str = Query(..., description="Task description for the coding agent")):
    try:
        # Use Copilot CLI to execute the task
        # The task will be passed as a prompt to generate and run code
        prompt = f"Create and run a Python program that: {q}. Return only the final output."
        
        # Run Copilot CLI with the prompt
        result = subprocess.run([
            'npx', '-y', '@github/copilot', 
            '--allow-all-tools',
            '-p', prompt
        ], capture_output=True, text=True, timeout=120)
        
        output = result.stdout if result.stdout else result.stderr
        
        logger.info(f"Task: {q}, Output: {output}")
        
        return {
            "task": q,
            "agent": "copilot-cli", 
            "output": output,
            "email": "23f2001189@ds.study.iitm.ac.in"
        }
        
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        return {
            "task": q,
            "agent": "copilot-cli",
            "output": f"Error: {str(e)}",
            "email": "23f2001189@ds.study.iitm.ac.in"
        }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
