---
layout: guide
title: "CLAUDE.md and AGENTS.md: moving a feature from Claude Code to Codex"
heading: How to continue a Claude Code feature in Codex without losing the decision
description: Share instructions through AGENTS.md, write a handoff note that survives the switch, then try the same handoff with project files both tools already read.
eyebrow: Guide
permalink: /blog/claude-code-to-codex/
image: /assets/blog/claude-code-to-codex.png
image_width: 1200
image_height: 630
published_on: 2026-12-08
---

A diff tells Codex that Claude Code added a retry button. It does not tell Codex why the team rejected automatic retry.

Picture a report that takes minutes to generate. The team decided that refreshing the page must resume checking the existing job, because starting a second job costs money. That decision was made in a Claude Code conversation. Close the conversation and it is gone, while the code that half-implements it stays.

Switching tools mid-feature involves three kinds of context. Standing instructions are the easy one. The state of the unfinished work is harder. The decisions already made are the kind that actually gets lost.

## Shared instructions and a handoff note

**Standing instructions.** Put the rules that apply to any coding agent in `AGENTS.md` at the repository root. Keep Claude-specific material in `CLAUDE.md`, and have it import the shared file instead of repeating it. [Claude Code supports imports](https://code.claude.com/docs/en/memory) with a line such as `@AGENTS.md`, and `/memory` shows what is loaded. [Codex reads `AGENTS.md`](https://developers.openai.com/codex/guides/agents-md/) from the project root down to the directory you start it in.

Start both tools from the same directory for your first try. Both vendors change this behavior, so check their pages, linked above, before you rely on the details.

**The state of the work.** Write a short note, commit it, and link it from the instructions. This is enough for the report example:

```text
Decision: refresh must reuse the existing job ID. Only an explicit
new request starts another job.
Done: the page shows progress for a running job.
Open: where may we persist the job ID across a refresh?
Check: start one report, refresh twice, count creation requests.
Expected: exactly one creation request.
```

Notice that the note includes the test. A decision without a way to check it turns into an opinion by the third handoff.

**The code.** Run `git status --short`. Commit the intended changes and the note, and push the branch if you are changing machines. A second checkout cannot see uncommitted edits. Keep credentials out of the note.

**The check.** Start Codex and ask it to state the unresolved decision before it edits anything. If it proposes local storage straight away, ask which approved decision allows that. If it cannot point to one, your note did its job.

For a single handoff between two tools you know well, this is enough.

## What survives when you close Claude Code?

The note is one more thing to write, and you write it at the end of a session when you least want to. Whether it contains the decision depends on whether you remembered the decision mattered. Skip it once and the next session reconstructs the reasoning from the diff, which is how the rejected auto-retry comes back.

The other limit is that the note is separate from the work. The reviewer never sees it. The criterion you wrote for the handoff is not the criterion anyone tests against.

## With Archflow, both tools read the same story

[Archflow]({{ site.baseurl }}/) is an open-source framework that works across Claude Code, Codex and the other coding agents it supports. It stores the plan, the stories and their acceptance criteria as files under `.archflow/` in your repository, and gives each supported coding agent its own commands over those same files.

Install it for both tools from the repository root:

```bash
npx archflow@latest install --host claude,codex
```

The [installation page]({{ site.baseurl }}/reference/installation/) lists what that writes.

In Claude Code, run `/archflow:onboard` if the project is new to Archflow, or `/archflow:status` if it is already set up. Find the report story, or create it, and groom it. `S3-09` is an example ID.

```text
/archflow:groom S3-09
```

Record the one-request rule as an acceptance criterion, and leave the storage question visibly open in the story. Then commit. Before you switch, open the story in the backlog or the active release file and read it. If the decision is not in that file, the second tool will not have it.

Now open Codex on the same revision. Archflow commands are spelled differently there. The dollar sign is part of the name, and you type it inside the Codex session, not in a shell.

```text
$archflow-status
```

Ask Codex to open the story by its ID and explain why the number of creation requests matters. Check the file it cites. Once the owner settles the storage question, have Codex run the refresh test.

## What carries over, and what does not

| Carries over | Does not |
| --- | --- |
| The story, its criteria and its open question | Private chat history |
| The API contract and design files | Each tool's own memory and hooks |
| Review findings recorded on the story | Uncommitted changes |

How the work is executed also differs between hosts. The plan is the part that stays the same. You still need the same branch, a working environment and access to the project.

With the manual method, you curate a handoff note. With Archflow, the criterion you wrote when planning is the same one the next implementer reads and the reviewer checks, so there is no separate note to forget.

## Close the session before the question is answered

Close the first session before the storage question is answered. Then answer it in the second tool.

If the second tool asks where the ID may be stored, the handoff worked. If it picks a place and starts writing code, the decision did not make the trip. Try that with your note, then with the story, [with the project file map open]({{ site.baseurl }}/reference/project-structure/).

*Next: [how to onboard an AI coding agent to a large codebase]({{ site.baseurl }}/blog/onboard-ai-large-codebase/).*
