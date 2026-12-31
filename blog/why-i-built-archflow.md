---
layout: guide
title: Why I built Archflow
heading: "Not a vibe: why I built Archflow"
description: A designer adjusting an animation, a PM catching a contradiction and a long wait for code review explain what I wanted Archflow to do, and what it costs.
eyebrow: Perspective
permalink: /blog/why-i-built-archflow/
image: /assets/blog/why-i-built-archflow.png
image_width: 1200
image_height: 630
published_on: 2027-01-05
---

Before Archflow had a name, I called the idea *not-a-vibe*.

That tells you what I was reacting to. It does not tell you what I wanted instead. A designer I worked with explained that better than I could.

## The review that felt ordinary

After I onboarded some of our repositories to Archflow, the designer started polishing pages and adding animations with Claude Code. The changes went through engineering review like any others.

What struck me was how ordinary the review felt. It could have been another engineer's work.

The unusual part had happened earlier. The person who knew how the transition should feel could run it, change it and run it again. Nobody had to translate "the dimming starts a fraction too early" into a ticket, wait for a build and send back a second recording. Good teams run that loop well. I wanted the designer to have the option of skipping it for the last adjustment.

I wanted the same for product managers. On that team, a PM took a stakeholder request into the codebase themselves. They had sat in the meeting. They knew which exception would make or break the feature, and they could use that while deciding how the feature should behave. An engineer still reviewed the change.

## What the model could not guess

Neither of those stories is about a model getting smarter. They are about where the model looked.

A PM on the team tried to design a page with an AI tool and got something that ignored the conventions of the product around it. They ran the same story through Archflow's design workflow. This time the result matched the pages they had in mind.

I can't tell you how much of that difference came from the model, the instructions or the context. What I can tell you is that the second attempt had somewhere to look for our design decisions.

That is the whole mechanism. When you onboard an existing application, Archflow reads the repository and proposes a set of files for you to review: the design tokens and component patterns it found, an API contract built from the actual routes, a roadmap, and the work that has already shipped. A story carries its acceptance criteria into design, implementation and review. The files live in Git, so when a decision changes, a teammate sees it in a diff.

I care most about that last part. If a coding agent misunderstands a business rule today, I want the correction to help whoever touches that rule next, in a different session and possibly a different tool.

## What it costs

I should be honest about the price, because the people using it were.

On another team, a PM told me they were finding contradictions between new requirements and shipped features while they were still writing the requirements. A QA engineer said the problems they caught had shifted toward gaps in what the business had specified, and away from plain implementation mistakes. And an engineer was blunt: a story took longer than it did with Claude Code alone. They preferred the quality of the result. It still took longer.

Those are three people's accounts. I don't have a controlled study.

I also know how that engineer felt. On a project with several interconnected services, I kept wanting to pull a reviewer out of the workflow to get the time back. Then I would open the findings, and often the reviewer had asked a question I had not thought to ask. All three reviewers are still there. What I took away is that waiting is the cost everyone notices and avoided rework is the benefit nobody sees, so the workflow has to show what each review caught.

## Who gets to take a change how far

I don't think a job title should decide how far someone can take a feature. A designer who knows a product inside out may be the right person to make the whole change. The team can still reserve the merge for an engineer.

I'm exploring a direction I call **Product Lanes**. Each team would decide, for each repository, how far each contributor can take a change. A designer could implement a whole feature while engineering keeps release authority. A product manager could own business behavior while architectural decisions stay with the engineers. The boundaries should reflect the trust and expertise inside the team.

That is where I want to take the product. It is not something Archflow does yet. Archflow does not enforce that separation today, and a prompt never will. Keep your repository permissions, protected branches and release controls exactly as they are. What Archflow adds is the shared record that makes a non-engineer's change reviewable: the criteria it was built against and the checks it passed.

## A small way to test the idea

Pick one page your team has been meaning to improve. Ask the person who cares most about it what they would change if they could make the first pass themselves.

Then install Archflow in a development copy of the repository:

```bash
npx archflow@latest install
```

[Onboard the repository]({{ site.baseurl }}/guides/existing-codebase/) and review what it recovered before you accept any of it. Give that person a branch and a preview, and agree on who reviews the result.

When the pull request comes back, ask them one question. What did you change while you were trying it that you would never have put in the ticket?

That answer is what I built this for.

*Next: [how to make Claude Code follow your design system]({{ site.baseurl }}/blog/claude-code-design-system/).*
