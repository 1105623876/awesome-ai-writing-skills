# 学术稿件与论文指导入口

本文件是根目录 [SKILL.md](../SKILL.md) 下的学术写作统一索引，负责承接长篇起草、结构重组、论断与局限处理、小节划分，以及按问题分流到 [Nature 章节参考](nature-writing/source.md) 与 [CCF 论文参考](ccf-writing-skills/source.md)。一般论文、综述与学位论文均适用，不要求另装独立 skill。

## 范围与语言原则

- **局部润色**：沿用原稿结构、Markdown/LaTeX 格式、引用键与论断强度，只改当前段落的问题；不自动扩成全文重组或模拟审稿。
- **综述与一般论文**：按研究问题、方法脉络或关键争议组织，分清他人发现、本文方法与已有结果，不逐篇堆摘要。
- **证据与授权**：论断超出现有证据时，指出具体缺口并建议收窄写法；用户已授权按证据修订时直接改，只要求语言润色时保留原论断。不能靠润色补出实验结果或引文。
- **中文学术去套话**：先看 [qu-ai-wei 语体例外](qu-ai-wei/references/register-exceptions.md)，必要的学科术语、名词化和逻辑连接词不按口语标准删除。

## 起草与重组

1. **先定核心贡献**：找出这项工作最值得读者记住的东西——一个发现、一种新能力、一个方法上的想法或一份资源。标题、摘要、引言和各章节围绕它展开，最有力的证据放在前面，次要结果用来支撑它或压缩掉。
2. **选站得住的主线**：主要论断选证据最稳的一面。方法在精度上不占优、但在速度或成本上明显领先时，就以速度或成本为主线，精度照实报告，不围绕赢不了的指标组织全文。
3. **按成立逻辑叙述**：写清最终成立的论证链，不写成“先试了 A、后来又试了 B”的工作汇报。
4. **按实际贡献选结构**：发现、方法、理论、资源或综述各按自身逻辑组织，不强造“研究空白—洞见—机制”的统一模板，也不要求每段都有转折、局限或升华。

## 论断强度、局限与审稿修改

- **直接按证据强度落笔**：证据支持的论断直接写，不用自谦、预判审稿人或层层限定去削弱。
- **范围与局限各得其所**：适用范围在影响解释的位置写清（独立阅读的摘要或图注需要时可重述，避免无作用的反复提醒）；局限写在改变结论的位置，不在每段、每节末尾机械重复。
- **负面判断同样克制**：不把局部弱结果写成方法的普遍缺陷，不替论文揽下它没有声称的责任，也不主动提出与核心论断无关、现有证据又回答不了的问题。
- **按审稿意见改稿**：完整答复写进回复信，正文只改读者真正需要的部分；先替换或合并已有句子，再考虑新增，防止越改越肿。

## 小节划分

- 按论证单元划分小节：一个小节回答读者的一个问题，撑不起一两段的内容并入相邻部分。
- 不为每个模块、每组实验或每条局限单开小节，也不用一串加粗标签代替连贯段落。
- 会议模板、期刊或用户指定的固定章节照常保留。

## 按具体问题选读模块

Nature 语料归纳不是期刊规定，计算机会议的实验结构也不适用于所有学科；仅按当前问题读取对应文件，不必整套加载：

| 当前问题或任务 | 选读文件 | 说明 |
|---|---|---|
| 句子空泛、防御性强、反复预判审稿人 | [humanization.md](ccf-writing-skills/references/humanization.md) | 逐句提取科学信息、中英改写表与例外；保留有用的否定、负面结果和不确定性 |
| 摘要论证散乱、重点不清 | [nature-abstract.md](nature-writing/references/nature-abstract.md) | 交代贡献、依据与范围，也适用于方法、资源和理论论文取舍 |
| 引言脉络不清（发现/问题驱动） | [nature-introduction.md](nature-writing/references/nature-introduction.md) | 怎样从文献一步步收束到具体研究问题 |
| 引言脉络不清（方法/系统/CS 会议） | [section-modules.md](ccf-writing-skills/references/section-modules.md) | 读 `Introduction For Method Papers` |
| 相关工作只罗列文献或未区分最接近工作 | [section-modules.md](ccf-writing-skills/references/section-modules.md) | 读 `Related Work` 与引用句写法 |
| Results 顺序混乱或 Discussion 重复结果 | [nature-results-discussion.md](nature-writing/references/nature-results-discussion.md) | 区分证据呈现与结果综合 |
| Discussion 解释、外推与论断分寸难把握 | [discussion-argument-language.md](nature-writing/references/discussion-argument-language.md) | 把握解释、比较文献与不确定性措辞 |
| 正文太满、证据重复或划分补充材料 | [main-text-discipline.md](nature-writing/references/main-text-discipline.md) | 压缩正文与安排补充材料；不能把不利结果藏进补充材料 |
| 方法、实验或图表说明不清 | [section-modules.md](ccf-writing-skills/references/section-modules.md) | 按需读 `Method`、`Experiments` 或 `Figures And Tables` |
| 指定计算机会议适配 | [ccf-a-venue-map.md](ccf-writing-skills/references/ccf-a-venue-map.md)、[venue-adapters.md](ccf-writing-skills/references/venue-adapters.md) | 定位领域类别并查会议关注点；投稿细则以当年官方为准 |
| 借鉴强论文写作招式（用户点名） | [exemplars/index.md](ccf-writing-skills/references/exemplars/index.md)、[exemplar-style-analysis.md](ccf-writing-skills/references/exemplar-style-analysis.md) | 只选 2–4 张匹配卡片提取写法；核对细节须读原文 |
| 投稿前系统查漏（用户要求） | [writing-checklists.md](ccf-writing-skills/references/writing-checklists.md) | 选相关检查项，只报关键发现 |
| 根据低分或真实审稿意见改稿 | [score-lifting-loop.md](ccf-writing-skills/references/score-lifting-loop.md) | 排序可修复问题，区分写作修改与需要新证据的工作 |
| 模拟审稿（用户要求） | [expert-review-loop.md](ccf-writing-skills/references/expert-review-loop.md) | 审稿视角用于找证据缺口，正文仍按论文口吻写 |
