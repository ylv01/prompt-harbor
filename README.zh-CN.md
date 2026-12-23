<p align="center"><img src="assets/brand/logo.svg" width="88" alt=""></p>
<h1 align="center">PromptHarbor</h1>
<p align="center"><b>把问题发来，看看手里的模型谁更适合接这项任务。</b></p>
<p align="center">
  <a href="LICENSE"><img src="assets/badges/license.svg" alt="Apache 2.0 许可证"></a>
  <a href="CHANGELOG.md"><img src="assets/badges/version.svg" alt="版本 0.5.2"></a>
  <a href="skills/promptharbor/SKILL.md"><img src="assets/badges/skill.svg" alt="Agent Skill"></a>
  <a href="docs/COVERAGE.md"><img src="assets/badges/data.svg" alt="模型数据 2026-12-23"></a>
</p>
<p align="center"><a href="README.md">English</a> · 简体中文</p>

PromptHarbor 是一个 Agent Skill。你照常提问，它会识别领域和具体任务，推荐最多三个模型，列出依据和价格，再告诉你**现在值不值得换模型**。如果项目适合拆开做，它会在当前对话里写好各部分的提示词，等你带回成果再一起集成。

## 只做一个页面，需要换模型吗？

> 我在用 Gemini 4 Neon，也能用 GPT-6.3 Astra 和 Claude Opus 5.5。想用 React 做一个图书详情页，手机上能打星、写书评，提交后立刻更新平均分。该用哪个？

**软件开发 → 界面实现 → 前端实现** · React 交互页面

**先用 Neon 试做评分表单。** 如果已有页面在手机上排版正常、评分提交后状态正确，就继续用。要是小屏布局或交互反复出错，再把同一份需求和失败截图交给 Astra 对照。

