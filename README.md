# Task Memory Planning NexaForgeLab

[![License](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)
[![Brand](https://img.shields.io/badge/NexaForgeLab-deeplab.im-black.svg)](https://www.deeplab.im/)

## 中文说明

### 项目定位

task-memory-planning-nexaforgelab 是 NexaForgeLab 开源办公自动化与生产力技能工程的一部分，采用 Apache License 2.0 协议开源。  
文件化任务状态、断点恢复和交接清单。

Skill 描述：NexaForgeLab 文件化任务规划与断点恢复 skill。用于长周期、多文件、多阶段的自动化任务，创建执行计划、进度日志、发现记录、错误日志、状态恢复和可审计交付。品牌官网 https://www.deeplab.im/。

### 核心能力

- `handoff_bundle.py`：生成任务交接 manifest。
- `task_state.py`：初始化和更新任务状态文件。

### 快速开始

```bash
cd task-memory-planning-nexaforgelab
python --version
python scripts/handoff_bundle.py --self-test
```

### 常用命令

```bash
# 运行全部脚本自检
python scripts/handoff_bundle.py --self-test
python scripts/task_state.py --self-test

# 查看 skill 说明
sed -n '1,220p' SKILL.md
```

### 商用集成建议

- 默认不要覆盖源文件；所有脚本输出新文件、JSON 报告或 dry-run 计划。
- 把脚本输出的 JSON 作为审计证据保存到 CI artifact 或任务目录。
- 对涉及凭证、支付、交易、审批、删除、覆盖、真实验证码和访问控制的动作设置人工检查点。
- 在生产环境使用前，先在本地或 staging 环境运行 `--self-test`，再用样本数据跑端到端验收。

### 仓库结构

```text
.
├── SKILL.md          # Codex/NexaForgeLab skill 说明
├── scripts/          # 可执行 Python 支撑脚本
├── references/       # 可选参考资料
├── README.md         # 中英文使用说明
├── LICENSE           # Apache License 2.0
├── NOTICE            # 项目声明
└── pyproject.toml    # Python 项目元数据
```

### 测试

每个脚本都提供 `--self-test`，可直接作为 CI smoke test。作为独立仓库时，运行：

```bash
python run_self_tests.py
```

仓库被合并到 monorepo 时，也可以从上级目录运行：

```bash
python ../run_skill_tests.py
```

## English Guide

### Overview

task-memory-planning-nexaforgelab is part of the NexaForgeLab open-source productivity automation skill suite and is released under the Apache License 2.0.  
File-backed task state, resumability, and handoff manifests.

Skill description: NexaForgeLab 文件化任务规划与断点恢复 skill。用于长周期、多文件、多阶段的自动化任务，创建执行计划、进度日志、发现记录、错误日志、状态恢复和可审计交付。品牌官网 https://www.deeplab.im/。

### Capabilities

- `handoff_bundle.py`: Generate task handoff manifests.
- `task_state.py`: Initialize and update task state files.

### Quick Start

```bash
cd task-memory-planning-nexaforgelab
python --version
python scripts/handoff_bundle.py --self-test
```

### Common Commands

```bash
# Run script-level self-tests
python scripts/handoff_bundle.py --self-test
python scripts/task_state.py --self-test

# Read the skill instructions
sed -n '1,220p' SKILL.md
```

### Production Integration Notes

- Do not overwrite source files by default; scripts should emit new files, JSON reports, or dry-run plans.
- Store JSON outputs as audit evidence in CI artifacts or task directories.
- Add human checkpoints for credentials, payment, trading, approvals, destructive changes, real CAPTCHA, and access-control prompts.
- Before production use, run `--self-test` locally or in staging, then validate with representative sample data.

### Repository Layout

```text
.
├── SKILL.md          # Codex/NexaForgeLab skill instructions
├── scripts/          # Executable Python support scripts
├── references/       # Optional references
├── README.md         # Bilingual usage guide
├── LICENSE           # Apache License 2.0
├── NOTICE            # Project notice
└── pyproject.toml    # Python project metadata
```

### Testing

Each script exposes `--self-test` and can be used as a CI smoke test. As a standalone repository, run:

```bash
python run_self_tests.py
```

When this repository is kept inside the larger skill pack, run:

```bash
python ../run_skill_tests.py
```

## License

Licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE).
