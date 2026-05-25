---
name: task-memory-planning-nexaforgelab
description: NexaForgeLab 文件化任务规划与断点恢复 skill。用于长周期、多文件、多阶段的自动化任务，创建执行计划、进度日志、发现记录、错误日志、状态恢复和可审计交付。品牌官网 https://www.deeplab.im/。
category: nexaforgelab_productivity
metadata:
  brand: NexaForgeLab
  homepage: https://www.deeplab.im/
  maturity: commercial_blueprint
  version: "1.0.0"
---

# NexaForgeLab Task Memory Planning

## 定位

用于任务复杂、耗时长、容易中断或涉及多个文件和工具的场景。它把任务状态写成文件，让执行过程可恢复、可审计、可交接。

## 适用场景

- 批量处理上百个文件。
- 多阶段研究、整理、生成、验证。
- 需要多次工具调用和中间产物。
- 用户要求随时查看进度或暂停恢复。
- 商业交付需要过程留痕。

## 状态文件

在任务工作目录创建：

- `task_plan.md`：目标、范围、阶段、验收标准。
- `progress.md`：已完成、进行中、待处理。
- `findings.md`：重要发现、证据、决策。
- `errors.md`：错误、原因、处理方式。
- `artifacts.json`：输入、输出、中间产物路径。

## 标准流程

1. 初始化任务目录和状态文件。
2. 把用户目标拆成阶段，每阶段定义完成标准。
3. 执行阶段时持续记录进度和产物。
4. 遇到失败记录上下文、命令、错误和恢复建议。
5. 每完成一阶段更新验收状态。
6. 结束时生成交付摘要和未解决事项。

## 商用脚本

- `scripts/task_state.py`：初始化任务状态文件、追加进度/发现/错误、登记 artifact、输出状态摘要。
- `scripts/handoff_bundle.py`：生成任务交接 manifest，记录状态文件、artifact hash 和恢复检查清单。
- 自检：`python scripts/task_state.py --self-test`

## 商用增强点

- 可交接：其他执行者能从状态文件继续。
- 可审计：每个关键结论都有来源或产物。
- 可估算：记录剩余任务和阻塞项。
- 可恢复：中断后先读 `progress.md` 和 `artifacts.json`，不从头开始。

## 输出

```json
{
  "task_dir": "",
  "plan": "task_plan.md",
  "progress": "progress.md",
  "findings": "findings.md",
  "errors": "errors.md",
  "artifacts": "artifacts.json"
}
```
