[中文](README.md) | English

# Awesome AI Writing Skills

Make AI write clearly in daily work and academic research: concrete content, logical flow, natural phrasing, and accurate facts and qualifiers.

This repository installs as a single Agent Skill named `ai-writing` (v0.6.0). The root [SKILL.md](SKILL.md) is the sole entry point. Files under [references/](references/) load on demand for Chinese prose, English STE, academic papers, translation, reading, explainers, and HTML. By default, the skill returns the requested text or answer directly without extra scorecards or audit reports.

Before and after:

- **Technical prose**: "It is important to note that this tool may potentially help to perform an analysis of the logs in order to identify errors." -> "This tool analyzes logs to find errors."
- **Academic paper**: "To address potential reviewer concerns, we include an ablation study. It should be emphasized that these results do not guarantee universal generalization." -> "The ablation isolates each component's contribution on Dataset A."

## What It Covers

Core rules live in [SKILL.md](SKILL.md), and worked examples live in [plain-language-examples.md](references/plain-language-examples.md). The assistant reads only the references needed for your task and can combine them:

| Task | Reference | Focus |
|---|---|---|
| Chinese editing & de-AI rewriting | [qu-ai-wei](references/qu-ai-wei/source.md) | Register exceptions, punctuation and word order, 51 AI-cliché patterns, brand copy, and examples |
| Chinese supplementary checks | [humanizer-zh](references/humanizer-zh/source.md) | 24 pattern checks and voice guidance |
| English technical docs & errors | [asd-ste100](references/asd-ste100/source.md) | STE-flavored and Strict rules, examples, and optional `ste-lint.py` checker |
| Academic writing & revision | [academic-writing](references/academic-writing.md) | Unified research-writing guide routing to [nature-writing](references/nature-writing/source.md) and [ccf-writing-skills](references/ccf-writing-skills/source.md) |
| Paper & technical translation | [paper-translate](references/paper-translate/source.md) | Faithful translation, optional side-by-side layout, long-document continuation, and PDF figure cropping |
| Single-paper reading & review | [paper-well-know](references/paper-well-know/source.md) | Question-driven reading, source tracing, evidence analysis, and optional report template |
| Concept & topic explainers | [concept-well-know](references/concept-well-know/source.md) | Concept relationships, mechanism examples, formula checks, and diagram selection |
| HTML visual explainers | [answer-me-with-html](references/answer-me-with-html/source.md) | Page structure, component syntax, and bundled `am.mjs` renderer (requires Node.js 20+) |

Ordinary writing and research tasks need no extra dependencies. Node.js 20+ is only needed when you render an HTML page with `am.mjs`.

## Installation & Sync

Clone or copy this repository into your agent's skills directory as `ai-writing` so that `ai-writing/SKILL.md` and `references/` sit at the top of that folder:

| Client | Project directory | User directory |
|---|---|---|
| Codex, Antigravity, and other `~/.agents/skills/` clients | `.agents/skills/ai-writing/` | `~/.agents/skills/ai-writing/` |
| Claude Code | `.claude/skills/ai-writing/` | `~/.claude/skills/ai-writing/` |

Bash (for `~/.agents/skills/ai-writing`):

```sh
git clone https://github.com/1105623876/awesome-ai-writing-skills.git ~/.agents/skills/ai-writing
```

Windows PowerShell:

```powershell
git clone https://github.com/1105623876/awesome-ai-writing-skills.git "$env:USERPROFILE/.agents/skills/ai-writing"
```

See the [OpenAI Skills docs](https://learn.chatgpt.com/docs/build-skills), [Claude Code Skills docs](https://code.claude.com/docs/en/skills), and the [Agent Skills specification](https://agentskills.io/specification) for client details. You can also try the repo without installing by pointing your assistant to `SKILL.md`.

**Syncing and checking local edits**: Keep a real copy in your skills directory rather than a symlink. Some clients skip symlinked skill folders during discovery. After editing this repo, run the check script and mirror your changes:

```sh
python3 scripts/check-repo.py
rsync -ai --delete --exclude=.git /path/to/awesome-ai-writing-skills/ ~/.agents/skills/ai-writing/
```

```powershell
robocopy D:\path\to\awesome-ai-writing-skills "$env:USERPROFILE\.agents\skills\ai-writing" /MIR /XD .git
```

## Usage Examples

Name `ai-writing` in your prompt and specify your audience, constraints, or output format:

```text
Use ai-writing to clarify this tool description in Strict STE. Preserve every condition and the difference between may, should, and must: ...
Use ai-writing to tighten this paper abstract to 200 words while keeping all numbers and LaTeX citations. Flag any claim that goes beyond the evidence: ...
Use ai-writing to review the argument flow in this introduction. Give prioritized comments and local examples instead of rewriting the whole section: ...
Use ai-writing with paper-well-know to explain Eq. 3 and separate what the paper states from added derivation steps.
Use ai-writing with paper-translate to translate this Methods section into natural Chinese only: ...
Use ai-writing to explain how these three modules interact and save the result as a single HTML page.
```

Ask explicitly if you want a before/after table, review scores, or a structured reading report.

## Everyday Chat Defaults (AGENTS.md / CLAUDE.md)

Skills trigger for specific writing and research tasks. To keep everyday chat responses clear and direct as well, add this snippet to [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) (for example, `~/.codex/AGENTS.md`) or [CLAUDE.md](https://code.claude.com/docs/en/memory) (for example, `~/.claude/CLAUDE.md`):

```text
Follow ai-writing plain-language habits when answering, explaining, drafting, or editing:
be concrete, keep logical flow, use natural phrasing, and keep facts and qualifiers accurate.
Answer the question first; explain mechanisms with examples when helpful; skip filler openers
and polite sign-offs. Keep terminology consistent.
Develop an argument with reasons and evidence before discussing limitations; do not interrupt
every paragraph with caveats. After the user corrects a direction or rules out an option,
write to the updated goal instead of repeating discarded options in titles or prose.
For English replies and technical explanations, default to STE-flavored style: <=20 words
per instruction, <=25 words per description, <=3-word noun clusters, <=6 sentences per
paragraph, active voice, and simple tenses without dictionary lock-in.
Accuracy comes first: never drop conditions or uncertainty (such as may/should/must) just to
shorten a sentence. Write articles, emails, and academic papers in their natural register.
Read the installed ai-writing/SKILL.md and relevant references when full rules are needed.
```

## Scope, Sources & License

- **Factual fidelity**: Polishing preserves facts, scope conditions, and claim strength. When a claim exceeds the evidence, or a word limit conflicts with required qualifiers, the skill flags the gap. It never invents data, citations, or experiments.
- **What "de-AI" means here**: Removing filler, repetition, and defensive phrasing. This skill does not promise to bypass AI detectors or secure paper acceptance, and it does not detect AI-generated text.
- **Provenance & license**: Original project material uses [MITNC-1.0](LICENSE). Section 2(c) covers independent users who use Claude Code for their own purposes. Versions previously released under MIT remain available under that grant. See [SOURCES.md](SOURCES.md) for upstream versions and changes, and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for the original licenses of PR #2, upstream references, and bundled dependencies.
