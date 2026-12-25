# Delusional Prompting

**Be unreasonable about the outcome, not about the evidence.**

An Agent Skill for Codex, Claude Code and other assistants that asks what a **100× or even 1,000× better outcome** would look like, then challenges the AI to find a way there. It is not about claiming a thousandfold improvement. It is about giving the model permission to imagine one and asking it to prove what it can.

**Like it? [Give it a star](https://github.com/FelixKruger/delusional-prompting/stargazers) and share it.** Copy this line to send to a friend:

```text
Delusional Prompting: an AI skill for turning 100x ambitions into things you can actually build. https://github.com/FelixKruger/delusional-prompting
```

[Install](#get-started) · [Examples](#what-a-better-prompt-changes) · [Skill](SKILL.md) · [Evidence](VALIDATION.md)

**Try it in 60 seconds:** copy [SKILL.md](SKILL.md) into your AI chat and ask: "Push my current project 100× or 1,000× beyond what I have imagined. What would you build if the obvious constraints weren't the only answer? Write the next build prompt, don't execute it." Or use `$delusional-prompting` in Codex after installing. Expect a concrete stretch goal, alternative visions and a way to test the best one, not a feature list.

## What a better prompt changes

**01 / From Beaververse to Nearly**

Two real builds of the same evolving browser game: an early woodland lodge and the later town of Nearly.

| November 4, 2026 · first playable prototype | December 25, 2026 · Nearly, local build |
| :---: | :---: |
| ![Early Beaververse: a simple low-poly beaver on a paved path between the lodge and stream](assets/beaververse-before.jpg) | ![Nearly: a beaver at the pond beneath a towering illuminated tree, waterfalls and a timber village](assets/nearly-town.jpg) |

**Before: a conventional prompt**

> Take Beaververse to the next level. Develop the woodland settlement into a beautiful village with distinctive architecture, flowing water, interesting terrain and a stronger sense of scale. Give players more to discover and build together. Preserve what works and test the improvements in the running game.

**After: delusional prompting**

> What would we build if we wanted to surpass the most imaginative game studios on Earth? I want this world to be 1,000× more extraordinary than it is today. Forget what a browser game is supposed to be. Invent a new kind of place that people and their AIs can inhabit and create together.
>
> Play what exists. What could only happen in a world of beavers? What could make someone stop in disbelief, call a friend over and discover something they never imagined a game could do? What would be possible if the rules of scale, space, time or collaboration were yours to reinvent?
>
> Develop five radically different visions, each enabling something the other four cannot. At least one should overturn an assumption about what a game world even is. Think in impossible architecture, playful physics and creations that become someone else's adventure. Challenge your own favorite; don't settle for nicer graphics or ten new quests.
>
> Work like an exceptional creative director and concept-art team. Use ImageGen 2 if available to storyboard arrival, movement, discovery and the reveal. Translate the strongest vision into the actual procedural 3D world, not a slideshow. Search for the surprising mechanic that makes the impossible feel real.
>
> Build and play it in a separate preview. Compare against the old experience, including solo play, two players and phone controls. Show a new interaction working alone, then how another real contribution makes something newly possible. Ask a fresh reviewer what confused them or would make them want to try it; if no second participant is available, mark that test unverified. Fix or abandon weak ideas. Keep the existing world intact. Three substantial cycles within the authorized budget. Bring back actual gameplay, the failures and the next extraordinary question.

![Actual Nearly gameplay: a beaver rides a wooden water flume past warmly lit buildings and the valley at twilight](assets/nearly-flume.jpg)

**Where the ambition actually went:** the team explored a world nested inside its own giant tree. A beaver can look down at the miniature valley, then find itself as a giant towering over the same mountains. The later local prototype even plays with the idea of landing in your own enormous paw.

| The valley in its own tree | Catch yourself |
| :---: | :---: |
| ![Actual game capture: two beavers look into a miniature valley in a nest](assets/nearly-nest.jpg) | ![Actual game capture: small beaver held in the palm of a giant version of itself](assets/nearly-giant.jpg) |

These are real game captures, not generated concept art. Both example prompts are new reconstructions informed by the project's history; the later direction is based on the actual December 24 T3 Code prompt and follow-up work. The November capture predates the skill, and the world had already evolved considerably before that prompt. This is a real project story, **not an isolated test of the skill's effect**. [Screenshot provenance](references/beaververse-comparison.md) · [Beaververse source](https://github.com/FelixKruger/beaververse) · [Play Nearly](https://nearly.palm-oxygen.workers.dev)

**02 / A personal planning tool** (fictional example)

**Before:**

> Improve my planning app so people can break long-term goals into manageable steps, prioritize them, and see their progress. Build on the existing task list and test it with a realistic life decision.

**After:**

> What would make this 100× more useful to someone standing at a crossroads in their life? Imagine opening the app with a question you've been avoiding for three years and leaving having discovered something about your actual life that changes what you choose tomorrow.
>
> Invent three fundamentally different mechanisms before considering this challenger: what if a planning app let you try on an entirely different future before committing to it? What would remove the need for task lists altogether? A dialogue between possible future selves, eliminating commitments, and borrowing a day from a possible life are starting points, not requirements.
>
> Choose the strongest idea by comparing it against the ordinary planning workflow. For someone considering a move, could they experience an ordinary Tuesday in that place before deciding? What would that teach them that another list never could? Build one complete path from uncertainty through a low-cost, voluntary real-world experiment to evidence and a freely chosen next action. Give people the option not to act. Two iterations; no new spend. Before a consenting person tries it, record a consequential assumption, what they expect to observe, and what would change their mind. Afterwards compare what they discovered and their resulting decision with the original task-list workflow. If no human is available, label the walkthrough synthetic. Don't claim life changes that haven't happened.

**03 / An engineering ambition** (fictional example)

**Before:**

> Profile our twelve-minute test suite, identify the bottlenecks, and optimize it with parallel execution, caching or selective runs. Benchmark it against the original and preserve failure detection.

**After:**

> Imagine discovering a bug almost as quickly as you make it. Aim for 100× faster trustworthy feedback: from twelve minutes to roughly seven seconds. Could a specific class of edits get 1,000× faster, to 720 milliseconds? Treat these as challenges, not promises. What work can disappear entirely? What could already be finished before I save?
>
> Establish the real baseline and compare architectural alternatives: persistent warm execution, dependency-aware selection, incremental computation, deterministic replay, and the simplest parallel version. Choose the most promising design; test it on a representative class of changes in a reversible branch. Declare the change class, sample size and acceptance thresholds first. Compare identical edits on identical hardware, cold and warm, using held-out seeded failures. Measure save-to-correct-diagnosis time and account for background work separately. Report median and p95 time to correct diagnosis, misses, false alarms, and resource costs. The fast path must detect every baseline-caught failure in its declared scope; keep the full suite authoritative for overall correctness. Two cycles, no new infrastructure spend. Stop at acceptance or the cycle limit and report the fastest verified result and remaining bottlenecks.

Neither fictional example represents an implemented or measured result. The skill was exercised on these briefs in a standalone Codex prompt-generation run; see [validation](VALIDATION.md).

## Get started

This is a Markdown-first [Agent Skill](https://agentskills.io/specification), not an application. No dependencies, API keys, or background services are required to *write a prompt*.

No installation needed to try it: open [SKILL.md](SKILL.md), copy it into any AI chat, and add your project brief. For repeat use, download the [current source ZIP](https://github.com/FelixKruger/delusional-prompting/archive/refs/heads/main.zip) or clone the repo and name the folder `delusional-prompting`. Inspect the files before installing.

- **Codex:** copy the folder to a supported user or project skills directory, such as `~/.agents/skills/delusional-prompting` (see [Codex skills docs](https://developers.openai.com/codex/skills/)). Invoke with `$delusional-prompting`.
- **Claude Code:** copy the folder into `~/.claude/skills/delusional-prompting` or your project's `.claude/skills/` ([Claude Code skills docs](https://code.claude.com/docs/en/skills)). Invoke with `/delusional-prompting`.
- **Other assistants:** load or attach [SKILL.md](SKILL.md) and the applicable reference. Ask the assistant to use the method; no special command is required. T3 Code users can use the skill through a compatible underlying agent.

Do not overwrite a customized installation without comparing it first. Exact discovery and invocation depend on the installed client/version.

### Try it

> Use delusional-prompting on my existing project. Think 100× or 1,000× bigger than the obvious next step. What would make the current approach obsolete? What have I not even thought to ask? Explore wildly different possibilities, then write a prompt that pushes the strongest idea toward reality. Recover what already works, set a real test, and keep the bigger vision alive. Write the prompt only; do not execute it.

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

This skill is independently authored. The point is to use extreme ambition to uncover a fundamentally better direction, particularly in creative work and projects that already exist. A 100× target is a question, not a marketing statistic. See the [research notes](references/research.md) for what each source supports and its limitations. The original social post and video were discovered through indexed material; direct retrieval was unavailable during the initial source check.

## License

MIT for the skill and its documentation. Game captures illustrate their respective project, not a grant of rights to game assets.

Have a result worth sharing? Open an issue with your original brief, ordinary prompt, delusional prompt, model/version, what you actually built, and a screenshot or measurement. Include unexpected failures, costs and what remained untested. Redact private data. A useful negative example is as interesting as a win.
