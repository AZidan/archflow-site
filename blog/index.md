---
layout: guide
title: "Blog: building software with AI coding agents"
heading: Working notes on building software with coding agents
description: Worked examples for onboarding an existing codebase, keeping decisions across sessions and tools, and checking what a coding agent says it finished.
eyebrow: Blog
permalink: /blog/
image: /assets/blog/index.png
image_width: 1200
image_height: 630
blog_hub: true
featured:
  - /blog/why-i-built-archflow/
  - /blog/prototype-is-not-a-spec/
  - /blog/ai-coding-acceptance-criteria/
groups:
  - name: Start here
    posts:
      - /blog/why-i-built-archflow/
  - name: Start from the code you have
    posts:
      - /blog/onboard-ai-large-codebase/
      - /blog/claude-code-design-system/
      - /blog/contradictory-product-requirements/
  - name: Keep decisions across sessions and tools
    posts:
      - /blog/claude-code-to-codex/
      - /blog/ai-coding-acceptance-criteria/
  - name: Let the person who knows make the change
    posts:
      - /blog/prototype-is-not-a-spec/
      - /blog/product-managers-contribute-code/
      - /blog/designer-pull-request/
  - name: Make review time count
    posts:
      - /blog/reduce-ai-code-review-cycles/
      - /blog/measure-ai-coding-productivity/
---

[Archflow]({{ site.baseurl }}/) is an open-source framework for spec-driven development with AI coding agents. It turns an existing codebase into a plan your coding agent can follow, with stories, API contracts and decisions stored in Git.

Every guide here works the same way. It starts with a problem, gives you the best method I know with the tools you already have, then runs the same task through Archflow and gives you one test to judge both. Several of them end by telling you when Archflow is not worth setting up.

<div class="posts">
{%- for url in page.featured %}{% assign post = site.pages | where: "url", url | first %}
  <div class="post-card{% if forloop.first %} post-lead{% endif %}">
    <a href="{{ site.baseurl }}{{ post.url }}" tabindex="-1" aria-hidden="true"><img src="{{ site.baseurl }}{{ post.image }}" alt="" width="1200" height="630"{% unless forloop.first %} loading="lazy"{% endunless %}></a>
    <div class="post-body">
      <p class="post-kicker">{{ post.eyebrow }}</p>
      <h2 class="post-title"><a href="{{ site.baseurl }}{{ post.url }}">{{ post.heading | default: post.title }}</a></h2>
      <p class="post-desc">{{ post.description }}</p>
      <p class="post-more"><a href="{{ site.baseurl }}{{ post.url }}" aria-label="Read more: {{ post.heading | default: post.title | escape }}">Read more →</a></p>
    </div>
  </div>
{%- endfor %}
</div>

<p class="post-kicker" style="margin-top:3rem">All {{ page.groups | map: "posts" | join: "," | split: "," | size }} posts, by topic</p>

{% for group in page.groups %}
## {{ group.name }}

<ul class="post-rows">
{%- for url in group.posts %}{% assign post = site.pages | where: "url", url | first %}
  <li>
    <p class="post-kicker">{{ post.eyebrow }}</p>
    <h3 class="post-title"><a href="{{ site.baseurl }}{{ post.url }}">{{ post.heading | default: post.title }}</a></h3>
    <p class="post-desc">{{ post.description }}</p>
    <p class="post-more"><a href="{{ site.baseurl }}{{ post.url }}" aria-label="Read more: {{ post.heading | default: post.title | escape }}">Read more →</a></p>
  </li>
{%- endfor %}
</ul>
{% endfor %}
