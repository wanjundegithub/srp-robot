# opsx-propose

用 openspec list --json 检查现有变更，按输入续用变更或用 openspec new change <id> 建立变更。读取 openspec status --change <id> --json，按依赖顺序读取 openspec instructions <artifact> --change <id> --json 并完成提案、规格增量、设计和任务清单。按 docs/task-record.md 续用或创建 Harness 记录，填写 change 和编号验收项。运行 openspec validate <id> --strict，交付计划和任务路径。

提案完成后执行 opsx-reflect plan <变更名>。将退回项交给计划作者，复审通过后交给实施。

在生成规格时按业务规则做实例映射，比较能产生不同预期的具体例子，把已确认实例写入编号场景，未决问题写入 issues。涉及模块边界、持久化或公共接口时，在 design.md 写出候选方案、选择依据、代价与重审条件，提交 plan 反思时附上对应位置。
