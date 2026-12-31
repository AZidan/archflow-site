---
layout: guide
title: How to make Claude Code follow your design system
heading: How to make Claude Code follow your existing design system
description: "Give Claude Code tokens, a working component and a failure state to copy. Then compare a design system recovered from your code once and reused."
eyebrow: Guide
permalink: /blog/claude-code-design-system/
image: /assets/blog/claude-code-design-system.png
image_width: 1200
image_height: 630
published_on: 2026-12-01
video_key: "design"
video_duration: "PT1M27S"
video_name: "A story waiting on design gets its screens from the project design system in Archflow Studio"
---

The quickest way to spot a generated page inside an established app is to interact with it. Change the default item in a list and watch. Does the badge move at once, or wait for the server? If the request fails, does the old badge come back?

A screenshot answers none of that. Neither does a list of color tokens. To get Claude Code to follow a design system, give it three things: the tokens, a working component to copy, and the behavior you expect when something goes wrong.

## Two references, a few rules, one story

Say you are adding a saved addresses page to an account area.

**Pick two existing screens and give each one job.** Account settings owns the page shell. Saved payment methods already has a list with a default item and a row menu. Naming the job stops the agent from importing a payment warning along with the list pattern.

**Map design values to code.** If the approved frame lives in Figma, find the selected row's fill variable and match it to the token the running app uses. An agent with no access to the design file needs that mapping written down. A link is not enough.

**Make the agent find the components before it edits.** Ask it to list the files it plans to reuse, and check the imports yourself.

**Put the stable rules in `CLAUDE.md`.** Replace these names with your own.

```markdown
## Account screens
- Use SettingsShell for every account route.
- Reuse SelectableRow for lists with one default item.
- Selected rows use var(--surface-selected) from styles/theme.css.
- Keep keyboard focus order and dark theme support.
- Ask before changing a shared token or component.
```

**Keep the one-off behavior in the prompt for this story.**

> Build saved addresses inside the account shell. Copy the default badge behavior from the payment methods list. Simulate a failed update and show that the original address stays selected. Do not change shared components.

Then test what a screenshot hides:

- A two-line address on a narrow screen.
- Tab into the row menu, close it, and check where focus lands.
- Change the default with the request forced to fail.
- Read the diff for a second copy of the row component or a hardcoded color.

This works. For one screen it is all you need.

## What happens when the next contributor joins?

Three things repeat as the product grows.

You rediscover the reference screens for every new surface. Each new contributor has to learn which conventions are current and which belong to the redesign nobody finished. And `CLAUDE.md` grows until the account rules sit next to forty other sections, all loaded into every session whether they apply or not.

None of this is a Claude Code problem. It is a record-keeping problem. The conventions exist in your code. Nobody has written them down in one place that every task reads.

## Recover the conventions once with Archflow

[Archflow]({{ site.baseurl }}/) is an open-source framework that writes your project's conventions into files that every coding agent session reads. When you onboard an existing repository, part of the analysis extracts your design system from the code as it is.

Install it from the project root, then run onboarding inside Claude Code:

```bash
npx archflow@latest install
```

```text
/archflow:onboard
```

Onboarding proposes three design files, among others:

| File | Recovered from | Check it against |
| --- | --- | --- |
| `design-artifacts/theme.yaml` | Colors, spacing and typography in your code | The selected-row token you mapped by hand |
| `design-artifacts/styled-dsl.yaml` | Component patterns | The row component you chose as a reference |
| `design-artifacts/user-flows.md` | Navigation and routing | The route you actually clicked through |

Review them before you approve. The extraction reads what exists, and an old demo directory can hold a handsome design system that no customer ever sees. Correct stale patterns now. Whatever you approve is what later work follows.

From then on, every Archflow agent that touches UI is told to read the project's design system before it produces anything. You stop pasting the references into each prompt.

## Design one story against it

Put the page-specific behavior where it belongs, in the story's acceptance criteria. For saved addresses that means the two component references and the failed-update rule.

If the story is in the active release and needs design, run the design command with its ID. `S4-07` here is an example.

```text
/archflow:design S4-07
```

The ID matters. With no argument the command shows the project's current design system. With a story ID it sends the story and its criteria to the UX designer role, which writes its proposal under `design-artifacts/S4-07/`.

<figure>
  <video controls playsinline preload="none" width="1920" height="1200" data-proof-video="design"
         poster="{{ site.baseurl }}/assets/video/proof-design-poster.jpg"
         aria-label="A story waiting on design in Archflow Studio. The agent draws its screens from the project's design system and a person accepts them.">
    <source src="{{ site.baseurl }}/assets/video/proof-design.mp4" type="video/mp4">
  </video>
  <figcaption>A recorded run in Archflow Studio, 1:27. A story waiting on design gets its screens from the project&rsquo;s own design system, and a person accepts them. The demo project is a booking product, so the story and its ID differ from the example here.</figcaption>
</figure>

Two things to know. In quick mode, story design gates are recorded without blocking, so the command tells you the step is not required and offers to run a design pass anyway. And a static proposal shows endpoints, not motion. If you only see the success state, choose "Request changes" and ask for the failed update before you accept.

After you accept, the approved design informs the build, and the QA and code review roles check the result against the design system. You still need a running preview to judge how the interaction feels.

## Build the second screen

The first screen tells you whether an approach can work. The second tells you how much effort it takes to repeat.

Ask a different contributor to build a second screen, a saved pickup locations list, without forwarding your first conversation. Count how many conventions you have to explain again.

If the answer is none because your `CLAUDE.md` rules carried them, you do not need more tooling. If you find yourself re-sending the same references, that is the cost [reviewing a recovered design system once]({{ site.baseurl }}/guides/existing-codebase/) is meant to remove.

*Next: [a designer's first pull request]({{ site.baseurl }}/blog/designer-pull-request/).*
