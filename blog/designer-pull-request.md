---
layout: guide
title: A designer's first pull request with Claude Code
heading: How a designer can ship an interaction through engineering review
description: Fix one interaction in a preview, test interruption and reduced motion, and hand the engineer a pull request they can review without a meeting.
eyebrow: Guide
permalink: /blog/designer-pull-request/
image: /assets/blog/designer-pull-request.png
image_width: 1200
image_height: 630
published_on: 2027-01-05
---

A drawer can look perfect in a recording and feel wrong under your thumb. Open it and close it again before the animation finishes, and you will know.

If you are the designer who noticed, you already know which moment to test. What you have lacked is a way to make the fix yourself. With a development preview and a coding agent, you can put a working change in front of an engineer in place of a ticket that tries to describe a feeling.

## Make one interaction reviewable

**Set the boundary with an engineer.** Ask for a branch and an isolated preview with sample orders. Pick one interaction, here the order summary panel in checkout. Agree that the change stays inside its motion styles and component tests. Pricing, payment actions and the app's shared animation defaults are out of scope.

**Capture the before.** Record the current behavior on an order with one item and on a long one.

**Find a reference that already feels right.** Most apps have a disclosure panel somewhere that behaves well. Point the agent at it.

> Trace the reference panel's timing and its reduced-motion behavior. Apply the same pattern to the order summary. Keep its control, keyboard behavior and pricing logic unchanged. Show me the smallest possible diff. Stop if the change would affect another screen.

**Test the moments a recording misses.**

- Close the panel while it is still opening.
- Press Tab before the animation finishes.
- Change the order length while the panel is open.
- Repeat all three with reduced motion turned on.

Look for a clipped total, lost keyboard focus, or a button that announces "expanded" while its panel is closed.

**Open the pull request.** Attach the before and after recordings. List the states you actually checked, and ask the reviewer to look hardest at interrupted transitions.

When the fix is local and the reference is obvious, that is the whole job.

## The cost of the next handoff

Your brief lives in a prompt. The engineer sees a diff to some timing values and has to guess what "right" means. The interruption cases you tested are in your head and in a recording, so nothing stops the next change from breaking them. And when you fix the second panel, you explain the reference pattern all over again.

## A brief the designer and the engineer share

[Archflow]({{ site.baseurl }}/) is an open-source framework that keeps a story's acceptance criteria in the repository, so the person refining the motion and the person reviewing the code read the same expectations.

An engineer installs it from the project root and [onboards the repository]({{ site.baseurl }}/guides/existing-codebase/):

```bash
npx archflow@latest install
```

Onboarding recovers design tokens, component patterns and user flows from the code. Read those next to the live reference panel. A static inventory can record colors and spacing and still say nothing about motion, so expect to add the motion rules yourself.

**Write the behavior as criteria.** Groom the story for the order summary. In Claude Code, with `S8-04` as an example ID:

```text
/archflow:groom S8-04
```

Give it criteria a reviewer can check:

> After two rapid taps, the panel's final state matches the last tap, and the button's expanded state agrees with it.
> With reduced motion enabled, the content is available without animation.
> Timing follows the reference panel at the path given.

If you prefer a board to a terminal, [Archflow Studio]({{ site.baseurl }}/guides/studio/), which is in beta, shows the same story as a card with its criteria.

**Design it, if the story needs design.**

```text
/archflow:design S8-04
```

This sends the story and its criteria to the UX designer role and writes a proposal under `design-artifacts/S8-04/`. Review the states it shows. A static screen can illustrate where the panel starts and ends. Only a working preview shows what happens in between, so keep your own judgment for the preview.

**Run your interruption sequence on the build.** If the panel sticks, record it against the story:

```text
/archflow:issue S8-04 "Rapid second tap leaves the summary open while its button says collapsed"
```

Describe what actually happened. The finding now sits in the story's issue list next to anything the QA role found, and the story cannot be marked done while a blocking issue is open.

## What the reviewer needs from you

Whichever method you use, send the engineer three things:

1. A short recording of the fast second tap, with the expected final state written next to it.
2. The input method and browser you used.
3. The list of states you checked, and the ones you did not.

The split of responsibility is simple. You own the timing decision. The engineer checks that the implementation stays sound when someone interrupts it. Your team's usual approval process still applies, and Archflow does not change who can merge.

## A month from now

A month from now, someone else changes the checkout layout. Does the rapid double tap still work, and would anyone find out before a customer does?

If your pull request added a component test for the interrupted transition, yes, and you did that without any framework. If the only record is a recording in a closed pull request, the criteria in the story are what get the behavior checked the next time the panel is touched.

*Next: [how to make Claude Code follow your design system]({{ site.baseurl }}/blog/claude-code-design-system/).*
