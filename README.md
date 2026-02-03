# Entropy 🌀

**Chaos Engineering for the UI Layer.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Status: Beta](https://img.shields.io/badge/Status-Beta-orange.svg)]()

> ⚠️ **Beta Notice**: This project is currently in **Public Beta** and under active development. We welcome early adopters to try it out, but please expect breaking changes. Feedback and Pull Requests are highly appreciated!

> "The Junior Dev is dead; Long live the Agent Supervisor."

Entropy is a **Shadow QA Platform** designed for the age of AI-generated software. It replaces brittle, deterministic integration tests with **Goal-Driven User Swarms**. 

Instead of writing scripts like `click('#btn')`, you define personas and goals. Entropy spins up autonomous LLM agents (powered by Playwright + GPT-4o/Claude) that navigate your app, find edge cases, and report back with video replays of their sessions.

## 🚀 Features

- **Synthetic User Swarms:** Spin up 50+ concurrent agents with distinct personalities (e.g., "The Impatient Clicker", "The Meticulous Auditor").
- **Intent-Based Testing:** Define goals in English ("Sign up and try to break the password field"), not code.
- **Chaos Runtime:** Agents automatically adapt to UI changes. If a button moves, the agent finds it.
- **Visual Replay:** Watch exactly what the agent saw and "thought" before it crashed your app.

## 🏗 Architecture

Entropy is built as a modern monorepo:

- **`apps/api`**: FastAPI + Temporal.io orchestrator for managing long-running agent workflows.
- **`apps/web`**: Next.js 14 Dashboard for configuring runs and viewing logs.
- **`packages/engine`**: The core Python logic that bridges LLMs with Playwright.

## 🛠 Quick Start

### Prerequisites
- Docker & Docker Compose
- Python 3.11+
- Node.js 20+

### Installation

1. **Clone the repo**
   ```bash
   git clone https://github.com/your-username/entropy.git
   cd entropy
   ```

2. **Start Infrastructure (Postgres, Temporal, Redis)**
   ```bash
   docker-compose up -d
   ```

3. **Install Dependencies**
   ```bash
   # Backend & Engine
   pip install -r apps/api/requirements.txt
   pip install -r packages/engine/requirements.txt
   playwright install chromium

   # Frontend
   cd apps/web && npm install
   ```

4. **Run It**
   ```bash
   # Terminal 1: API & Worker
   uvicorn apps.api.main:app --reload
   python apps/api/worker.py

   # Terminal 2: Frontend
   cd apps/web && npm run dev
   ```

5. **Trigger a Swarm**
   Edit `entropy.yaml` and POST to `http://localhost:8000/runs`.

## 📜 Configuration (`entropy.yaml`)

```yaml
project: "fintech-dashboard"
agents:
  - id: "chaos-user"
    personality: "impatient"
    goals: ["click randomly", "submit empty forms"]
```

## 📄 License

MIT © 2026 VentureArchitect