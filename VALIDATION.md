# Validation

Release 1.1.0, December 25, 2026.

## Reproducible checks

From the repository root, run `python tests/check_release.py` (Python 3.9+; no dependencies). This checks declared file structure, references, metadata and public packaging. It does not evaluate model judgment. The Codex skill-creator structural validator also passed during preparation.

## What was assessed

The release was prepared by applying the original skill to itself. It compared a single polished prompt, a portable skill and an automation harness, selecting the portable skill. The revision clarifies the difference between the user's direction (finish, improve, explore) and permission to execute, and makes the ambitious target change a concrete choice instead of adding scope.

The original fictional game, planning-tool, and engineering prompts were reviewed for preservation of baseline functionality, distinct alternatives, a falsifiable next milestone and explicit bounds. They are editorial examples, not blind independent agent evaluations or implemented product demos. The original v1.1.0 release contained concept illustrations. The current README uses real Beaververse gameplay captures instead; see [screenshot provenance](references/beaververse-comparison.md). These historical builds are not a controlled comparison of prompts, and the accompanying prompts are reconstructions. No claim is made that this skill improves model performance, that it activates automatically in every client, or that it yields a particular quantitative gain.

## December 25 example-generation pass

The published v1.1.0 skill text was supplied in a fresh Codex CLI session together with three briefs and a request for prompt pairs. The run was prompt-only, read-only and completed with three examples and a review checklist. A second fresh Codex CLI session critiqued the three outputs against five criteria (ambition, divergence, proof, fidelity, pasteability) and recommended removing anchoring, making human observations falsifiable, and accounting for background compute. The README adapts those outputs editorially, with the game example further grounded in the actual December 24 project brief and later runtime captures. This is a real exercise of the method, not a controlled comparison or evidence that these prompts improve implemented software.

## Suggested next evaluation

Use identical synthetic briefs with and without the skill in fresh sessions on the same model. Keep the evaluator blind to the condition. Grade whether each prompt preserves the existing state, identifies a meaningful constraint, proposes distinct directions, defines a testable milestone, and respects permission boundaries. Record execution separately, including tool calls, accepted deliverables, latency, cost and failures. See [review checklist](references/review-checklist.md) for additional cases. Publish negative results too.