# Delusional Prompting

**Be unreasonable about the outcome, not about the evidence.**

A portable Agent Skill for people who want AI to aim well beyond the obvious next step, without turning a bold vision into a sprawling rewrite, an endless agent loop, or a confident claim that nothing actually proves.

It works by combining five moves: recover reality, reframe the ambition, diverge, choose one extraordinary slice, and verify it.

[Install](#get-started) · [Examples](#what-a-better-prompt-changes) · [Read the skill](SKILL.md) · [Evidence and limitations](VALIDATION.md)

| Instead of | Try this |
|---|---|
| "Make this app way better." | What outcome would make the old experience feel obsolete? Compare three mechanisms and test the strongest one. |
| "Build the most epic game ever." | Design one unforgettable playable moment; storyboard it, then prove it works in the actual game. |
| "Keep working until it's perfect." | Define a meaningful finish, evidence and a bounded iteration loop. |

## What a better prompt changes

**01 / A game worth exploring**

![Two island concept illustrations: a plain low-poly landscape and a luminous world of ancient ruins](assets/island.jpg)

Before: "Make the island look epic."

After: "Make the island remember what the player discovers. Use the existing light mechanic to reveal a route that changes how they understand the world. Prove the route works from a fresh start, not just in a trailer."

[Read the full prompt and acceptance criteria](references/worked-example.md).

**02 / A tool worth coming back to**

![Two planning interface concepts: generic task cards and a spatial map with a visible path](assets/product.jpg)

Before: "Improve the dashboard design."

After: "Make it possible to open the tool after a week away and immediately know what matters, why, and what to do next. Compare the dashboard against a spatial map and a single-step view. Preserve existing data; test whether a newcomer can resume without instructions."

Both images are original AI-generated concept illustrations made for this README, not screenshots of implemented software or controlled comparisons of model performance. The prompts are examples, not evidence that the pictured outcomes were built.

**03 / An engineering ambition**

Before: "Make our tests faster."

After: "Could a 12-minute test suite return the same useful feedback in under 60 seconds? Establish a repeatable baseline, then compare eliminating redundant work, parallel execution, and a smaller dependency boundary. Preserve the checks for every existing failure mode. Benchmark the same suite before and after; report the real limit if 60 seconds is unattainable."

This is a fictional example, not a measured speedup.

## Get started

This is a Markdown-first [Agent Skill](https://agentskills.io/specification), not an application. No dependencies, API keys, or background services are required to *write a prompt*.

Download or clone this repository as a folder named `delusional-prompting`. Inspect the files before installing.

- **Codex:** copy the folder to a supported user or project skills directory, such as `~/.agents/skills/delusional-prompting` (see [Codex skills docs](https://developers.openai.com/codex/skills/)). Invoke with `$delusional-prompting`.
- **Claude Code:** copy the folder into `~/.claude/skills/delusional-prompting` or your project's `.claude/skills/` ([Claude Code skills docs](https://code.claude.com/docs/en/skills)). Invoke with `/delusional-prompting`.
- **Other assistants:** load or attach [SKILL.md](SKILL.md) and the applicable reference. Ask the assistant to use the method; no special command is required. T3 Code users can use the skill through a compatible underlying agent.

Do not overwrite a customized installation without comparing it first. Exact discovery and invocation depend on the installed client/version.

### Try it

> Use delusional-prompting. My prototype already works, but the experience is too ordinary. Discover what would make it genuinely memorable. Recover the current state, challenge the obvious direction, and write a paste-ready prompt for the next iteration. Do not execute it.

Or: "Use delusional-prompting to help finish the existing milestone. Keep what's working and define a test that would prove it's done."

[See a complete worked example](references/worked-example.md).

## What's inside

- [Skill](SKILL.md): the core method and permission boundaries.
- [Domain playbook](references/domain-playbook.md): product, games, audiovisual, infrastructure, evidence, and business.
- [Research and provenance](references/research.md): where the ingredients came from and what the evidence does not establish.
- [Review checklist](references/review-checklist.md): criteria and manual regression cases.
- [Release validation](VALIDATION.md): reproducible structural checks and recorded limitations.

This is a synthesis of practitioner ideas on ambitious prompting, deliberate questioning, varied generation, and evidence-driven agent harnesses. It is not a scientifically validated prompt optimization technique or a guarantee of higher-quality output. The name describes creative ambition, not factual delusion.

## Where the idea comes from

[Lauren Tan's original post](https://x.com/poteto/status/2126754224843473374) and [Theo's discussion](https://www.youtube.com/watch?v=DkNUoPbqdQ4) helped popularize the idea of asking agents for much more ambitious outcomes. [Dan McAteer's Be Delusional skill](https://www.attentionheads.ai/p/be-delusional) focuses on measurable gains and hard invariants. [Ruben Hassid's workflow](https://ruben.substack.com/p/skydive) starts with recurring human frustrations and explores ambitious goals. Read these alongside [Anthropic's work on long-running agent harnesses](https://www.anthropic.com/research/harness-design-long-running-apps) and [Verbalized Sampling](https://proceedings.mlr.press/v306/zhang26hy.html).

This skill is independently authored. Its emphasis is not merely turning a dial from 10x to 100x: it helps you find the right axis of ambition, particularly in creative work and projects that already exist. See the [research notes](references/research.md) for what each source supports and its limitations. The original social post and video were discovered through indexed material; direct retrieval was unavailable during the initial source check.

## License

MIT. Contributions are welcome, especially concrete before/after examples that test the method against a simpler baseline.
