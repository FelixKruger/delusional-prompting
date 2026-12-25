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

**01 / From Beaververse to Nearly**

Two real builds of the same evolving browser game: an early woodland lodge and the later town of Nearly.

| November 4, 2026 · first playable prototype | December 25, 2026 · Nearly, local build |
| :---: | :---: |
| ![Early Beaververse: a simple low-poly beaver on a paved path between the lodge and stream](assets/beaververse-before.jpg) | ![Nearly: a beaver at the pond beneath a towering illuminated tree, waterfalls and a timber village](assets/nearly-town.jpg) |

**A conventional prompt, reconstructed for illustration:**

> Build a charming playable 3D woodland gathering place. Let visitors walk around as beavers, meet by a campfire, cross the river and climb to a tree lodge. Use simple stylized models, warm colors and intuitive controls. Give the world a coherent look and make sure the multiplayer basics work.

**A delusional prompt, reconstructed for illustration:**

> What if a beaver town could feel like a place you'd dream about visiting, not a lobby with trees? Imagine an entire civilization built beneath a colossal tree the beavers have almost chewed through. The first minute should be unforgettable: ride a twisting water flume around the trunk, burst into the twilight above a lantern-lit settlement, then discover a pond where your tail creates ripples that launch other beavers. Make the character feel like an inhabitant, not a stand-in. Explore several ways to make the arrival and the first shared moment remarkable. Choose the strongest; build, play, observe, and refine until a fresh visitor can experience both without a walkthrough. Preserve movement, saves and reliable multiplayer; stop when the slice works end to end or the agreed budget is exhausted.

![Actual Nearly gameplay: a beaver rides a wooden water flume past warmly lit buildings and the valley at twilight](assets/nearly-flume.jpg)

These are real runtime screenshots, not generated concept art. The November capture predates the skill; the December capture is from a later local build, made with the project's browser play harness. The prompts are newly written approximations of the two approaches, not recovered historical transcripts. The project evolved through many iterations; this is a visual illustration of the ambition, **not an experiment isolating the effect of this skill**. [Screenshot provenance](references/beaververse-comparison.md) · [Beaververse source](https://github.com/FelixKruger/beaververse) · [Play Nearly](https://nearly.palm-oxygen.workers.dev)

**02 / A tool worth coming back to**

Before: "Improve the dashboard design."

After: "Make it possible to open the tool after a week away and immediately know what matters, why, and what to do next. Compare the dashboard against a spatial map and a single-step view. Preserve existing data; test whether a newcomer can resume without instructions."

This is a fictional example, not an implemented result.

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
