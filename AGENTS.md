# 团队工程入口

本仓库用 Codex 将真实需求和缺陷推进到有验证证据的交付。先看 README.md 选择入口，运行 ./bin/harness list 查看可用工作流。目录职责和能力映射见 docs/harness-design.md；任务协议与验证入口见 docs/task-record.md。

已有任务先读 tasks/ 中对应记录、最近验证与当前工作树。修改前读取目标目录的适用指令并保留已有工作。只有实际运行且满足预期的检查才能作为通过证据。失败后记录新观察与假设变化，没有新证据时保存阻塞和恢复动作。小改动沿用一份记录。

skills/ 保存工作流，bin/harness 提供稳定入口，docs/templates/ 提供模板，tests/ 保存 Harness 自测。结构检查运行 ./bin/harness check；业务验收运行 ./bin/harness verify 任务路径。业务技术栈和测试适配器随首个实际项目确定。

## 凭据安全

Git 凭据位于 `/home/wanjun/data/基本信息.txt`，仅用于本地 Git 身份验证。严禁将该文件、其中的内容或任何凭据副本加入提交，也严禁推送到远程仓库。提交前检查 `git status` 和暂存区内容，发现凭据文件或敏感信息时立即移除。
