---
layout: guide
title: How to onboard an AI coding agent to a large codebase
heading: How to onboard an AI coding agent to a large codebase
description: Trace one customer action by hand and keep the map. Then let Archflow reconstruct a project-wide baseline and check it against the path you already know.
eyebrow: Guide
permalink: /blog/onboard-ai-large-codebase/
image: /assets/blog/onboard-ai-large-codebase.png
image_width: 1200
image_height: 630
published_on: 2027-01-05
---

A repository summary can name every service correctly and still send you to the wrong file to fix a bug.

That is the trap with asking a coding agent to "explain this codebase". You get an accurate table of contents. What you needed was the route one request takes through it, and where that route breaks.

So start with a customer action. A document uploads successfully. A worker processes it later. The customer comes back and sees a spinner forever. Which piece of code has enough information to stop the spinner?

## Trace one path and keep the evidence

Before you involve an agent, ask a maintainer to write down three things they know to be true about the upload path. Put the note aside. It is your answer key.

In a clean development checkout, run one existing integration test for uploads and note whether it passes. Then give your coding agent a read-only brief:

> Follow one upload from the registered endpoint, through the queue, to the status the customer sees on a return visit. For each step, cite the code that produces the data, the code that consumes it, the value that is persisted and a test that covers it. Mark every connection you inferred and did not read. List anything that lives outside this repository.

The last two sentences matter most. An agent will happily connect a producer to a consumer because their names match. Making it label inferences shows you where to look yourself.

Check three things by hand:

1. **The route registration and the worker's startup code.** A class with the right name may belong to a service that was retired two years ago.
2. **The write that marks processing complete.** Find the exact status values.
3. **The condition that stops polling in the browser.** Compare it with the values from step 2.

Record the result as a table. These rows are illustrative.

| Step | Evidence to save | Question for the owner |
| --- | --- | --- |
| Upload to queue | Handler and enqueue call | Can a submission be retried? |
| Worker to database | Final status write | Which failures are terminal? |
| API to browser | Response mapping and poll condition | Does the UI handle every status? |

Compare it with the maintainer's note. Fix what the agent got wrong, then commit the map next to the code along with the command that exercises the path.

For one bug in one flow, stop here. You have what you need, and setting up anything more would be overhead.

## How long before the map is out of date?

The map you just made covers one path. Tomorrow someone needs the billing path, and they start from zero. Next month the worker changes and nobody updates your table. A map that lives in a chat transcript is gone when the session closes.

The work that repeats is the discovery. That is the part worth doing once and keeping.

## Let Archflow reconstruct a baseline, then review it

[Archflow]({{ site.baseurl }}/) is an open-source framework for spec-driven development with AI coding agents. Its onboarding reads an existing repository and proposes a set of project files: what the product does, what has shipped, what the API looks like and what is missing.

Work in a development copy on its own branch, and look at the installer's plan before it writes anything:

```bash
git switch -c evaluate-archflow
npx archflow@latest install --dry-run
npx archflow@latest install
```

The installer adds a host adapter, an Archflow block in `AGENTS.md` and a Git pre-push guard. It does not touch your application code. The [installation page]({{ site.baseurl }}/reference/installation/) lists every file.

Open your coding agent at the repository root and run the onboarding command. In Claude Code:

```text
/archflow:onboard
```

It works in three parts.

**You answer about five questions.** It detects your stack and project type, then asks where existing context lives: Jira, Notion, Linear, GitHub, or nowhere. Tell it which apps actually ship and which directory is an old demo.

**The analysis runs without you.** Up to nine specialized agents work in layers. The first layer audits the codebase and extracts routes, endpoints and design tokens from the code as it is. Later layers build the product context, the API contract and the plan from that output. Progress is saved, so an interrupted run resumes.

**You review the synthesis.** Stories whose code already exists are placed in a completed release. Work in progress lands in the active release. You also get a gap report listing what the audit could not find, such as a missing contract or untested areas.

Nothing is written until you approve it.

## Review the output against the path you already traced

This is why you did the manual trace first. You now have an answer key for one slice of the system.

- Open `.archflow/project-context.md`. Does it put the final status write in the worker?
- Open the proposed `docs/api-contract.md`. Compare its list of upload statuses with the values the worker actually writes.
- Read the roadmap and the completed release. A route behind a disabled feature flag is weak evidence that a feature shipped. Correct it.
- Read the gap report twice. It usually reorders your priorities.

Code can show what the system does. It cannot always show why. Where the rationale matters, add it yourself before you accept the files.

If the audit missed the browser's polling condition, correct the map and capture the missing status handling as a story. Then commit the approved files.

## Ask a session that has never seen the code

Open a fresh session, with no history. Ask where a new "waiting for review" status would need to be handled.

A good answer names the worker's write, the response mapping and the browser's poll condition. If it misses one, the map still needs work, whichever method produced it.

Run the same question against your hand-made table. If the table answers it and you only ever touch uploads, keep the table. If three more teams are about to ask the same kind of question about other paths, the baseline has paid for its review.

[Walk through the full onboarding sequence]({{ site.baseurl }}/guides/existing-codebase/).

*Next: [moving an unfinished feature from Claude Code to Codex]({{ site.baseurl }}/blog/claude-code-to-codex/).*
