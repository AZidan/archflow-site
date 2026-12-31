---
layout: guide
title: Catch missed acceptance criteria in AI-generated code
heading: How to catch the acceptance criteria your coding agent missed
description: "A three-record fixture exposes three ways a filtered export can be wrong while its tests pass. Run it yourself, or add an independent acceptance review."
eyebrow: Guide
permalink: /blog/ai-coding-acceptance-criteria/
image: /assets/blog/ai-coding-acceptance-criteria.png
image_width: 1200
image_height: 630
published_on: 2026-12-11
video_key: "acceptance"
video_duration: "PT1M20S"
video_name: "Tests pass and the Archflow acceptance reviewer rejects the story"
---

Your coding agent says: "Export implemented. Tests pass." You click Download and a CSV opens. Do you accept the story?

The customer asked for every matching record across every page. You have looked at page one.

"Tests pass" is true and beside the point. The agent wrote the code and the tests from the same reading of the requirement. If that reading was wrong, both are wrong together, and they agree with each other. Catching it takes a check that the obvious shortcut fails, run by someone who did not write the code.

## Build a fixture the shortcut fails

Set the page size to one. Insert three records in this order, sorted by ID.

| ID | Status |
| --- | --- |
| A | Open |
| B | Closed |
| C | Open |

Filter to Open. Stay on page one. Click export, then inspect the file that was downloaded. The right answer is A and C, once each.

Here is the assertion in Python. Give it the downloaded file, not the rows already in the browser.

```python
import csv
from collections import Counter

def check_export(path):
    with open(path, newline="", encoding="utf-8-sig") as stream:
        ids = [row["id"] for row in csv.DictReader(stream)]
    assert Counter(ids) == Counter(["A", "C"]), ids
```

Three records are enough to tell three failures apart:

| The file contains | What went wrong |
| --- | --- |
| A | The export used the visible page |
| A, B, C | The export ignored the filter |
| A, C, C | Paging duplicated a record |

The third case is why the assertion uses a counter. A set comparison would pass it.

Two rules make the check worth having. Ask a colleague, or a separate agent session, to run it against the candidate revision and attach the output to the ticket. And if the requirement never said what filters mean for export, stop and ask. A test can encode a wrong assumption with great precision.

On a small patch this takes minutes, and it is all you need.

## Who checks the code against the original promise?

The fixture lives in your head and in one ticket. Three things go wrong over a release.

The criterion and the test drift apart. Someone changes the assertion to make a build green, and "done" has been redefined without anyone deciding to. The independent run stops happening when the team is busy, which is when it matters. And at the end, nobody can say which check was meant to prove which claim.

## Put the criterion in an Archflow story

[Archflow]({{ site.baseurl }}/) is an open-source framework that separates building from accepting. One specialized agent implements a story, and a different one checks it against the criteria you approved. Those criteria travel with the story from planning to that review.

Install it from the project root:

```bash
npx archflow@latest install
```

In an [onboarded repository]({{ site.baseurl }}/guides/existing-codebase/), capture the export and detail it. In Claude Code, with `S5-12` as an example ID:

```text
/archflow:feature Export filtered records to CSV
/archflow:groom S5-12
```

During grooming, write the observable result as the criterion:

> With a page size of one and records A (Open), B (Closed) and C (Open), exporting the Open filter from page one downloads a file containing exactly A and C, once each.

Add the fixture, where the test lives and any setup command. Keep the expected result in the story even when an automated test exists. The story is the definition. The test is one way to check it.

Then the build runs in a fixed order. The implementing roles write the code. The QA engineer role tests the integrated change. After that, a separate role called the PM reviewer takes the acceptance criteria from the active release and checks each one. It can write and run end-to-end tests with whatever test tooling the project already has, and it records a verdict in `docs/acceptance-reports/S5-12-review.md`.

That reviewer did not write the code and does not start from the implementer's tests. It starts from the sentence you approved.

<figure>
  <video controls playsinline preload="none" width="1920" height="1200" data-proof-video="acceptance"
         poster="{{ site.baseurl }}/assets/video/proof-acceptance-poster.jpg"
         aria-label="A story in Archflow Studio whose tests pass. The acceptance reviewer rejects it and the blocking issues appear on the story card.">
    <source src="{{ site.baseurl }}/assets/video/proof-acceptance.mp4" type="video/mp4">
  </video>
  <figcaption>A recorded run in Archflow Studio, 1:20. The tests pass and the reviewer rejects the story. I left one criterion unmet on purpose; the reviewer found it, and others I had not planted. The story is a booking reminder, not the export in this post.</figcaption>
</figure>

## Read the report like a skeptic

The verdict is one of three, and each calls for a different decision.

| Verdict | Example | What you do |
| --- | --- | --- |
| Rejected | The file contains only A | Fix the behavior and review again |
| Blocked | The test runner cannot download files | Resolve the missing evidence. Do not wave it through |
| Accepted | The file contains exactly A and C | This criterion passes. The others need their own evidence |

Open the report before you trust the verdict. Look for proof that the reviewer read the file the real flow produced. A successful HTTP response does not establish what the browser downloaded.

A blocked verdict is the one people are tempted to override. It means the evidence is missing. If you decide to drop the criterion, record that you changed the scope, because that is a different statement from "it passed".

## The two-minute audit

Take one story your team accepted last month. Can you find, in under two minutes, the sentence that defined done, the check that proved it and who ran that check?

If yes, your current process is doing the job. If the answer is spread across a ticket, a chat and someone's memory, that is the gap the [acceptance workflow]({{ site.baseurl }}/reference/workflow/) is built to close.

*Next: [how to reduce AI code review cycles]({{ site.baseurl }}/blog/reduce-ai-code-review-cycles/).*
