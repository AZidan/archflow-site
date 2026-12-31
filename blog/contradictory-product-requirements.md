---
layout: guide
title: How to find conflicting product requirements before coding
heading: How to find conflicting product requirements before anyone writes code
description: "Two clear requirements can give one customer two answers. Find that customer by hand, then search a record of what your product has already shipped."
eyebrow: Guide
permalink: /blog/contradictory-product-requirements/
image: /assets/blog/contradictory-product-requirements.png
image_width: 1200
image_height: 630
published_on: 2026-12-04
video_key: "conflict"
video_duration: "PT1M55S"
video_name: "Archflow Studio flags a new requirement that contradicts a shipped one"
---

A member pays for a personal plan, joins a company workspace, and is removed from the company two weeks before the personal plan expires. Can they sign in tomorrow?

Two teams wrote perfectly clear requirements. One says "keep access until the paid period ends". The other says "remove access immediately when an admin removes a member". Neither is wrong. They disagree about one word, and the word is *access*. Access to what?

Contradictions like this rarely look like contradictions on the page. They show up as one customer who gets two answers. The work is finding that customer before an engineer does.

## Look for the person who gets two answers

Start with the new ticket and the oldest promise it might change. Then check three sources separately, because they often disagree with each other:

1. **What you told customers.** Help pages, pricing copy, the cancellation email.
2. **What the code does.** The service that makes the access decision.
3. **What the tests assert.** A test at the boundary, such as removal before expiry.

Write the disagreements down before you decide which source to trust.

Then hand your coding agent the ticket and those sources with this prompt:

> Find one account and one timeline where the proposed rule and the shipped behavior give different answers. Cite the evidence for each answer. Separate what the code does from what the policy intends. Do not resolve the conflict.

The last instruction is deliberate. An agent asked to find a conflict will often fix it for you, and the fix is a product decision it has no standing to make.

Take the example to the owner as a decision table. These entries are proposals for them to approve or change.

| Membership at removal | Team files | Personal workspace |
| --- | --- | --- |
| Team only | Revoke now | No paid entitlement |
| Team plus personal plan | Revoke now | Keep until personal expiry |
| Personal plan after expiry | No team access | Normal expiry rules |

Once it is approved, test the dual-plan member at removal and again after expiry. Record the decision next to the old promise, so whoever revises it next quarter finds the exception.

## The requirement nobody remembered

You found the conflict because you already suspected the cancellation rule. That is the weak point.

The hard part is knowing which old promise to pull into the room. A search for "remove member" will never find a story called "Keep access after cancellation". The person who remembers that story may have left. And the decision you just recorded lives in a ticket that the next coding session will not read.

So the method depends on memory twice: once to find the old promise and once to keep the new one.

## Search what has shipped, with Archflow

[Archflow]({{ site.baseurl }}/) is an open-source framework that keeps a version-controlled record of what your product has shipped, so a coding agent has somewhere to look for earlier decisions when a new requirement arrives. The record is ordinary files in your repository.

Install it from the project root:

```bash
npx archflow@latest install
```

After you [onboard the repository]({{ site.baseurl }}/guides/existing-codebase/), stories whose code already exists are placed in a completed release, and shipped work is listed in `.archflow/history.yaml` with what it touched. Check that the cancellation feature is there. If its original reasoning is missing, add a link to the approved ticket. Code shows the entitlement check. It does not show why the check exists.

Now capture the new request. In Claude Code:

```text
/archflow:feature Remove a member from a team workspace
```

Choose the backlog when it asks where the story goes. You get a stub with an ID. `S6-03` is the example here.

### In Studio, the first check happens as you type

If you create the story in Archflow Studio (beta), the New story dialog runs a prior-art check before you press Create. It compares the words in your request with the summary and acceptance criteria of every entry in `.archflow/history.yaml`, lists the shipped stories that share them, and quotes the criterion that matched. When you create the story, the request Studio hands to your agent carries a note naming those stories and asking it to verify the overlap before scoping.

Because it reads criteria as well as titles, it can find "Keep access after cancellation" from a request that never mentions cancellation, as long as the two share a word such as "access" or "workspace".

It is a word match and nothing cleverer. There is no synonym table, so "entitlement" will not find "access". And a match only says two stories cover the same ground. Whether they contradict each other is still a question for the agent and then for you.

<figure>
  <video controls playsinline preload="none" width="1920" height="1200" data-proof-video="conflict"
         poster="{{ site.baseurl }}/assets/video/proof-conflict-poster.jpg"
         aria-label="A new story in Archflow Studio that overlaps one already shipped. Studio quotes the shipped criterion and the agent asks which rule wins.">
    <source src="{{ site.baseurl }}/assets/video/proof-conflict.mp4" type="video/mp4">
  </video>
  <figcaption>A recorded run in Archflow Studio, 1:55. A new story overlaps one that already shipped, Studio quotes the shipped criterion, and the agent asks which rule wins. The demo project is a booking product, not the workspace example in this post.</figcaption>
</figure>

### Then ask for the customer who gets two answers

With or without Studio, ask for the conflict search explicitly before you detail the story:

> Compare this request with the cancellation and entitlement entries in `.archflow/history.yaml`, the archived release stories they point to, and the current access checks. Find one account and timeline where they disagree. Do not resolve it.

I want to be plain about this step. It is a question you ask. Neither the check in Studio nor any command guarantees that every contradiction surfaces. What Archflow changes is that there is a list of shipped promises to read, so the search no longer depends on someone remembering the right ticket title.

Then groom the story:

```text
/archflow:groom S6-03
```

Grooming asks you for the detail and does not make it up. Settle the question with the product owner, then check that the story in `.archflow/backlog.yaml` has separate criteria for team access and personal access, including the expiry boundary.

Those criteria travel with the story into a release. The roles that build it and the acceptance reviewer that checks it work from the same sentences the owner approved. When the story ships, it joins the history that the next conflict search reads.

## Ask why the rule exists

Open a fresh session with no history and ask: why does removing a member not disable their account?

If the answer points to the decision and the two example accounts, you have saved the next PM a meeting. If it can only point to a conditional in the access service, the reasoning is still missing, whichever method you used.

For a small product with one PM who has been there from the start, the decision table and a good memory are enough. The record starts to earn its keep when the person asking and the person who remembers are no longer the same.

[See where Archflow stores shipped work and decisions]({{ site.baseurl }}/reference/project-structure/).

*Next: [how a PM can take a request to a pull request]({{ site.baseurl }}/blog/product-managers-contribute-code/).*
