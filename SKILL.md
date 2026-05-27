---
name: backend-code-cr-ut-bloat
description: Generates and runs unit tests for backend Go/Python code while also performing code review and bloat inspection. Use when the user provides code snippets or file paths and wants automated test generation, test execution results, bug review, logic risk analysis, or unnecessary complexity diagnosis.
author: 张磊斌
---

# Backend code CR, unit test generation, and bloat review

对服务端 Go / Python 代码执行一个统一动作：**三合一质量诊断**。

这个 Skill 只处理以下一类任务：
- 对目标代码做代码 CR
- 为目标代码生成单测
- 执行生成后的单测并汇总结果
- 判断代码是否臃肿

## When to use

在以下场景使用：
- 用户要求 review Go / Python 服务端代码
- 用户要求自动生成单测并执行
- 用户要求查看测试通过情况、失败原因、修复建议
- 用户要求判断代码是否存在过度抽象、重复逻辑、函数过长或不必要复杂度
- 用户提供代码片段、单个文件路径或少量相关文件路径，希望输出结构化报告

## When NOT to use

以下情况不要使用本 Skill：
- 用户只想做纯代码修改，不需要代码检查或单测生成
- 用户要处理前端、客户端、SQL、Shell、Java、JS/TS 等非 Go / Python 服务端代码
- 用户只想做覆盖率统计报表，而不需要生成和执行单测
- 用户只提供零散描述，没有代码片段、文件路径或可定位的目标函数

## Input

```text
language: go | python | auto
input_type: code_snippet | file_path
targets: string[]
execution_goal: review_and_test | review_only | test_only | bloat_only
```

输入规则：
- `language` 未指定时，优先根据文件后缀或代码语法自动判断。
- `targets` 可为代码片段、单个文件路径，或同一模块下的少量相关文件路径。
- 默认 `execution_goal=review_and_test`，即输出完整三维结果。
- 如果用户只给代码片段且无法形成可运行工程，上述“单测生成”允许完成，但“单测执行”可能无法真正落地，必须在结果中明确说明阻塞原因。

## Output

始终输出以下结构；如果用户明确只要其中一项，可只保留对应章节。

```markdown
# 三合一代码检查报告

## 一、代码 CR
- 总体结论：通过 / 有风险 / 高风险
- 核心问题数：N
- 具体问题：...

## 二、单测生成与执行
- 生成结果：成功 / 部分成功 / 失败
- 执行结果：全部通过 / 部分失败 / 无法执行
- 生成的测试文件：...
- 通过的用例：...
- 失败的用例：...
- 失败原因：...
- 修复建议：...

## 三、臃肿检查
- 臃肿程度：低 / 中 / 高
- 核心问题数：N
- 具体问题：...

## 四、综合建议
- 优先处理项
- 是否建议继续补测 / 重构
```

## Steps

### Step 1: Validate input

- 确认用户提供了代码片段或文件路径。
- 若输入为空、路径不存在、代码不完整到无法判断语言，直接报错并说明缺少什么。
- 若只给一个文件路径，允许补充读取同目录测试文件和最少量直接依赖文件。

### Step 2: Identify scope and language

- `.go` 识别为 Go。
- `.py` 识别为 Python。
- 无扩展名时按代码语法识别，并在报告中写明假设。
- 收敛范围，只围绕用户指定代码与直接相关测试上下文工作，不做无限扩散。

### Step 3: Execute code review

- 读取 references/code-review-checklist.md。
- 检查逻辑正确性、错误处理、安全风险、边界条件、资源使用、并发风险与可读性。
- 每条问题都输出：位置、问题、风险、建议优先级、修复建议。

### Step 4: Generate unit tests

- 读取 references/unit-test-generation-and-run.md。
- 目标是为核心分支、异常路径、边界场景生成可执行单测。
- 优先生成最小可运行测试，不做无意义的大而全测试。
- 只新增或修改测试文件；不要修改业务代码。
- 生成前先识别：目标函数、关键分支、错误分支、边界输入、依赖点。
- 生成后的测试代码必须尽量直观、可读、易排查。

### Step 5: Execute generated tests

- 使用 `scripts/detect_test_command.py` 推断建议测试命令。
- 如果脚本成功返回命令，按其建议执行。
- 如果脚本无法判断，则按 references/unit-test-generation-and-run.md 中的兜底规则执行。
- 执行结果以工具输出为准，不要主观猜测。

### Step 6: Summarize test results

- 读取 references/test-report-format.md。
- 明确列出：
  - 哪些测试生成成功
  - 哪些测试执行通过
  - 哪些测试执行失败
  - 失败原因属于测试代码问题、环境问题，还是暴露了业务代码缺陷
- 若失败，必须给出修复建议。

### Step 7: Execute bloat inspection

- 读取 references/bloat-checklist.md。
- 判断是否存在过度抽象、函数过长、嵌套过深、重复逻辑、不必要复杂度。
- 只把“没有必要的复杂度”判定为臃肿；真实业务复杂度不要误判。

## On failure

- 如果输入不完整：返回缺失信息，不要编造结论。
- 如果单测已生成但无法执行：保留生成结果，并明确说明阻塞原因，例如缺少依赖、工程不可运行、只提供了代码片段。
- 如果单测执行失败：列出失败测试、失败日志摘要、失败归因和修复建议。
- 如果无法判断是测试问题还是业务代码问题：保守表述为“当前更像测试或环境问题，需进一步确认”。

## 目录与资源使用

- 主说明：`SKILL.md`
- 代码 CR 清单：`references/code-review-checklist.md`
- 单测生成与执行规范：`references/unit-test-generation-and-run.md`
- 测试报告格式：`references/test-report-format.md`
- 臃肿检查清单：`references/bloat-checklist.md`
- 测试命令探测脚本：`scripts/detect_test_command.py`
- 报告模板：`assets/report-template.md`

## 执行约束

- 默认先 CR，再单测生成与执行，最后做臃肿检查。
- 单测阶段只允许修改测试文件。
- 生成单测时优先覆盖：主流程、错误流程、边界条件。
- 输出时先给结论，再展开细节。
- 没发现问题也要明确写“当前未发现明显问题”。
- 若用户明确只需要某一部分结果，可裁剪输出，但不要改写其他流程定义。
