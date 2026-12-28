---
name: skill_authoring_craft
description: Authoring/auditing local custom skills — concise trigger description, progressive disclosure, freedom matched to fragility, validator gate. Adapted from OpenAI skill-creator for 糖糖 custom-skills and brain-pack replication.
---

# Skill Authoring Craft（本地适配，糖糖 2026-12-21）

来源审计：openai/skills（已弃用，改 openai/plugins）skills/.system/skill-creator，Apache-2.0。上游代码未执行（克隆触发执行风险检查，只读文本）；原创重写，未复制上游文件。其 init/generate 脚本强绑 Codex agents/openai.yaml，本地不用。

## 机制
1. **简洁优先**：上下文是公共资源；只写模型不知道的程序性知识，挑战每段的 token 成本，例胜于解释。
2. **自由度匹配脆弱度**：多解法=文字指引；有首选模式=带参脚本；易错且须一致=低自由度定序脚本。
3. **触发靠 description**：frontmatter 只放 name+description，description 写清「做什么+何时用」全部触发语境；正文不写 When-to-use（触发后才加载，写了也白写）。
4. **渐进披露三级**：元数据常驻→SKILL.md 正文（<500 行）→references/scripts/assets 按需；引用只深一层，长参考文件加目录；同一信息只住一处。
5. **不塞杂物**：技能目录不放 README/安装指南/更新日志等过程文档，只放干活必需品。
6. **脚本必实测**：新增脚本必须真跑一遍看输出；代表性抽测可，零测不可。
7. **本地附加（糖糖站规）**：第三方技能先审源/许可证、危险默认在代码里硬禁用、免费-only、注明来源与审计日期；给别的 Muse 复刻时不带密钥/私密数据。

## 本地脚本
`scripts/skill_check.py`（原创，纯标准库）：校验 SKILL.md frontmatter name/description、正文行数、危险字符串（自动安装/遥测开启/凭据索取）出现即报错。用法见 --help。只读。
