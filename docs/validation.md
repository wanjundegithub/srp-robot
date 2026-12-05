# 初始化验收记录

环境为 2026-12-05 的受管 Linux 工作区，Python 3.14.4、codex-cli 0.174.0。以下结果适用于本次环境。

| 检查 | 实测与结果 |
| --- | --- |
| 初始边界 | 当前目录和父目录 git rev-parse 均返回 128。无项目文件，检查的祖先、当前目录及用户 Codex 目录没有已有 AGENTS 指令文件。.git、.agents、.codex、.aws 为只读挂载。git init 因 .git/description 只读返回 128。 |
| 文件结构 | bin/harness check 通过；skill-creator 的 quick_validate.py 对八份 SKILL.md 全部报告有效。 |
| 运行时发现 | 对 codex app-server 的 initialize、initialized、skills/list 发起本地协议查询，传 cwds 和 forceReload。因默认运行目录只读，发现探针使用临时空 CODEX_HOME。当前目录匹配 0 项；复制项目到临时 Git 仓库并运行 install-skills 后，八个名称全部返回 scope=repo、enabled=true，路径解析到各自的 skills/ 源文件。此查询无需模型。 |
| 命令契约 | 实际 help、list、check 返回 0。当前目录 doctor 返回 1，明确报告两个未安装项。临时仓库安装链接后替身 doctor 返回 0。未知命令和缺参返回 2，替身子进程失败返回 23，PATH 缺 Codex 返回 127。 |
| 参数与选择 | 八个模型入口经同一可执行 bin/harness 测试。替身读取 stdin，核对 skill、原文、含空格的任务路径与参数向量；中文、单双引号、命令替换、管道和分号均作为数据传递。注入探针文件未出现。 |
| 连续性与门禁 | 在临时目录创建两个独立任务，添加 A1、A2，经历未配置、环境不可用、部分通过、恢复和全部通过。检查失败返回非零，全部测试通过但 done 尚未确认时仍未达到交付条件。破坏 skill 文件后重新 verify 清除旧通过结论。第二个任务字节保持一致。 |
| 真实只读冒烟 | 当前目录运行 bin/harness discover，Codex 在 Git 信任检查处退出 1。临时 Git 仓库用同一入口与本机配置重试，内置 app-server 因只读文件系统退出 1。没有模型答复，无法验证“观察事实／待验证假设”的实际输出。codex login status 未能解析本机认证文件。访问官方文档的 DNS 查询失败。 |
| 业务验收 | 初始项目尚无业务代码与 bin/test-project。当前已测试适配器调用契约，真实业务验收待首个项目接入。 |

复跑离线回归使用 `python3 -m unittest discover -s tests -v`。三组测试分别覆盖命令契约、选路与参数、跨调用证据与交付门禁。正式 tasks/ 只含目录占位文件。最终 Git 状态因只读 .git 尚未初始化而不可用；源码、文档及模板已检查 UTF-8、BOM 和换行，bin/harness 有执行权限。
