# 🚀 Miner-X: Cross-Border PM Engine

**Miner-X: Cross-Border PM Engine** 是一个专为跨境贸易量身定制的智能助手项目。它延续了 Miner-X 强大的 B2B 挖掘基因，并深度集成了精选的 **产品管理框架**，旨在帮助 PM 和贸易商完成从选品调研到客户开发的全链路工作。

## 🚀 核心组件

### 1. 📡 Miner-X (B2B 挖掘引擎)
位于 `/miner_x`，提供针对澳洲及全球市场的潜客发现与校验能力。
- **ABN 校验**：对接 ABR 官方数据，验证公司活跃状态。
- **决策者锁定**：利用 OSINT 技术寻找创始人、CEO 及关键决策人。
- **自动化开发**：生成个性化的 B2B 破冰邮件。
- **全模型适配**：本项目底层采用通用接口设计，支持通过修改 `.env` 中的 `MODEL_NAME` 和 `OPENAI_API_BASE` 接入任何兼容 OpenAI 格式的 LLM API（如 GPT-4o, Claude 3.5, DeepSeek, Llama 等）。

### 2. 🧠 PM Frameworks (产品管理框架)
位于 `/pm_frameworks`，精选自 Dean Peters 的 PM 技能库，专注于跨境贸易：
- **市场分析**：`pestel-analysis` (政策/法律调研), `tam-sam-som-calculator` (市场容量)。
- **用户洞察**：`jobs-to-be-done`, `proto-persona` (海外用户画像)。
- **策略制定**：`positioning-statement`, `roadmap-planning` (出海路线图)。

## 📂 目录结构
- `/miner_x`: 挖掘引擎核心代码。
- `/pm_frameworks`: 精选的产品管理框架。
- `/data`: 存放 Excel 潜客名单及分析结果。
- `/scripts`: 各类执行脚本及测试案例。
- `/logs`: 运行日志记录。
- `/docs`: 相关技术文档与说明。

## 🛠️ 如何开始
1. **潜客挖掘**：将名单放入 `/data`，运行 `miner_x/batch_enrich.py`。
2. **市场调研**：调用 `pm_frameworks/pestel-analysis` 进行目标国政策背调。
3. **选品分析**：结合 `tam-sam-som-calculator` 评估产品品类潜力。

---
*Created by PM Assistant - Empowering Cross-Border Success.*
