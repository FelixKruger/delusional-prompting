# Worked example: an existing exploration game

Fictional situation: A small island game already has walking, jumping, a dock and a light mechanic. The owner asks for something extraordinary, but wants a prompt, not execution.

A generic answer asks for more islands, quests, enemies, and dramatic graphics. A stronger answer notices the existing light mechanic may already support the most compelling experience: the player can change the world simply by understanding it.

## Example prompt

> What if this tiny island could produce 100× the sense of discovery of a game with a hundred times its land area? Imagine a world that makes someone question what a game can be. Do not start by adding land, quests or visual spectacle. Find an idea so surprising that the original island feels like a different category of experience.
>
> Start by recovering the working build, its light mechanic, existing art direction, controls and unresolved bugs. Do not restart the game or assume the current prototype is a mock. Ask: what could light reveal, alter or connect that a conventional quest marker cannot?
>
> Invent five radically different ways this island could work before considering these challengers: light could rewrite an actual navigable route, a familiar place might remember and respond to what a player learns, or the world might teach its rules entirely through its own physical changes. At least one idea must question the basic rules of the island rather than decorate them. Compare them on what only that mechanism makes possible. Storyboard the strongest and the most surprising alternative, if the available tools support it. Choose whichever best earns the ambition.
>
> Keep the dock and current controls. Build one short, complete discovery route in a reversible branch. Before implementing, define the expected player action, the consequence, and the simplest observable test. The route must work from a clean start without developer shortcuts, support recovery from a mistaken action, and preserve the original route. Inspect actual rendered gameplay; concept images are not evidence of playability.
>
> Run at most three meaningful iterations within the authorized time and compute budget. Compare the original route and the new route using the same scripted navigation checks. If a willing human playtester is separately available, observe whether they discover the new interaction without a hint; otherwise report that human experience remains untested. Keep the best tested slice and leave a brief handoff, or report a concrete blocker. Do not publish, download paid assets or change unrelated systems.

## Why this differs

The 100× stretch is a qualitative creative challenge, not a measured claim. It changes the architecture of discovery. The alternatives differ in mechanics, not merely aesthetics. The existing game survives. The verification can fail. The human experience is a hypothesis, not a testimonial.

If the actual user had only asked for ideas, end after the comparison. If they wanted execution, the explicit permission and available environment determine what may be built.
