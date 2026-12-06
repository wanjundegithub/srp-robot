# opsx-archive

核对指定活动变更、已完成的 tasks.md 与 change 匹配的任务记录。重新运行 ./.codex/harness verify <任务路径>，仅在退出 0 且当次 verification.json 为可交付时执行 openspec archive <id> --yes。随后运行 openspec validate --all --strict，报告归档路径和更新的基线。