| 推荐顺序 | 与这个页面有关的证据 | API 输入 / 输出 |
|---|---|---:|
| 1 · GPT-6.3 Astra | 在三款候选中，前端偏好得分最高。另一次实测的 6 个网页应用均通过了评测者的浏览器检查。[实测](https://kingy.ai/blog/gpt-6-3-astra-30-job-completion-test/) | [$8 / $40](https://developers.openai.com/api/docs/models/gpt-6.3-astra) |
| 2 · Claude Opus 5.5 | 同期前端偏好得分 1,863，介于 Astra 的 1,993 和 Neon 的 1,786 之间。适合拿同一份需求做另一版交互对照。[评测](https://arena.ai/leaderboard/code/webdev/frontend) | [$4 / $20](https://platform.claude.com/docs/en/about-claude/pricing) |
| 3 · Gemini 4 Neon | 一项交互网页实测中，三次都交付了可以运行的棋盘。它也是你当前使用、单价最低的候选。[实测](https://www.datacamp.com/blog/gemini-4-neon) | [$3 / $15](https://aistudio.google.com/docs/pricing#gemini-4-neon) |

价格单位为美元 / 百万标准文本 token，按 3 万输入 token 所在档位列出。

**怎么验收？** 给一本还没有评论的书先打 5 分，再打 3 分。刷新后应有两条书评，平均分为 4。

<details>
<summary>查看这次推荐的条件与复现命令</summary>

使用 2026 年 12 月 15 日的目录快照，仅比较用户列出的三款模型。前端偏好来自 12 月 13 日的 WebDev Arena 前端分项。Astra 和 Opus 使用 Max，Neon 使用 xHigh。表中按未缓存文本计价，订阅额度、工具和多模态费用另计。[价格口径](skills/promptharbor/references/prices.md)

```sh
python skills/promptharbor/scripts/harbor.py recommend --job examples/book-page.json --language zh-CN --as-of 2026-12-15
```

本地命令输出候选、原始证据、价格和切换建议。上面的短答结合了具体页面的验收步骤。[输入文件](examples/book-page.json)

</details>

## 安装与使用

安装脚本需要 Python 3.10 以上版本。在 Codex 中使用以下命令。

```sh
git clone https://github.com/ylv01/prompt-harbor.git
cd prompt-harbor
python scripts/install.py --host codex
```

Claude Code 用户把最后一行的 `codex` 换成 `claude`。其他兼容宿主可直接复制 [`skills/promptharbor`](skills/promptharbor) 目录。安装器会保留已有的同名目录，更新时请先备份旧版本。

重新加载技能或新开对话。单次使用可以直接输入下面这句话。

```text
$promptharbor 帮我选模型。我要核对两份年报里同一项收入为什么对不上，最好能逐条标出处。
```

如果想接下来直接发普通问题，先在当前对话说一次。

```text
这次对话使用 $promptharbor。每次先判断任务，给我 Top 3 和切换建议。
遇到工程项目，按模块写出可复制的提示词，等我带回成果后由这个窗口集成。
```

可以随时补充“我只有这两个模型”“录音必须直接输入”或“只能用开放权重”。候选不足三个时会说明原因。中文提问会得到中文计划、提示词和交付说明。

## 如果要做完整的图书管理系统

> 再加上新增图书、持久化书评和端到端测试。前后端分开做，最后在这里组装。

先约定一条容易出错的规则。**没有书评时，接口返回 `average_rating: null`，页面显示“暂无评分”。** 每份交接提示词都包含这条约定，后端负责计算，前端负责展示。

| 可以何时开始 | 交给模型的工作 | 带回主窗口的成果 |
|---|---|---|
| 立即 | 前端 | React 页面、API 客户端、加载和出错状态 |
| 同时 | 数据库 | PostgreSQL 表结构、种子数据、约束检查 |
| 数据库就绪后 | 后端 | FastAPI 接口、事务处理、错误响应和测试 |
| 三部分就绪后 | 集成测试 | 真实浏览器里的评分流程、执行命令和结果 |

后端有三款候选同时具备仓库开发和 SQL 相关证据。数据库设计缺少直接对照评测，示例沿用用户的当前模型，并列出要跑的 SQL 检查。

你可以换掉计划里的建议型号，也可以让同一个模型做几部分。把提示词发给选中的模型，再把文件和交付回执带回来。主窗口检查接口、组装代码并运行验收。

[查看项目计划](examples/library-system/handoffs/PLAN.md) · [复制前端提示词](examples/library-system/handoffs/prompts/frontend.md) · [查看接口契约](examples/library-system/contracts/interfaces.md)

## 推荐依据

- **先看具体任务。** 从零设计网页、按截图还原页面和调试提交失败，分别匹配不同的证据。年报检索成绩只支持财报研究，股票回测还要检查时间切分和未来信息泄漏。
- **社区反馈按任务计分。** 有可检查作品的报告权重更高，同源转载只算一次，失败记录也计入。社区权重默认 15%，前端实现和原创设计为 30%，设计还原为 20%，常见写作任务为 25%，金融、法律和医疗为 5%。[评分方法](skills/promptharbor/references/community.md)
- **先筛可用资源，再比较证据。** API 单价只作参考。明确指定预算时才按价格上限筛选。使用订阅时还会提示套餐差异，例如符合条件的 Work 和 Codex 席位上，Standard 速度的 GPT-6.3 Astra 套餐内用量约为 GPT-6.2 Astra 的 3 倍。[官方说明](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex)
- **每条证据都有日期。** 宿主可以联网补查最新结果。本地脚本按快照筛选，过期材料留作历史记录。`--as-of` 用于复现指定日期的结果。

### 模型目录

截至 **2026-12-23**，可供筛选的型号有 **30 款**，共识别 **49 种任务**。每种任务的实测覆盖不同。[任务覆盖表](docs/COVERAGE.md) · [社区评分与原始报告](docs/COMMUNITY.md)

| 提供方 | 型号 |
|---|---|
| OpenAI | GPT-6.3 Astra、GPT-6.2 Astra、GPT-6.2 Sol、GPT-6.1 Sol、GPT-6 Luna |
| Anthropic | Claude Fable 5.2、Opus 5.6、Sonnet 5.6、Opus 5.5、Sonnet 5.5、Haiku 5.5 |
| Google | Gemini Helium、Gemini 4 Neon、Carbon、Hydrogen、Gemini 3.8 Flash |
| Moonshot AI | Kimi K3.2 Flash、Kimi K3.1 Pro、Kimi K3 |
| Xiaomi | MiMo-V2.6-Pro、Flash、Pro-UltraSpeed |
| Z.ai | GLM-5.4、GLM-5.3、GLM-5.3-Flash |
| DeepSeek | DeepSeek-V4.1-Flash（1214） |
| Alibaba | Qwen4-Max、Qwen4-35B-A3B、Qwen3.8-27B |
| SpaceXSI | Grok 4.7 |

**在网页里用，还是接入自己的程序？** [Kimi K3.2 Flash](https://www.kimi.ai/blog/kimi-k3-2-flash) 已在网页、App、Kimi Work 和 Kimi Code 开放，[API 仍需联系销售](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart)。需要自助开通 API 或下载权重时，直接说出这个条件，PromptHarbor 就会过滤掉不符合的型号。[查看同一任务的推荐变化](examples/README.md#public-model-access)

**只在两款 Claude 5.6 之间选呢？** 还是上面的图书详情页，先试 Sonnet，它在[网页功能测试](https://www.vals.ai/benchmarks/vibe-code-v1-1-1)中得分更高。如果要跨文件改造现有代码库，Opus 在[仓库变更评测](https://cognition.com/frontiercode)中更占优。[复现这次推荐](examples/README.md#claude-56)

从 12 月 15 日起，Google 将 Argon 的 API 请求转到 Carbon。旧版 Argon 的评测保留在历史记录中。[Google 变更说明](https://aistudio.google.com/docs/models/gemini-4-argon)

## 本地运行与维护

宿主负责理解普通问题和拆分项目。Python 脚本用标准库读取本地数据，接受结构化任务，也提供中英文关键词匹配。以下命令可在仓库根目录运行。

```sh
python skills/promptharbor/scripts/harbor.py recommend --job examples/book-page.json --language zh-CN
python skills/promptharbor/scripts/project.py compile --project examples/library-system/project.json --out out/handoffs --language zh-CN
python scripts/freshness.py --output freshness.json
python -m unittest discover -s tests
```

每周的 GitHub Actions 会汇总待复核项目并发出警告。严格检查可运行 `python scripts/freshness.py --fail-due`。独立安装包由 `python scripts/package_skill.py` 生成。

[更多示例](examples/README.md) · [输入格式](skills/promptharbor/references/job-format.md) · [交接与验收](skills/promptharbor/references/integration.md) · [贡献指南](CONTRIBUTING.md) · [更新记录](CHANGELOG.md)

项目采用 [Apache 2.0 许可证](LICENSE)。第三方资料及权重的授权见[来源声明](THIRD_PARTY.md)。
