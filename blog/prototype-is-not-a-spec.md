---
layout: guide
title: Why a vibe-coded prototype is not a spec
heading: Your AI-generated prototype is still a handoff
description: One team replaced Figma with AI-generated HTML screens to help engineers move faster. Weeks later they were still finding gaps. Here is what a demo loses and what to hand over instead.
eyebrow: Perspective
permalink: /blog/prototype-is-not-a-spec/
image: /assets/blog/prototype-is-not-a-spec.png
image_width: 1200
image_height: 630
published_on: 2026-12-15
---

One team told me about a change they made while they were moving to AI tools. Their designers stopped handing over Figma files. They used Claude Code to build the screens as HTML and gave the engineers the HTML.

The reasoning was sound. The engineers would start from something that already ran in a browser, so they would build faster. They did, a little.

A few weeks in, the team was still finding gaps between the HTML they delivered and the story that finally shipped. The gaps came from two places. Some were design questions the model never considered when it generated the screens. The rest were design system rules that every screen in the repository followed and the HTML did not.

The same thing happens one step further along. A product manager or designer builds the whole feature in a side project over a weekend, and on Monday sends the engineering team a link.

"It's all there. It works. You just need to move it into the app."

I understand why this feels like the fastest possible handoff. The screen exists. You can click it. Nothing is left to interpret.

It is a mistake that comes from a good instinct. The demo did not remove the handoff. It replaced a story or a design file with a third format, and that format is harder to read than either.

## A prototype is a fine thing to build

None of this is an argument against prototypes. A side project is a good way to find out whether an idea is worth building, or to put something clickable in front of a stakeholder before anyone commits a sprint to it. Explore that way as much as you like.

The mistake is narrower. It is treating the prototype as the handoff, and assuming that because the feature runs, the requirements have been delivered.

## What the engineering agent actually receives

Think about what happens next. An engineer points a coding agent at the demo and asks it to build the same feature in the real repository.

The agent can rarely reuse the code as it is. The demo has its own framework choices, its own components, its own idea of where data comes from. The app has a design system, an API contract, an auth model and conventions the demo never saw.

So the agent does two jobs. First it reads the demo and works out what the feature is supposed to do. Then it builds that again in the way the repository expects.

The first job is requirements extraction. It is the step the demo was meant to make unnecessary. It is still there. It has moved from a person who was in the stakeholder meeting to an agent reading someone else's code.

## Where the extraction goes wrong

A demo contains three kinds of behavior, and nothing in the code marks which is which.

| In the demo | Example | What the agent has to guess |
| --- | --- | --- |
| Intended | Tomorrow's slots appear when today is full | That this is the feature |
| Accidental | The list is sorted by ID because that was the default | Whether the sort order is a requirement |
| Missing | No state for a failed request, because the mock never fails | That the state is needed at all |

A story says "sort by delivery time" or says nothing about sorting. A demo always sorts somehow. Every incidental choice looks like a decision.

The gaps are worse. Hardcoded sample data never returns an empty list, never times out and never belongs to a user without permission. The demo is silent about all of it, and silence in working software reads as "handled".

The design system is the last piece. A model generating screens outside the repository has none of its design conventions to work from. Its spacing, colors and components are plausible and its own. The engineer's agent then has to map each element back to a component the app already has, and decide which differences were meant. That is the second gap the team with the HTML screens kept running into.

Then there is the part the author knows and never wrote down. The exception they heard in the meeting is in the demo as one conditional among hundreds. Whether the agent notices it depends on whether it happens to open that file.

The result is a feature that looks like the demo and behaves differently at the edges. The PM sees it and says, reasonably, "but mine already did that".

## Why it feels smooth from the other side

From the author's chair, the demo is complete because they know which parts matter. They are reading it with the requirements in their head.

Nobody else has that. The engineer and the agent get the artifact without the intent. This is the same problem a vague ticket has, with one difference. A vague ticket looks vague, so people ask questions. A working demo looks finished, so nobody does.

## If the demo already exists

Don't throw it away. It is a good reference. It is a poor specification, so add the part it lacks before anyone starts building.

**The author lists the behaviors.** Not the screens. The rules. Fifteen minutes, in plain sentences.

**The agent extracts its own list from the demo, separately.**

> Read this prototype. List every user-visible behavior as a testable statement. For each one, say whether the code shows it was deliberate or whether it could be a default. List the states the prototype never reaches, such as empty, failed and unauthorized.

**Compare the two lists.** Anything on the author's list that the agent missed is what would have been lost in the rebuild. Anything on the agent's list that the author did not intend is an accident that would have become a requirement. The states neither list covers are your open questions.

That comparison is the real handoff. Give it a time-boxed pass of 30 to 60 minutes. It tells you how much the demo was hiding.

## The better option: build it where it will live

The side project exists because the real repository felt out of reach. It usually is not, with the right boundaries.

Ask an engineer for a branch, a preview environment and an agreed scope. Then make the change in the app itself. The coding agent now reads the real components, the real API responses and the real tests. Most of the translation work disappears, because the first version was written in the form the repository expects. An engineer still reviews it.

This is where I use [Archflow]({{ site.baseurl }}/), an open-source framework that keeps a project's conventions, API contract and stories as files in the repository. An engineer installs it once from the project root:

```bash
npx archflow@latest install
```

If the repository has never been set up with Archflow, the engineer then runs `/archflow:onboard` inside the coding agent and reviews what it recovers. That is where the app's design system and API contract get written down.

After that, a PM or designer starts from a story, in Claude Code:

```text
/archflow:feature Show tomorrow's slots when today is full
/archflow:groom S2-11
```

When the first command asks where the story goes, choose the backlog. It assigns an ID. `S2-11` is an example, so use the one you are given. Grooming asks for the acceptance criteria and does not invent them, so the author writes down the rules they would otherwise have left inside a demo. The agents that build the feature read the design system and the contract that were recovered from the app. The reviewer that accepts it checks those same criteria.

For screens, the equivalent of that team's HTML is a design made inside the project. The story has to be in the active release first, which `/archflow:feature S2-11` does, and it has to be marked as needing design. In quick mode that step is optional and the command offers it. Then:

```text
/archflow:design S2-11
```

This sends the story and its criteria to the UX designer role, which is told to read the project's design system first. Its proposal lands under `design-artifacts/S2-11/` for you to accept or send back. The screens start from the rules the repository follows, so there is no mapping step afterwards.

If a demo already exists, use it here. Attach it to the story as a reference and paste in the compared list as the criteria. The demo shows what was meant. The criteria say it.

If the prototype is itself turning into the product, and there is no separate app to move it into, that is a different situation. [Taking a prototype to production]({{ site.baseurl }}/guides/prototype-to-product/) covers it.

Archflow does not decide who may merge, and it does not make a non-engineer's change safe by itself. Keep your branch protection and your review.

## A test before the next demo

Next time someone on your team is about to build a feature in a side project, ask them one question first. If engineering rebuilt this from your demo alone, without talking to you, which behavior are you most afraid they would miss?

Whatever they answer is a requirement. Write it down, and you have started the story the demo was trying to replace.

*Next: [how a product manager can take a request to a pull request]({{ site.baseurl }}/blog/product-managers-contribute-code/).*
