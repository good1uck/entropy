import asyncio
import json
import os
from dataclasses import dataclass
from typing import List, Dict, Any

from playwright.async_api import async_playwright
# Using a mock for now, but this would be litellm.completion in production
# from litellm import completion 

from packages.engine.prompts import get_agent_prompt
from packages.engine.browser import get_interactive_elements

@dataclass
class AgentPersona:
    id: str
    model: str
    personality: str
    goals: List[str]

class EntropyRunner:
    def __init__(self, headless: bool = True):
        self.headless = headless
        self.browser = None
        self.context = None

    async def _mock_llm_call(self, prompt: str, context: str) -> Dict[str, Any]:
        """
        Mock LLM response for the MVP scaffolding.
        In production, this calls OpenAI/Anthropic.
        """
        print(f"\n--- [LLM Input] ---\n{prompt[:100]}...\n[Context size: {len(context)} chars]\n")
        
        # Simple heuristic simulation for testing flow
        if "input" in context.lower():
            return {
                "thought": "I see an input field. I should type an email.",
                "action": "type",
                "selector": "input",
                "value": "test@example.com",
                "status": "in_progress",
                "observation": "None"
            }
        elif "submit" in context.lower() or "button" in context.lower():
             return {
                "thought": "I see a submit button. I'll click it.",
                "action": "click",
                "selector": "button",
                "status": "success", # Pretend we finished after clicking
                "observation": "Clicked submit"
            }
        else:
            return {
                "thought": "I don't see anything interactive. Wait.",
                "action": "wait",
                "selector": "",
                "status": "failed",
                "observation": "Page seems empty"
            }

    async def start_session(self, url: str):
        print(f"Starting browser session at {url}...")
        async with async_playwright() as p:
            self.browser = await p.chromium.launch(headless=self.headless)
            self.context = await self.browser.new_context()
            page = await self.context.new_page()
            
            try:
                await page.goto(url)
                # await page.wait_for_load_state("networkidle")
            except Exception as e:
                print(f"Error loading page: {e}")
                return

            # Example: Run through the first goal of a persona
            persona = AgentPersona(
                id="test_user", 
                model="gpt-4o", 
                personality="impatient", 
                goals=["Sign up for newsletter"]
            )
            
            await self.execute_goal(page, persona.goals[0], persona)
            
            await self.browser.close()

    async def execute_goal(self, page, goal: str, persona: AgentPersona):
        max_steps = 5
        history = []
        
        print(f"[{persona.id}] EXECUTING GOAL: {goal}")
        
        for step in range(max_steps):
            print(f"\n--- Step {step + 1} ---")
            
            # 1. Perception
            dom_snapshot = await get_interactive_elements(page)
            
            # 2. Reasoning
            system_prompt = get_agent_prompt(
                role=persona.id, 
                personality=persona.personality, 
                description="Testing the app", 
                goal=goal
            )
            
            # In real implementation: response = await litellm.acompletion(...)
            response = await self._mock_llm_call(system_prompt, dom_snapshot)
            
            print(f"Agent Thought: {response.get('thought')}")
            print(f"Agent Action: {response.get('action')} -> {response.get('selector')}")
            
            # 3. Action Execution
            action = response.get("action")
            selector = response.get("selector")
            
            try:
                if action == "click":
                    # Naive selector usage for MVP - Real version needs robust locator logic
                    if selector:
                        await page.click(selector)
                elif action == "type":
                    await page.fill(selector, response.get("value", ""))
                elif action == "wait":
                    await page.wait_for_timeout(1000)
                elif action == "finish" or response.get("status") == "success":
                    print("Goal Accomplished!")
                    break
                    
                history.append(response)
                
                # Check status
                if response.get("status") == "success":
                    print("Mission Complete.")
                    break
                if response.get("status") == "failed":
                    print("Mission Failed.")
                    break
                    
            except Exception as e:
                print(f"Action failed: {e}")
                # Provide feedback to agent in next loop (not implemented in this mock)

        return history

if __name__ == "__main__":
    # Point to the local mock app for testing
    import os
    file_path = os.path.abspath("tests/mock_app.html")
    url = f"file://{file_path}"
    
    print(f"Running Entropy against local target: {url}")
    
    runner = EntropyRunner(headless=True)
    asyncio.run(runner.start_session(url))