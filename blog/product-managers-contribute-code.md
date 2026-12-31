---
layout: guide
title: How product managers can contribute code with AI
heading: How a product manager can take a stakeholder request to a pull request
description: Keep the exception you heard in the meeting. Turn it into a scoped change with a coding agent, then see how a shared story carries it through engineering review.
eyebrow: Guide
permalink: /blog/product-managers-contribute-code/
image: /assets/blog/product-managers-contribute-code.png
image_width: 1200
image_height: 630
published_on: 2026-12-18
video_key: "contribute"
video_duration: "PT1M56S"
video_name: "A small story started from Archflow Studio, built, reviewed and left on a branch"
---

The word to listen for in a stakeholder interview is "except".

"Customers should see tomorrow's delivery slots when today is full. Except when we don't deliver to their address."

If the second sentence gets lost between the meeting and the code, a perfectly good implementation makes a promise the business cannot keep. The product manager who heard it is the person least likely to lose it. With a coding agent and an engineer reviewing, that PM can build the first working version.

This guide is about doing that without becoming a problem for the engineering team. It assumes you work in the app's own repository. Building the feature in a side project and handing over the demo [creates a handoff of its own]({{ site.baseurl }}/blog/prototype-is-not-a-spec/).

## A scoped change and a preview

**Agree on the boundary first.** Ask an engineer for a development environment with sample orders, a branch and a named reviewer. Then agree on scope out loud. In this example the PM may change the checkout view and its tests. Anything that changes how availability is calculated belongs to an engineer.

**Ask the agent to investigate before it edits.**

> Find the response the checkout uses to display delivery dates. Show how it distinguishes a full day, an unsupported address and a failed request. Cite the tests. If the response cannot tell them apart, stop and say so.

This is the step that saves you. If all three cases arrive as the same empty list, no wording in the interface can restore the missing information. Take that finding to the API owner. You have just found a real requirement gap, and it cost one prompt.

**If the three cases are distinct, give the agent the table.**

| Situation | What the customer sees |
| --- | --- |
| Today full, tomorrow open | Tomorrow's actual slots, and a note that today is full |
| Address unsupported | The existing address message. No delivery promise |
| Availability request failed | A retry action. No claim that slots sold out |

Ask for one test per row. Try each state in the preview yourself. Open a pull request with the steps to reproduce each case, and ask the engineer to check your reading of the API response.

If your team already carries examples like these reliably from a ticket to a test, this is your whole process.

## Where the stakeholder's context gets lost

The table lives in your prompt. The engineer reviewing the pull request sees the diff and has to work backwards to what you intended. If the change comes back with comments next week, you rebuild the context in a new session. And the next PM who touches delivery slots has no idea the exception was ever discussed.

The exception survived the journey from meeting to code. It did not survive as a record.

## Make the exception part of an Archflow story

[Archflow]({{ site.baseurl }}/) is an open-source framework that puts a feature's plan and acceptance criteria in the repository, where the PM, the engineer and the coding agent all read the same version.

An engineer should do the setup. From the project root:

```bash
npx archflow@latest install
```

Then they [onboard the repository]({{ site.baseurl }}/guides/existing-codebase/) and review what it recovered, including the checkout API contract.

After that, the PM can work in the terminal or open [Archflow Studio]({{ site.baseurl }}/guides/studio/), a local board over the same files that is currently in beta. On the board, each story card opens to its acceptance criteria and subtasks.

**Capture the request.** In Claude Code:

```text
/archflow:feature Show tomorrow's slots when today is full
```

Send it to the backlog. It gets an ID. `S2-11` is the example here.

**Detail it.**

```text
/archflow:groom S2-11
```

Grooming asks you for the detail and does not invent it. Give it the stakeholder's exception and the three rows of the table. Ask it to compare them with the existing checkout stories and the API contract, and to flag any case the response cannot support.

**Read the criteria back before you approve them.** "Handles unavailable delivery" is too vague to review. "An unsupported address displays no delivery promise" is something a reviewer can test.

**Pull it into the release, with the release owner's agreement.**

```text
/archflow:feature S2-11
```

That moves the story into the active release and starts its branch. Check the proposed branch against your team's process before you continue.

During the build, the implementing roles work from the shared contract. The QA role and the acceptance reviewer then check the result against the three cases you wrote. The engineer reviewing the pull request can open the story and see what you meant.

<figure>
  <video controls playsinline preload="none" width="1920" height="1200" data-proof-video="contribute"
         poster="{{ site.baseurl }}/assets/video/proof-contribute-poster.jpg"
         aria-label="A small story started from Archflow Studio, built, failing QA once, fixed, accepted and left on a branch for review.">
    <source src="{{ site.baseurl }}/assets/video/proof-contribute.mp4" type="video/mp4">
  </video>
  <figcaption>A recorded run in Archflow Studio, 1:56, on a demo project. A small story is started from the board, built, fails QA once, is fixed and accepted, and is left on a branch. Nothing is merged.</figcaption>
</figure>

## What stays with people

Archflow does not decide who is allowed to merge, and it does not enforce the scope you agreed with the engineer. Keep branch protection, code owners and deployment authority exactly as they are. The engineer still reviews the diff through the normal pull request.

The PM keeps the one question no agent can settle. Does the preview say what we promised the stakeholder?

## Open the exception first

In the stakeholder demo, open the unsupported address case first.

If that screen shows no delivery promise, the sentence that began with "except" made it from the meeting to the product. Then ask the engineer who reviewed it one thing: could you tell what I intended without asking me? With a good table in a pull request, the answer may well be yes. The shared story matters once more than one person, or more than one session, needs that answer.

*Next: [how to catch the acceptance criteria your coding agent missed]({{ site.baseurl }}/blog/ai-coding-acceptance-criteria/).*
