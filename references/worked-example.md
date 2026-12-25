# Worked example: an existing exploration game

Fictional situation: A small island game already has walking, jumping, a dock and a light mechanic. The owner asks for something extraordinary, but wants a prompt, not execution.

A generic answer asks for more islands, quests, enemies, and dramatic graphics. A stronger answer notices the existing light mechanic may already support the most compelling experience: the player can change the world simply by understanding it.

## Example prompt

> Make this island feel like a place that remembers what the player discovers. Not a bigger map with more quests: a world that surprises the player with consequences of their own curiosity.
>
> Start by recovering the working build, its light mechanic, existing art direction, controls and unresolved bugs. Do not restart the game or assume the current prototype is a mock. Ask: what could light reveal, alter or connect that a conventional quest marker cannot?
>
> Consider three incompatible first slices: a hidden route activated by a new understanding of the existing mechanic, a world that gradually changes after the player returns to a familiar landmark, and a quieter design that removes instructions and communicates through environmental clues. Include a concept storyboard if the available tools support it. Choose the most promising slice after comparing feasibility, novelty and the player's experience.
>
> Keep the dock and current controls. Build one short, complete discovery route in a reversible branch. Before implementing, define the expected player action, the consequence, and the simplest observable test. The route must work from a clean start without developer shortcuts, support recovery from a mistaken action, and preserve the original route. Inspect actual rendered gameplay; concept images are not evidence of playability.
>
> Run at most three meaningful iterations within the authorized time and compute budget. Compare the original route and the new route using the same scripted navigation checks. If a willing human playtester is separately available, observe whether they discover the new interaction without a hint; otherwise report that human experience remains untested. Keep the best tested slice and leave a brief handoff, or report a concrete blocker. Do not publish, download paid assets or change unrelated systems.

## Why this differs

The stretch changes the architecture of discovery. The alternatives differ in mechanics, not merely aesthetics. The existing game survives. The verification can fail. The human experience is a hypothesis, not a testimonial.

If the actual user had only asked for ideas, end after the comparison. If they wanted execution, the explicit permission and available environment determine what may be built.
