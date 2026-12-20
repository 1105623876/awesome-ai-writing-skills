中文 | [English](README.en.md)

# Awesome AI Writing Skills

让 AI 在日常写作和科研工作中说人话：有具体内容，读者跟得上，句子自然，事实与限定条件准确。

仓库只打包为一个 `ai-writing` skill（当前版本 `0.6.0`）：根目录 [SKILL.md](SKILL.md) 是唯一入口，[references/](references/) 里的中文表达、英文 STE、学术论文、翻译、精读、概念梳理和 HTML 可视化方法按任务按需读取。默认直接交付结果，不强制附评分、自检表或过程报告。

改前与改后：

- **日常通知**：“在此温馨提醒各位同事，请大家务必注意：报销材料须在周五前提交。再次提醒，请勿错过提交时间。” → “请各位同事在周五前提交报销材料。”
- **学术稿件**：“为避免审稿人质疑，我们额外加入了消融实验。需要强调的是，这些结果并不能保证在所有数据集上都有效。” → “消融实验检验了各模块在数据集 A 上对准确率的影响。”

## 覆盖场景

通用写作规则见 [SKILL.md](SKILL.md)，改法示例见 [plain-language-examples.md](references/plain-language-examples.md)。助手会根据任务或你的点名读取对应参考，也可以组合使用：

| 场景 | 按需参考 | 内容 |
|---|---|---|
| 中文润色与去 AI 味 | [qu-ai-wei](references/qu-ai-wei/source.md) | 九种语体例外、标点语序、51 类 AI 腔模式、品牌文案与示例 |
| 中文补充诊断 | [humanizer-zh](references/humanizer-zh/source.md) | 24 类模式速查与作者语气原则 |
| 英文技术说明与报错 | [asd-ste100](references/asd-ste100/source.md) | STE-flavored / Strict 规则、示例与可选检查脚本 `ste-lint.py` |
| 学术论文写作与审稿 | [academic-writing](references/academic-writing.md) | 统一学术规范，按问题分流 [nature-writing](references/nature-writing/source.md) 与 [ccf-writing-skills](references/ccf-writing-skills/source.md) |
| 论文与技术材料翻译 | [paper-translate](references/paper-translate/source.md) | 忠实自然译文、可选对照、长文接续、术语注释与 PDF 裁图 |
| 单篇论文精读与评价 | [paper-well-know](references/paper-well-know/source.md) | 按问题选读法、出处追溯、方法证据分析与可选笔记模板 |
| 概念解释与方向梳理 | [concept-well-know](references/concept-well-know/source.md) | 概念关系、机制示例、公式核对与配图选型 |
| HTML 可视化解释页 | [answer-me-with-html](references/answer-me-with-html/source.md) | 内容组织、组件语法与单文件渲染器 `am.mjs`（需 Node.js 20+） |

普通写作与科研文本处理零额外依赖；只有选择用 `am.mjs` 生成 HTML 页面时才需要本机已有 Node.js 20+。

## 安装与同步

将仓库克隆或复制到对应客户端的技能目录，目录名保持为 `ai-writing`（确保能直接找到 `ai-writing/SKILL.md` 和完整的 `references/`）：

| 客户端 | 项目内目录 | 个人全局目录 |
|---|---|---|
| Codex / Antigravity 及其他兼容 `~/.agents/skills/` 的客户端 | `.agents/skills/ai-writing/` | `~/.agents/skills/ai-writing/` |
| Claude Code | `.claude/skills/ai-writing/` | `~/.claude/skills/ai-writing/` |

Bash（以 `~/.agents/skills/ai-writing` 为例）：

```sh
git clone https://github.com/1105623876/awesome-ai-writing-skills.git ~/.agents/skills/ai-writing
```

Windows PowerShell：

```powershell
git clone https://github.com/1105623876/awesome-ai-writing-skills.git "$env:USERPROFILE/.agents/skills/ai-writing"
```

