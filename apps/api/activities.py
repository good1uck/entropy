from temporalio import activity
from packages.engine.core import EntropyRunner, AgentPersona
import asyncio

@activity.defn
async def run_entropy_agent_activity(url: str, persona_data: dict, goal: str) -> dict:
    """
    Temporal Activity that wraps the Entropy Engine.
    This runs inside the Worker process.
    """
    activity.logger.info(f"Starting agent run for goal: {goal}")
    
    # Reconstruct the Persona object from the dict passed by the workflow
    persona = AgentPersona(**persona_data)
    
    # Initialize the runner
    # Note: In a real worker, we might want to reuse the browser instance or manage it more carefully
    runner = EntropyRunner(headless=True)
    
    try:
        # We need to adapt the runner to return data instead of just printing
        # For now, we will mock the return based on our core.py logic
        # In a real impl, runner.start_session would return the history
        
        # We'll spin up the browser and run the goal
        # Since start_session currently does everything, we'd refactor core.py slightly
        # For this MVP integration, we will instantiate the runner and call execute_goal directly
        # assuming the browser is managed here.
        
        from playwright.async_api import async_playwright
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context()
            page = await context.new_page()
            await page.goto(url)
            
            history = await runner.execute_goal(page, goal, persona)
            
            await browser.close()
            
        return {"status": "success", "history_count": len(history), "details": history}

    except Exception as e:
        activity.logger.error(f"Agent failed: {str(e)}")
        return {"status": "failed", "error": str(e)}