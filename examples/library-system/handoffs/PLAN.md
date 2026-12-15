# 项目分工计划

制作一个本地图书管理系统：浏览和新增图书、查看详情、提交评分与书评。此示例不包含账号、借阅或公开部署。

集成负责人：**当前主窗口**。模型由用户选择和使用，本计划不会自动调用或切换模型。

| 项目部分 | Top 3 候选模型 | 价格参考 | 计划默认模型 | 依赖 | 提示词 |
|---|---|---|---|---|---|
| 前端：图书列表、详情与书评 (`frontend`) | 1. GPT-6.3 Astra<br>2. Claude Opus 5.5<br>3. Claude Fable 5.2 | 1. $8 / $40 (输入长度 ≤272,000 tokens); $16 / $60 (输入长度 >272,000–≤922,000 tokens) · 标准文本 Token 未缓存价。输入超过 27.2 万 Token 时，整次请求按长上下文费率计费。音频每分钟约计费 1,200 个输入 Token。视频处理、工具和服务档位会影响费用。<br>[价格来源](https://developers.openai.com/api/docs/pricing) · 2026-12-14<br>2. $4 / $20 (输入长度 ≤1,000,000 tokens)<br>[价格来源](https://platform.claude.com/docs/en/about-claude/pricing) · 2026-12-15<br>3. $8 / $40 (输入长度 ≤1,000,000 tokens) · 标准 API 单价；Fast 模式为 $16/$80，缓存、批处理、工具及区域计价另有规则。<br>[价格来源](https://platform.claude.com/docs/en/about-claude/pricing) · 2026-12-15 | gpt-6.1-sol | 无 | [复制提示词](prompts/frontend.md) |
| 数据库：结构、约束与样例数据 (`database`) | 证据不足，先保留当前模型 | 未知，请核实厂商价格 | gpt-6.1-sol | 无 | [复制提示词](prompts/database.md) |
| 后端：API 与事务 (`backend`) | 1. Gemini 4 Neon<br>2. Gemini 4 Hydrogen<br>3. GPT-6.2 Astra | 1. $3 / $15 (输入长度 ≤1,048,576 tokens) · 标准付费 API 参考价，各上下文长度同价。输出包含思考 token。缓存费用、工具费用和订阅额度另计。<br>[价格来源](https://aistudio.google.com/docs/pricing#gemini-4-neon) · 2026-12-15<br>2. $1.5 / $7.5 (输入长度 ≤1,048,576 tokens) · 标准付费 API 参考价，不按上下文长度加价；输出包含思考 token。免费层额度与工具费用需单独确认。<br>[价格来源](https://aistudio.google.com/docs/models/gemini-4-hydrogen#pricing) · 2026-12-15<br>3. $8 / $40 (输入长度 ≤272,000 tokens); $16 / $60 (输入长度 >272,000–≤922,000 tokens) · 标准 API 未缓存价。输入超过 27.2 万 Token 时，整次请求按长上下文价格计费。缓存、工具和处理档位另计。<br>[价格来源](https://developers.openai.com/api/docs/pricing) · 2026-12-15 | gpt-6.1-sol | database | [复制提示词](prompts/backend.md) |
| 集成测试：真实端到端流程 (`qa`) | 1. GLM-5.3 | 1. $1.4 / $4.4 (输入长度 ≤1,000,000 tokens)<br>[价格来源](https://docs.z.ai/guides/overview/pricing) · 2026-12-15 | glm-5.3 | frontend, database, backend | [复制提示词](prompts/qa.md) |

价格参考：标准文本 API 非缓存输入 / 输出单价，单位为美元 / 百万 tokens。仅供对比，不改变推荐权重；订阅、本地部署、音频、图像、工具及缓存费用需单独确认。

## 分工依据

- **前端：图书列表、详情与书评:** 继续以当前可用模型作为计划默认，Top 3 仍可自由选择。尚无针对同一任务的实测证明切换值得，建议先试做再决定。 [证据与缺口](prompts/frontend.evidence.json)
  来源: [WebDev Arena · Frontend, December 13](https://arena.ai/leaderboard/code/webdev/frontend)
- **数据库：结构、约束与样例数据:** 继续以当前可用模型作为默认，尚无证据证明其他模型在该任务上更合适。 [证据与缺口](prompts/database.evidence.json)
- **后端：API 与事务:** 继续以当前可用模型作为计划默认，Top 3 仍可自由选择。尚无针对同一任务的实测证明切换值得，建议先试做再决定。 [证据与缺口](prompts/backend.evidence.json)
  来源: [GPT-6.1 Sol model documentation](https://developers.openai.com/api/docs/models/gpt-6.1-sol), [FrontierCode 2.0 · repository changes by model and harness](https://cognition.com/frontiercode)
- **集成测试：真实端到端流程:** 有官方能力说明或相邻任务证据，对应任务：测试设计 [证据与缺口](prompts/qa.evidence.json)
  来源: [GLM-5.3 model documentation](https://docs.z.ai/guides/llm/glm-5.3)

## 执行顺序

1. frontend, database
2. backend
3. qa

## 主窗口集成步骤

1. 收集各模型返回的完整文件和回执，保留原始交付。
2. 运行 verify-deliveries 核对交付；回执通过仅表示交付结构完整。
3. 审查实现、修正接口不一致，在临时数据库中验证迁移，再组装项目。
4. 执行下方验收检查，修复集成问题；若契约有变更，将新版本发给受影响的任务负责人。
5. 汇报实际验证结果和剩余问题，模型自述不能代替验收。

- 主窗口对照接口约定审阅全部返回文件；把各目录拼接到新的本地演示工程。
- 在可丢弃的 PostgreSQL 16 库应用 schema、seed 与 checks.sql；复跑 seed 验证幂等。
- 安装后端依赖，执行 pytest backend/tests，再启动 API；检查 /health。
- 前端 npm install 与 npm run build；将 VITE_API_BASE_URL 指向真实服务。
- 按照 e2e/RUNBOOK.md 执行 Playwright 场景，保存真实结果；失败先修复再宣布完成。
