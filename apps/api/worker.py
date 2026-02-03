import asyncio
from temporalio.client import Client
from temporalio.worker import Worker

from apps.api.activities import run_entropy_agent_activity
from apps.api.workflows import EntropyRunWorkflow

async def main():
    # Connect to the Temporal server (defined in docker-compose)
    # In docker-compose, the host is 'temporal', locally it's 'localhost'
    client = await Client.connect("localhost:7233", namespace="default")

    # Create a worker that listens on the 'entropy-task-queue'
    worker = Worker(
        client,
        task_queue="entropy-task-queue",
        workflows=[EntropyRunWorkflow],
        activities=[run_entropy_agent_activity],
    )

    print("Entropy Worker started. Listening for chaos...")
    await worker.run()

if __name__ == "__main__":
    asyncio.run(main())