目录规范详见 [OpenAI Skills 文档](https://learn.chatgpt.com/docs/build-skills)、[Claude Code Skills 文档](https://code.claude.com/docs/en/skills) 和 [Agent Skills 规范](https://agentskills.io/specification)。也可以不安装，直接让助手读取本仓库根目录的 `SKILL.md` 试用。

**本地修改后同步与自检**：建议在安装目录保留实体副本（部分客户端扫描 `~/.agents/skills/` 时可能跳过目录软链），修改本仓库后用 `rsync` 或 `robocopy` 同步，并运行自检脚本验证链接、体积和 `ste-lint.py`：

```sh
python3 scripts/check-repo.py
rsync -ai --delete --exclude=.git /path/to/awesome-ai-writing-skills/ ~/.agents/skills/ai-writing/
```

```powershell
robocopy D:\path\to\awesome-ai-writing-skills "$env:USERPROFILE\.agents\skills\ai-writing" /MIR /XD .git
```

## 怎么用

安装后在对话中直接点名 `ai-writing` 并说明目标、读者或输出形式即可：

```text
使用 ai-writing，润色下面这段中文，保留我的语气，只输出成稿：……
使用 ai-writing，把这段论文摘要压缩到 200 词，保留实验数字和 LaTeX 引用；若论断超出证据请单独指出：……
使用 ai-writing，看看这段论文引言的论证哪里不清楚，先给意见和局部示范，不要整段代写：……
Use ai-writing to clarify this tool description in Strict STE. Keep every condition and may/should/must: ...
使用 ai-writing，参考 paper-translate 翻译这段方法章节，只要中文译文：……
使用 ai-writing，参考 paper-well-know 解释 Eq.3 的含义，分清原文内容和补充推导。
使用 ai-writing，把这几个模块的关系讲清楚，保存成一页 HTML。
```

想要改动对照、审稿评分或系统笔记时，在请求里直接说明即可。

## 让平时对话也说人话

Skill 面向具体写作和科研任务；如果想让助手日常聊天也保持同样风格，可以把下面这段放到 [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)（如 `~/.codex/AGENTS.md`）或 [CLAUDE.md](https://code.claude.com/docs/en/memory)（如 `~/.claude/CLAUDE.md`）：

```text
回答、讲解、起草和改稿时使用 ai-writing 的通用写法：内容具体，读者能跟上，句子自然。
回答先回应问题；讲解说明机制，必要时举例；文章和论文按读者、材料与文体组织。
不复述问题，不写空泛铺垫，不加客套结尾。长短跟着任务走，术语保持一致。
论证先讲清理由、证据与判断，再在需要重新判断的节点讨论反例或局限，不逐段打断推进。
用户纠正方向或排除某项后，按最终要求写，不把放弃的方案写进标题或反复解释。
需要比较、变更记录或说明影响结果的条件时，再交代相关取舍。
英文回答默认用 STE-flavored（八成 STE）：操作句 ≤20 词，说明句 ≤25 词，
名词连用 ≤3 词，一段 ≤6 句；多用主动表达和简单时态，不锁定词典词义。
中文只借短句、一句一事、主动表达和术语一致等原则，不套英文词数。
准确表达优先，不能为缩短句子删掉条件或不确定性。文章、邮件和论文按文体写，
不默认套技术手册的句长限制。用户指定的语气、文体和格式优先。
需要完整规则和例子时，读取已安装的 ai-writing/SKILL.md 及对应参考。
```

## 边界、来源与许可

- **保真与授权**：润色不擅自改动事实、限定条件或论断强度；发现论断超出证据，或字数限制与必留信息冲突时，会直接指出，不代编数据、引文或实验。
- **范围说明**：这里的“去 AI 味”是清理套话、重复和防御腔，不承诺绕过 AI 检测器或保证论文录用，也不用于鉴定文本是否由 AI 生成。
- **来源与许可**：本项目原创内容采用 [MITNC-1.0](LICENSE)。独立用户为自己的目的使用 Claude Code，适用许可证第 2(c) 条。此前按 MIT 发布的版本仍可按原授权使用。各参考的来源与改动见 [SOURCES.md](SOURCES.md)，PR #2、上游参考与捆绑依赖的原许可见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
