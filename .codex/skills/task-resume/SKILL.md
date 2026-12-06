---
name: task-resume
description: 恢复已有任务并从实际证据确定第一步。
---

# 恢复已有任务并从实际证据确定第一步

触发示例：“接着这个任务上次失败的地方继续”。

先读 AGENTS.md 和 docs/task-record.md。使用入口传入的 input 和 task；有任务时先读该目录的 task.json。通过自然语言直接调用时，涉及任务写入且尚无记录可用，先用 .codex/harness new 创建。

读取任务、同目录 verification.json（如有）、最近 history、git status 和实际相关文件。对照变更与验证时间，指出已验证项、过期或缺失证据、未解问题，以及第一项具体动作。保留已有成果。

答复注明依据与下一步；若用户已授权继续实施，按任务类型进入对应循环。记录与现场冲突时先用最小检查消除冲突。
