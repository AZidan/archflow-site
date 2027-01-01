"""Guards on what reaches archflowai.dev.

The root of this repository is the GitHub Pages source, so anything reachable
here is published unless `_config.yml` excludes it. These tests keep the
published surface deliberate, and keep the pages consistent with each other.

Three checks compare the site with the Archflow plugin (the commands it ships and
its version). They need a checkout of https://github.com/AZidan/archflow: set
ARCHFLOW_REPO to its path, or keep it as a sibling folder named `archflow`.
Without one they are skipped locally. CI always checks it out.
"""

import json
import os
import re
from pathlib import Path

import pytest
import yaml

SITE = Path(__file__).resolve().parents[1]

# The complete published markdown surface. Adding to it is a deliberate act.
PUBLISHED_MD = {"guides", "compare", "reference", "blog"}

# Repository files that sit at the root and must never be published.
NOT_PUBLISHED = {"README.md", "LICENSE", "tests", "Gemfile", "Gemfile.lock", "vendor", ".bundle"}

INDEX = SITE / "index.html"
LAYOUT = SITE / "_layouts" / "guide.html"
ANALYTICS = SITE / "_includes" / "analytics.html"
SITEMAP = SITE / "sitemap.xml"


def excludes():
    return set(yaml.safe_load((SITE / "_config.yml").read_text()).get("exclude") or [])


def test_repository_files_are_excluded_from_the_build():
    missing = sorted(NOT_PUBLISHED - excludes())
    assert not missing, f"_config.yml no longer excludes: {missing}"


def test_no_stray_markdown_at_the_root():
    """Anything here publishes. README.md is the one exception, and it is excluded."""
    stray = sorted(p.name for p in SITE.glob("*.md") if p.name != "README.md")
    assert not stray, f"markdown at the root would publish to archflowai.dev: {stray}"


def test_only_the_published_directories_publish_markdown():
    ex = excludes() | {"_site"}
    unexpected = []
    for path in SITE.rglob("*.md"):
        rel = path.relative_to(SITE)
        # Jekyll never publishes a folder whose name starts with a dot.
        if rel.parts[0] in ex or rel.parts[0].startswith("."):
            continue
        if rel.parts[0] not in PUBLISHED_MD:
            unexpected.append(str(rel))
    assert not unexpected, f"these would publish: {sorted(unexpected)}"


def test_the_custom_domain_is_set():
    assert (SITE / "CNAME").read_text().strip() == "archflowai.dev"


# --------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------

def published_pages():
    """Every markdown page that renders with the guide layout, with its front matter."""
    pages = {}
    for top in PUBLISHED_MD:
        for path in (SITE / top).glob("*.md"):
            pages[path] = yaml.safe_load(path.read_text().split("---", 2)[1])
    return pages


def test_every_guide_page_loads_analytics():
    assert "{% include analytics.html %}" in LAYOUT.read_text(), (
        "the guide layout no longer includes analytics.html, so guides and "
        "comparison pages record no pageviews"
    )


def test_analytics_include_matches_the_homepage_project():
    """index.html is not run through Jekyll, so it keeps its own copy of the key."""
    def setting(name, text):
        found = re.findall(rf"window\.{name}\s*=\s*'([^']+)'", text)
        assert len(found) == 1, f"{name} should be set once, found {found}"
        return found[0]

    home, inc = INDEX.read_text(), ANALYTICS.read_text()
    for name in ("POSTHOG_KEY", "POSTHOG_HOST"):
        assert setting(name, home) == setting(name, inc), (
            f"{name} differs between index.html and _includes/analytics.html"
        )
    assert "persistence: 'memory'" in inc, "the include must stay cookie-free like the homepage"


def test_markdown_pages_have_no_h1_of_their_own():
    """The layout renders the h1 from `heading` or `title`. A "# " line is a second one."""
    for path in published_pages():
        in_code = False
        for line in path.read_text().split("---", 2)[2].splitlines():
            if line.startswith("```"):
                in_code = not in_code
            if not in_code and line.startswith("# "):
                raise AssertionError(
                    f"{path.relative_to(SITE)} has its own h1 ({line!r}); move it to `heading:`"
                )


def test_sitemap_lists_every_page_with_a_lastmod():
    xml = SITEMAP.read_text()
    locs = set()
    for entry in re.findall(r"<url>(.*?)</url>", xml, re.S):
        loc = re.search(r"<loc>https://archflowai\.dev([^<]*)</loc>", entry)
        assert loc, f"sitemap entry without an archflowai.dev loc: {entry.strip()!r}"
        assert re.search(r"<lastmod>\d{4}-\d{2}-\d{2}</lastmod>", entry), (
            f"{loc.group(1)} has no lastmod in sitemap.xml"
        )
        locs.add(loc.group(1))
    assert "/" in locs
    missing = sorted(
        front["permalink"] for front in published_pages().values() if front["permalink"] not in locs
    )
    assert not missing, f"published pages missing from sitemap.xml: {missing}"


@pytest.mark.parametrize("guide", ["new-project.md", "existing-codebase.md"])
def test_getting_started_guides_point_at_help(guide):
    assert "/archflow:help" in (SITE / "guides" / guide).read_text()


# --------------------------------------------------------------------------
# Command wording that needs no plugin checkout
# --------------------------------------------------------------------------

