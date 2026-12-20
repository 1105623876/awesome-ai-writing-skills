# 第三方来源与许可

`references/paper-translate/`、`references/paper-well-know/` 和 `references/concept-well-know/` 由本仓库 PR #2 的贡献改写，各自的 MIT [翻译许可](references/paper-translate/LICENSE)、[阅读许可](references/paper-well-know/LICENSE)和[概念许可](references/concept-well-know/LICENSE)原样保留（Copyright (c) 2026 ai-writing contributors）。它们不捆绑论文或标准正文；使用时访问的论文、网页、字体和外部工具仍按各自许可处理。

根目录的 [MITNC-1.0](LICENSE) 适用于本项目原创入口、文档、示例和自检脚本中有权采用该条款的内容。此前按 MIT 发布的版本仍可按[当时的 MIT 许可证](https://github.com/1105623876/awesome-ai-writing-skills/blob/b34c6c8/LICENSE)使用。MITNC 正文取自 [The Shop 的固定版本](https://github.com/the-shop/mitnc/blob/c60939f0d38bcd3368c16680de33d2cf96adb87a/LICENSE)，沿用本项目原有版权署名。

`references/` 保存以下参考 skill 的来源材料。来源、版本和整合方式见 [SOURCES.md](SOURCES.md)。PR #2 的贡献、各上游材料及捆绑依赖继续适用各自的原许可，版权声明和许可文本随文件保留。

## MIT 项目

| 项目 | 原版权声明 | 许可证依据 |
|---|---|---|
| [asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) | Copyright (c) 2026 Dustin Yuchen Teng | [LICENSE](references/asd-ste100/LICENSE) |
| [Humanizer-zh](https://github.com/op7418/Humanizer-zh) | Copyright (c) 2026 歸藏 | [LICENSE](references/humanizer-zh/LICENSE) |
| [qu-ai-wei](https://github.com/hzblacksmith/qu-ai-wei) | Copyright (c) 2026 Frank Li | [LICENSE](references/qu-ai-wei/LICENSE) |
| [CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills)（收录其 `ccf-paper-writer` skill 及 `ccf-humanization` 的改写参考，置于 `references/ccf-writing-skills/`） | Copyright (c) 2026 Chaoyue Li | [LICENSE](references/ccf-writing-skills/LICENSE) |
| [answer-me-with-html](https://github.com/QingYunA/answer-me-with-html)（参考与捆绑渲染器） | Copyright (c) 2026 Answer me with HTML contributors | [LICENSE](references/answer-me-with-html/LICENSE) |
| [humanizer](https://github.com/blader/humanizer) | Copyright (c) 2025 Siqi Chen | [LICENSE](https://github.com/blader/humanizer/blob/main/LICENSE)；中文参考声明的上游 |
| [stop-slop](https://github.com/hardikpandya/stop-slop) | Copyright (c) 2025 Hardik Pandya | [LICENSE](https://github.com/hardikpandya/stop-slop/blob/main/LICENSE)；Humanizer-zh 声明的参考 |

上述各版权声明分别与下列 MIT 许可文本一起保留：

```text
MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Apache-2.0 项目

[nature-skills](https://github.com/Yuan1z0825/nature-skills) 的 `skills/nature-shared/core/` 中五份文件经改写后置于 `references/nature-writing/references/`，采用 Apache License 2.0，许可全文见 [LICENSE](references/nature-writing/LICENSE)。上游仓库未附 NOTICE 文件。按该许可第 4 条，每个改写文件开头注明了来源提交和修改范围，选取与改写说明见 [SOURCES.md](SOURCES.md)。

## 其他材料

HTML 渲染脚本捆绑了 `@dagrejs/dagre` 3.1.1、`@dagrejs/graphlib` 4.0.5 和 `marked` 18.0.14。各依赖的完整署名与 MIT 许可保存在[渲染器许可清单](references/answer-me-with-html/scripts/THIRD_PARTY_NOTICES.md)中。marked 的 LICENSE 另含 John Gruber 的 Markdown 版权与 BSD 风格条款，dagre 的附加打包声明也一并保留。

Humanizer-zh 声明其内容基于维基百科社区的 [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) 页面。该页面的文本采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 许可，另有条款可能适用。页面保留[贡献者历史](https://en.wikipedia.org/w/index.php?title=Wikipedia:Signs_of_AI_writing&action=history)。此处仅记录上游声明和页面许可。

CCF 参考自带的 3 篇论文 PDF（`references/ccf-writing-skills/paper_ref/`）**未包含在本仓库中**（已由 `.gitignore` 排除）；其版权归论文作者或出版方，上游仓库的 MIT 许可不当然延伸至这些论文。ASD-STE100 标准正文和官方词典不在本项目中，参考 skill 的 MIT 许可不延伸至该标准。
