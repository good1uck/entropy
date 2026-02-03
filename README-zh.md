# Entropy 🌀

**UI 层的混沌工程。**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Status: Beta](https://img.shields.io/badge/Status-Beta-orange.svg)]()

> ⚠️ **Beta 通知**: 该项目目前处于 **公开 Beta** 阶段，正处于积极开发中。我们欢迎早期采用者进行尝试，但请做好可能有重大变更的准备。欢迎提供反馈和提交 Pull Requests！



Entropy 是一个 **影子 QA 平台**，专为 AI 生成软件的时代而设计。它用 **目标驱动的用户群体** 替代了脆弱、确定性的集成测试。

与其编写像 `click('#btn')` 这样的脚本，不如定义角色和目标。Entropy 会启动自主的 LLM 代理（由 Playwright + GPT-4o/Claude 驱动），在你的应用中导航，发现边界情况，并通过视频回放报告其会话。

## 🚀 功能

- **合成用户群体:** 启动 50+ 并发代理，具有不同的个性（例如，“急躁点击者”、“细致审核员”）。
- **意图驱动测试:** 用英文定义目标（例如，“注册并尝试破坏密码字段”），而不是编写代码。
- **混沌运行时:** 代理会自动适应 UI 变化。如果按钮移动了，代理会找到它。
- **可视化回放:** 看到代理看到的内容以及它在崩溃你的应用前“思考”了什么。

## 🏗 架构

Entropy 作为一个现代的单体仓库构建：

- **`apps/api`**: FastAPI + Temporal.io 调度器，用于管理长时间运行的代理工作流。
- **`apps/web`**: Next.js 14 控制台，用于配置运行和查看日志。
- **`packages/engine`**: 核心 Python 逻辑，连接 LLM 与 Playwright。

## 🛠 快速入门

### 先决条件
- Docker & Docker Compose
- Python 3.11+
- Node.js 20+

### 安装

1. **克隆仓库**
   ```bash
   git clone https://github.com/your-username/entropy.git
   cd entropy
   ```

2. **启动基础设施（Postgres, Temporal, Redis）**
   ```bash
   docker-compose up -d
   ```

3. **安装依赖**
   ```bash
   # 后端 & 引擎
   pip install -r apps/api/requirements.txt
   pip install -r packages/engine/requirements.txt
   playwright install chromium

   # 前端
   cd apps/web && npm install
   ```

4. **运行它**
   ```bash
   # 终端 1: API & 工作者
   uvicorn apps.api.main:app --reload
   python apps/api/worker.py

   # 终端 2: 前端
   cd apps/web && npm run dev
   ```

5. **触发一个群体**
   编辑 `entropy.yaml` 并向 `http://localhost:8000/runs` 发送 POST 请求。

## 📜 配置 (`entropy.yaml`)

```yaml
project: "fintech-dashboard"
agents:
  - id: "chaos-user"
    personality: "impatient"
    goals: ["click randomly", "submit empty forms"]
```

## 📄 许可证

MIT © 2026 VentureArchitect