def test_no_total_command_count():
    """A total is a second copy of the inventory, and it drifts on the next command.

    "Three commands, most days" is a curated loop, not an inventory claim. What
    is banned is a number that has to change when the plugin adds a command.
    """
    html = INDEX.read_text()
    number = r"(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|\d+)"
    totals = [
        rf"\b{number}\s+more\b",
        rf"\b{number}\s+commands?,?\s+all\b",
        rf"\b{number}\s+commands?\s+in\s+total\b",
        rf"\bthere\s+are\s+{number}\s+(?:in\s+total|commands?)\b",
        r"\b(?:\d+|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty)\s+(?:slash\s+)?commands\b",
    ]
    for pattern in totals:
        hit = re.search(pattern, html, re.I)
        assert not hit, f"index.html states a total command count ({hit.group(0)!r})"


def test_the_bare_argument_form_is_never_documented():
    """All commands are /archflow:<name>; there is no /archflow <sub> form."""
    hit = re.search(r"/archflow\s+(status|feature|groom|init|onboard|release|mode)", INDEX.read_text())
    assert not hit, f"index.html documents the retired argument form: {hit.group(0)!r}"


# --------------------------------------------------------------------------
# Checks against the plugin repository
# --------------------------------------------------------------------------

# Featured separately on the site as the day-to-day loop, so they are not in the
# "plus the rest" list and must not be required there.
SITE_FEATURED = {"status", "feature", "groom"}


def plugin_repo():
    candidates = [os.environ.get("ARCHFLOW_REPO"), SITE.parent / "archflow"]
    for candidate in candidates:
        if candidate and (Path(candidate) / "plugin" / "commands").is_dir():
            return Path(candidate)
    if os.environ.get("CI"):
        raise AssertionError("CI must check out AZidan/archflow and set ARCHFLOW_REPO")
    pytest.skip("no Archflow plugin checkout; set ARCHFLOW_REPO to run this check")


def shipped():
    return {p.stem for p in (plugin_repo() / "plugin" / "commands").glob("*.md")}


def test_the_reference_list_names_every_shipped_command():
    body = INDEX.read_text()
    missing = sorted(
        c for c in shipped() - SITE_FEATURED
        if not re.search(rf'font-mono text-xs">{re.escape(c)}</span>', body)
    )
    assert not missing, f"archflowai.dev omits these commands from the reference list: {missing}"


def test_the_commands_section_names_every_shipped_command():
    html = INDEX.read_text()
    start = html.index("Plus the rest")
    section = html[html.rfind("<section", 0, start):html.index("</section>", start)]
    named = set(re.findall(r"/archflow:([a-z][a-z-]*)", section))
    named |= set(re.findall(r'font-mono text-xs">([a-z][a-z-]*)<', section))
    missing = sorted(shipped() - named)
    assert not missing, f"index.html commands section omits: {missing}"


def test_homepage_structured_data_version_matches_the_plugin():
    """softwareVersion in the homepage JSON-LD is typed by hand and drifted before."""
    versions = re.findall(r'"softwareVersion"\s*:\s*"([^"]+)"', INDEX.read_text())
    plugin = json.loads(
        (plugin_repo() / "plugin" / ".claude-plugin" / "plugin.json").read_text()
    )["version"]
    assert versions, "homepage JSON-LD has no softwareVersion"
    assert set(versions) == {plugin}, (
        f"homepage softwareVersion {versions} != plugin.json {plugin}; bump index.html with the release"
    )


def test_the_guide_and_homepage_name_the_generic_host():
    """The generic AGENTS.md package ships `$archflow-studio`; the pages that list
    Studio's forward-mode hosts must say so."""
    guide = (SITE / "guides" / "studio.md").read_text()
    (row,) = [l for l in guide.splitlines() if l.startswith("| ") and "`$archflow-studio`" in l]
    assert "AGENTS.md" in row
    assert "AGENTS.md + Agent Skills agent composes each prompt" in INDEX.read_text()


# --------------------------------------------------------------------------
# Structured data
#
# On 1 January 2027 Ahrefs flagged schema.org and Google rich-result errors on
# all 28 pages with JSON-LD: codeRepository sat on SoftwareApplication (schema.org
# allows it only on SoftwareSourceCode), and the nested SoftwareApplication had
# no rating or reviews, which Google requires for that type. Guides, comparisons
# and reference pages were also TechArticle, which Google does not list among
# its article types, so they read as articles with no Article schema.
# --------------------------------------------------------------------------

GOOGLE_ARTICLE_TYPES = {"Article", "BlogPosting", "NewsArticle"}


def jsonld_blocks(text):
    return re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, re.S)


def test_layout_uses_article_types_google_reads():
    layout = LAYOUT.read_text()
    types = set(re.findall(r"\b(TechArticle|Article|BlogPosting|NewsArticle)\b", jsonld_blocks(layout)[0]))
    assert types <= GOOGLE_ARTICLE_TYPES, f"layout article types {types} include one Google does not read"


def test_code_repository_only_on_source_code():
    for path in (LAYOUT, INDEX):
        for block in jsonld_blocks(path.read_text()):
            # Liquid in the layout means it is not JSON, so check the text.
            for m in re.finditer(r'"@type":\s*"([A-Za-z]+)"(?:(?!"@type").)*?"codeRepository"', block, re.S):
                assert m.group(1) == "SoftwareSourceCode", (
                    f"{path.name}: codeRepository on {m.group(1)}; schema.org allows it only on SoftwareSourceCode"
                )


def test_no_nested_software_application_in_articles():
    """Google validates a SoftwareApplication anywhere on the page and wants a rating or reviews."""
    article = jsonld_blocks(LAYOUT.read_text())[0]
    assert "SoftwareApplication" not in article
