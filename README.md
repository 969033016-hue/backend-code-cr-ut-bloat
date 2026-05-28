# backend-code-cr-ut-bloat

![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Backend QA](https://img.shields.io/badge/Focus-Go%20%2F%20Python%20Backend-blue)
![Modes](https://img.shields.io/badge/Modes-fast%20%7C%20standard%20%7C%20deep-orange)
![Output](https://img.shields.io/badge/Output-CR%20%2B%20UT%20%2B%20Bloat%20%2B%20QA%20Risk-purple)

一个面向服务端 Go / Python 代码的 **三合一质量诊断 Skill**，专门解决这些真实痛点：

- **看代码费时**：代码审查看完逻辑还得自己脑补幂等、并发、配置、状态流转风险
- **单测难写**：知道要补测，但很难快速整理出有价值、可执行的 case
- **CR 容易走形式**：只写“有风险 / 建议补测”太空，研发和 QA 很难直接落地

这个 Skill 的目标，是把 **代码 CR + 单测生成与执行 + 代码臃肿检查 + 服务端 QA 风险专检** 收敛成一次可交付输出。

如果它帮你省下了读代码和补测时间，欢迎点个 **Star** ⭐

---

## 它解决什么问题

### 1. 不只看代码对不对，还看服务端风险有没有漏
普通 CR 往往停留在：
- 有没有空指针
- 分支有没有漏
- 错误处理有没有写

但真实线上风险经常来自这些更“服务端”的问题：
- 幂等没做，重复请求导致重复写库 / 重复发奖
- 频控没兜住，导致超发、刷接口、资源打爆
- 并发竞态没防住，导致状态错乱或库存被穿透
- 配置缺失或默认值错误，导致线上逻辑直接跑偏
- 奖励安全没兜底，导致金额越界、次数越界、资产错误发放
- 状态机流转不严谨，导致非法状态跳转、反复结算、回滚异常

这个 Skill 会把这些维度显式写进分析与报告里，而不是停留在“看起来代码还行”。

### 2. 不只说“建议补测”，而是直接列 case
很多分析最后都会落在一句：
> 建议补一下边界和异常场景。

这句话基本等于没说。

这个 Skill 会直接给出 **建议补测清单**，包括：
- case 名称
- 优先级（P0-P3）
- 风险标签（幂等 / 并发 / 配置 / 状态机 / 奖励安全 ...）
- 输入条件
- 预期结果
- 为什么值得补

这样 QA、研发、CR 同学可以直接继续执行，而不是重新想一遍测试点。

### 3. 让 CR 报告更像成品，而不是草稿
输出默认包含：
- 风险标签
- P0-P3 优先级
- 待确认风险区
- 分析边界声明
- 建议补测清单

适合直接贴给：
- 研发同学
- QA 同学
- MR / PR 评论区
- 评审会或复盘文档

---

## 核心能力

### 1. 代码 CR
重点检查：
- 逻辑正确性
- 错误处理与健壮性
- 边界条件
- 安全风险
- 并发与资源问题
- 可读性与可维护性
- 服务端 QA 风险专检

### 2. 服务端 QA 风险专检
重点关注：
- 幂等
- 频控 / 配额 / 次数限制
- 并发竞态
- 配置缺失 / 默认值错误 / 开关兜底
- 奖励安全 / 金额安全 / 次数安全
- 状态机流转 / 非法状态跃迁 / 回滚一致性

### 3. 单测生成与执行
- 优先补最小可运行测试
- 尽量直接执行测试并归因失败原因
- 区分测试问题、环境问题、业务缺陷暴露

### 4. 代码臃肿检查
识别：
- 过度抽象
- 重复逻辑
- 函数过长
- 嵌套过深
- 不必要复杂度

---

## 分析模式

### `fast`
适合快速排风险。
- 快速给出高价值风险和最关键补测点
- 收敛上下文，优先节省时间
- 适合日常 CR 初筛

### `standard`
默认模式。
- 完整执行 CR、单测生成与执行、臃肿检查
- 输出风险标签、优先级、边界声明和补测建议
- 适合大多数日常研发 / QA 协作场景

### `deep`
适合核心链路和高风险逻辑。
- 深入检查幂等、并发、配置、奖励安全、状态流转
- 强化“待确认风险区”和“建议补测清单”
- 适合策略、交易、奖励、资金、状态机等逻辑

---

## Quick Start：5 分钟上手

### Step 1. 准备目标
给出以下任一输入即可：
- 一段 Go / Python 代码片段
- 一个文件路径
- 同一模块下的少量相关文件路径

### Step 2. 选择模式
推荐默认：
- 日常使用：`standard`
- 时间紧：`fast`
- 高风险链路：`deep`

### Step 3. 发起任务
示例输入：

```text
language: go
input_type: file_path
targets:
  - app/service/order_service.go
execution_goal: review_and_test
analysis_mode: deep
```

### Step 4. 获取结构化输出
你会得到一份可直接继续使用的报告，包含：
- 代码 CR 结论
- 测试生成和执行结果
- 服务端风险标签
- P0-P3 优先级
- 待确认风险区
- 分析边界声明
- 建议补测清单
- 是否存在代码臃肿问题

---

## 输出效果示例

### 文字版“截图”示意

```markdown
# 三合一代码检查报告

## 0、分析背景
- 分析模式：deep
- 分析边界声明：当前仅分析 order_service.go 与其直接依赖，未覆盖异步消费链路
- 待确认风险区：库存扣减与发奖回调是否共享同一幂等 key，当前代码中未看到明确证据

## 一、代码 CR
1. [P0][风险标签：幂等 / 奖励安全] 重试请求可能重复发奖
2. [P1][风险标签：配置] 配置缺失时直接走默认金额，存在超发风险
3. [P1][风险标签：状态机] 订单状态从 CREATED 直接跳到 FINISHED，缺少中间校验

## 二、单测生成与执行
- 生成结果：部分成功
- 执行结果：部分失败

### 建议补测清单
1. 重复请求使用相同 business_id 重放两次
   - 优先级：P0
   - 风险标签：幂等 / 奖励安全
   - 预期结果：只允许一次成功发奖
2. 配置中心返回空奖励配置
   - 优先级：P1
   - 风险标签：配置
   - 预期结果：请求失败或走安全兜底，不允许发默认大额奖励
```

这类输出的目标不是“看起来很专业”，而是**真的能直接拿去做后续动作**。

---

## 适用场景

适合以下任务：
- Review 一段 Go / Python 服务端代码
- 给某个函数或文件补单测
- 看测试执行结果并归因失败原因
- 判断某段实现是否写得太重、太绕、太抽象
- 对服务端高风险逻辑做专项排查
- 在 CR 中补齐幂等 / 并发 / 配置 / 奖励安全 / 状态机视角

---

## 不适用场景

以下场景不建议使用这个 Skill：
- 只想做纯代码修改，不需要 CR / 单测 / 臃肿检查
- 目标不是 Go / Python 服务端代码
- 只想看覆盖率数字，不需要分析和补测
- 只有零散口头描述，没有代码片段或文件路径

---

## 输出报告有什么升级

相较于普通“看代码 + 给建议”，这个 Skill 的报告模板增加了：

- **风险标签**：幂等 / 并发 / 配置 / 频控 / 奖励安全 / 状态机 ...
- **优先级**：P0 / P1 / P2 / P3
- **待确认风险区**：证据不足但值得继续追的区域
- **分析边界声明**：明确本次没覆盖到哪里，避免虚假确定性
- **建议补测清单**：不是泛泛建议，而是具体 case

---

## 目录结构

```text
backend-code-cr-ut-bloat/
├── SKILL.md
├── README.md
├── LICENSE
├── .gitignore
├── scripts/
│   └── detect_test_command.py
├── references/
│   ├── bloat-checklist.md
│   ├── code-review-checklist.md
│   ├── qa-risk-special-inspection.md
│   ├── test-report-format.md
│   ├── unit-test-checklist.md
│   └── unit-test-generation-and-run.md
├── assets/
│   └── report-template.md
└── agent-runtime/
```

---

## 核心资源

- `SKILL.md`：主流程与触发条件
- `references/code-review-checklist.md`：代码 CR 维度
- `references/qa-risk-special-inspection.md`：服务端 QA 风险专检
- `references/unit-test-generation-and-run.md`：单测生成与执行规范
- `references/unit-test-checklist.md`：补测缺口与建议清单输出规范
- `references/test-report-format.md`：报告格式
- `references/bloat-checklist.md`：臃肿检查标准
- `assets/report-template.md`：报告模板
- `scripts/detect_test_command.py`：测试命令探测脚本

---

## 一个简单示例

### 输入

```text
language: python
input_type: file_path
targets:
  - service/reward_dispatcher.py
execution_goal: review_and_test
analysis_mode: standard
```

### 预期输出

- 一份带风险标签和优先级的 CR 报告
- 若可行，生成对应测试文件
- 测试执行结果（通过 / 失败 / 无法执行）
- 失败原因归因
- 建议补测清单
- 是否存在代码臃肿问题

---

## 为什么它更容易拿到 Star

因为它解决的是很具体、很常见、又很痛的事情：
- 读代码很花时间
- CR 容易流于形式
- 服务端风险容易漏
- 单测补点经常说不具体

这个 Skill 不试图做一个大而全的平台，而是把**服务端 QA 真正需要的那一层判断和输出补齐**。

如果你的团队也经常遇到这些问题，欢迎给个 **Star**。

---

## License

本项目采用 [MIT License](LICENSE)。
