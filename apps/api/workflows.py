from datetime import timedelta
from temporalio import workflow

# Import activity definition (only interface needed here)
with workflow.unsafe.imports_passed_through():
    from apps.api.activities import run_entropy_agent_activity

@workflow.defn
class EntropyRunWorkflow:
    @workflow.run
    async def run(self, config: dict) -> dict:
        """
        The Orchestrator Workflow.
        It receives the full project config and schedules parallel agent activities.
        """
        workflow.logger.info(f"Starting workflow for project: {config.get('project')}")
        
        results = []
        futures = []
        
        # 1. Parse Config to find Scenarios
        scenarios = config.get("scenarios", [])
        targets = config.get("targets", {})
        # Default to first target for MVP
        target_env = next(iter(targets.values()))
        base_url = target_env["base_url"]
        
        # 2. Fan-out: Schedule an activity for each scenario
        for scenario in scenarios:
            scenario_id = scenario["id"]
            path = scenario["path"]
            full_url = f"{base_url}{path}"
            
            # Find the agent persona definition
            agent_ids = scenario.get("agents", [])
            
            for agent_id in agent_ids:
                # Find the agent definition in the config list
                agent_def = next((a for a in config["agents"] if a["id"] == agent_id), None)
                
                if agent_def:
                    # In a real app, 'steps' might be the goal, or we use the persona's inherent goals
                    # For this MVP, we use the first step of the scenario as the immediate goal
                    goal = scenario["steps"][0] if scenario["steps"] else "Explore page"
                    
                    workflow.logger.info(f"Scheduling agent {agent_id} for {scenario_id}")
                    
                    # Schedule Activity
                    future = workflow.execute_activity(
                        run_entropy_agent_activity,
                        args=[full_url, agent_def, goal],
                        start_to_close_timeout=timedelta(minutes=5)
                    )
                    futures.append(future)
        
        # 3. Fan-in: Wait for all agents to finish
        # wait_all allows them to run in parallel
        activity_results = await asyncio.gather(*futures, return_exceptions=True)
        
        for res in activity_results:
            if isinstance(res, Exception):
                results.append({"status": "error", "error": str(res)})
            else:
                results.append(res)

        # 4. Aggregate
        success_count = sum(1 for r in results if r.get("status") == "success")
        
        return {
            "run_status": "completed",
            "total_scenarios": len(futures),
            "success_count": success_count,
            "results": results
        }