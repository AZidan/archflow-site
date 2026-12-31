---
layout: guide
title: How to measure AI coding productivity beyond speed
heading: How to measure AI coding productivity when the slower workflow might be cheaper
description: An engineer told me Archflow took longer than Claude Code alone and produced better work. Here is how to measure that trade on your own team, with two clocks.
eyebrow: Field note
permalink: /blog/measure-ai-coding-productivity/
image: /assets/blog/measure-ai-coding-productivity.png
image_width: 1200
image_height: 630
published_on: 2027-01-05
---

An engineer who used Archflow told me that finishing a story took longer than it did with Claude Code alone. They also thought the result was much better.

Both halves are worth taking seriously. I have felt the first one myself. When I am watching a review run, I know exactly how long I have been waiting. I have no idea how many interruptions I will avoid next week.

That asymmetry is the measurement problem. The cost of a careful workflow arrives now, on one person's screen. The benefit arrives later, spread across other people, as things that did not happen. A stopwatch on the coding session will always favor the faster tool.

I don't have a controlled study to offer. What follows is how I would measure the trade on a real team, and what Archflow's records can and cannot tell you.

## Run two clocks

**Elapsed time** runs from the moment a story is picked up to the moment it is accepted, including every queue. This is what the customer experiences.

**Active time** adds up the minutes people actually spent. An engineer pairing with QA for half an hour is 60 person-minutes. A model running for ten minutes while both of them do something else adds nothing to active time, though it adds to elapsed time and to the bill.

Most arguments about AI productivity are two people quoting different clocks.

## Set up a fair comparison

- **Pair the stories before you assign workflows.** Match them by system, number of dependencies and expected difficulty. Choosing afterwards lets you pick the pairs that prove your point.
- **Rotate people.** Otherwise you are measuring the engineer.
- **Hold review and release standards constant.**
- **Write down any change of model or tooling** during the trial.
- **Keep failures in the totals.** Count the effort spent on blocked and abandoned stories in each group. If you divide only the successful stories' effort by the number of successes, expensive failures vanish from the result.

## A worked example

This pair is hypothetical, in active person-minutes. It shows the arithmetic and is not a result.

| Work | Usual workflow | With extra review |
| --- | ---: | ---: |
| Planning and implementation | 40 | 85 |
| Human review | 25 | 10 |
| QA and retesting | 50 | 20 |
| Corrections | 45 | 10 |
| Total | 160 | 125 |

The second story cost 45 more minutes up front and saved 80 afterwards, a net saving of 35 person-minutes.

Now look at what the table leaves out. If the second story sat overnight in a queue, it reached the customer later even though it cost less. Neither column says what happened after release. And one pair proves nothing. With a small sample, show every pair and do not report an average.

For both groups, also log model spend, the result of the first QA pass, how many times the story came back, and defects found over the same follow-up period.

## What Archflow's records can tell you

[Archflow]({{ site.baseurl }}/) is an open-source framework that adds planning and review steps to your coding agent and keeps their output as files in the repository. Those files help explain where the time in the second column went.

Each story in a release file carries an issue list. Every reviewing role writes its findings there, with who found it and whether it blocks. In Claude Code, with `S9-02` as an example ID:

```text
/archflow:issue S9-02
```

For a finished release, open the archived release file under `.archflow/releases/` and the story's report in `docs/acceptance-reports/`.

For each finding, work out which of three things happened. The team changed the implementation, changed the requirement, or accepted a limitation. They are different outcomes and should not be added together.

Here is the kind of thing this surfaces. A reopened story spent an hour waiting for the answer to a product question. A faster test suite would not have recovered that hour. Asking the question during grooming might have.

## What they cannot tell you

Keep the spreadsheet. The issue list does not record how long an engineer spent reading a diff. It cannot say what the same story would have cost without Archflow. And it counts entries, not incidents. Two reviewers can record the same defect under two IDs, so check for duplicates before you quote a number.

No tool I know of measures the defect that never happened. You can only compare groups.

## Decide in advance what would change your mind

Before the trial, write down how much extra elapsed time you would accept in exchange for fewer returns. Then report, for each group:

- Median elapsed time to acceptance
- Total active time per accepted story
- Model cost
- Unfinished work
- Defects that escaped to production

My own rule is this. I keep a review step where the team can point to a recurring kind of failure it catches at a cost we would pay again. I revisit it where the evidence shows the same work being done twice. On anything headed for production, I want to know which other check would catch the defect before I take one away.

## Try it on one story

You do not need a quarter-long pilot. Install Archflow in a development copy of a repository:

```bash
npx archflow@latest install
```

Pick one pair of comparable stories, run both clocks, and look at the corrections row. [The review sequence is described here]({{ site.baseurl }}/reference/workflow/), so you can choose one stage to measure first.

If the usual workflow wins on both clocks with no more defects, you have a clear answer, and I would rather you had it than my opinion.

*Next: [how to reduce AI code review cycles]({{ site.baseurl }}/blog/reduce-ai-code-review-cycles/).*
