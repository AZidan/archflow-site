---
layout: guide
title: How to reduce AI code review cycles
heading: How to reduce AI code review cycles without dropping a reviewer
description: Most review round trips repeat a question the first round could have answered. Sort your reopened pull requests into three causes, then give each question an owner.
eyebrow: Guide
permalink: /blog/reduce-ai-code-review-cycles/
image: /assets/blog/reduce-ai-code-review-cycles.png
image_width: 1200
image_height: 630
published_on: 2027-01-05
---

The reviewer asks whether a setting survives a refresh. The author attaches a screenshot of the success message. The reviewer asks again. The author links a passing component test. On reload, the setting still disappears.

That is three rounds, and nobody was careless. Each reply answered a slightly different question from the one asked.

When review feels slow, the obvious move is to remove a reviewer. Before you do, ask what evidence would have ended that exchange in the first round. Usually the problem is not the number of reviewers. The questions were never written down, so nobody knew what counted as an answer.

## Three questions at the top of the pull request

Take a small feature. A user turns off weekly summaries in one workspace. They belong to two.

Agree the intended scope with the product owner, then write these at the top of the pull request.

| Perspective | Question | Evidence that answers it |
| --- | --- | --- |
| QA | Does the value survive a fresh read? | Save, discard local state, read again |
| Code review | Could two overlapping saves leave the older value in place? | Inspect write ordering, and test with delayed responses |
| Product | Does the change affect only the intended workspace? | Check both workspaces after the save |

Use a test account with distinct data in each workspace. Turn summaries off in A. Reload A. Switch to B.

If both are off, the persistence check passes and the product is wrong. That is the reason the three questions belong to three perspectives. One trace can answer all of them, but only if someone thought to switch workspaces.

Give each reviewer the revision, the fixture and the steps. If the trace never visits workspace B, say exactly that. "Please show B after the save" is a request an author can satisfy in one round.

## Sort your reopened pull requests

Take the last five that went back and forth, and put each round trip in one of three groups.

| Group | What it looks like | What to change |
| --- | --- | --- |
| Repeated question | The reviewer asked the same thing twice | State the evidence required up front |
| New defect | The reviewer found something real | Improve the tests. The review worked |
| Changed requirement | The answer exposed a product decision | Take it to the product owner |

Only the first group is waste. The second is the review doing its job, and removing a reviewer removes those findings too. The third was never a review problem.

Once you know the mix, you know which delay you are paying for.

## When nobody writes the table

The table depends on someone writing it for every pull request, and on reviewers reading it. With coding agents producing changes faster than people can review them, it is the first thing to slip. The findings are scattered across comment threads, so nobody can tell whether two comments describe one defect or two.

## In Archflow, each question has an owner

[Archflow]({{ site.baseurl }}/) is an open-source framework that gives the three perspectives above to separate reviewing agents and records what each one finds on the story itself.

Install it from the project root:

```bash
npx archflow@latest install
```

Here is how the same example runs in an onboarded project.

**The scope goes in the story.** During grooming, write the two-workspace rule as an acceptance criterion. In Claude Code, with `S7-20` as an example ID:

```text
/archflow:groom S7-20
```

**QA runs first.** Once the implementing roles finish, the QA engineer role tests the integrated change. If it fails, the failure goes back to implementation and QA runs again.

**Code review is a project setting.** In `.archflow/project-settings.yaml` you choose whether the code reviewer role runs on each story, on the whole release, or both. With story review switched on, it reads the story's diff after QA. That is the place for the overlapping-saves question, which a screenshot of the final state cannot answer.

**Acceptance runs last.** The PM reviewer role checks the release's acceptance criteria. It has a reason to open workspace B even though the reload test for A passed, because the criterion says so. Its verdict is recorded in `docs/acceptance-reports/`.

**Every finding lands in one list.** Each reviewer writes what it found into the story's issue list in the release file, with who found it and whether it blocks. The agent that lands a fix marks the issue fixed. Only a person can defer one.

## Read the issue trail before you ask for a rerun

```text
/archflow:issue S7-20
```

This lists that story's issues, open ones first. Three checks before you count anything:

1. If QA and acceptance both flagged workspace B, read both entries. They may be one defect recorded twice.
2. If you found something the reviewers missed, record it with the steps to reproduce it. Your finding goes in the same list.
3. After a fix, check which revision each piece of evidence was produced on. A browser trace taken before a change to the shared persistence layer says nothing about what happens after it.

Keep your required CI checks in place. Archflow's reviewers add to them and do not replace them.

## What this does not fix

Three reviews take longer than one. If your stories are small and your failures are rare, the sequence costs more than it returns, and you should run fewer reviews. The claim here is narrower. When a review exists, it should answer a question nobody else is answering, and its findings should be in one place.

## Sort the next five

For the next five reopened changes, sort the round trips into the three groups above. If most are repeated questions, fix the evidence and keep the reviewers. If most are real defects, the reviews are earning their time. If most are changed requirements, the delay starts in planning and no review setting will remove it.

[See how to record a review finding yourself]({{ site.baseurl }}/reference/commands/).

*Next: [how to measure AI coding productivity beyond speed]({{ site.baseurl }}/blog/measure-ai-coding-productivity/).*
