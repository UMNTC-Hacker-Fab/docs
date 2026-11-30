#!/usr/bin/env python3
"""Create a stub weekly blog post from the timeline in the blog's first post.

The first post of a blog (the oldest YYYY-MM-DD.md) holds a timeline of
bullets like:

    - **Week of 11/30 (due 12/4)**
      - COMSOL sim of v2 magnets orientations
      - Order magnets to match the sim

For the target week (weeks start on Monday) this script:

  1. Creates <blog>/YYYY-MM-DD.md, named after that Monday, containing:
       - "Weekly Update #N (M/D/YY)" title and byline
       - "Last week's goals": the previous week's timeline items as a
         checklist (- [ ] ...) to tick off ([x]) for the status update
       - "This week's goals": this week's timeline entry, copied verbatim
       - a TODO placeholder for progress/photos, and a link to the timeline
  2. Adds a card for the post to <blog>/index.md (newest first).
  3. Adds the post to the sidebar in assets/js/nav.js (newest first).

It never touches an existing post unless you pass --force, and it won't add
duplicate index/nav entries, so it is safe to run more than once.

Run it from anywhere; paths are resolved relative to the repo root.

Examples:
    # Make this week's post (the usual Monday routine)
    contrib/new-weekly-post.py

    # Make the post for the week containing 12/9/2026 (any day of it works)
    contrib/new-weekly-post.py --date 2026-12-09

    # Regenerate this week's stub, overwriting the file (discards your edits!)
    contrib/new-weekly-post.py --force

    # Another blog, with a different byline
    contrib/new-weekly-post.py --blog content/gen-one/tube-furnace/blog --author "Jane Doe"

Then fill out the post: tick off last week's checklist, replace the
TODO comment with what happened, and commit the post + index.md + nav.js.
"""

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DEFAULT_BLOG = REPO / "content/gen-one/sputterer/blog"
NAV = REPO / "assets/js/nav.js"
POST_RE = re.compile(r"^\d{4}-\d{2}-\d{2}\.md$")


def short_date(d: dt.date) -> str:
    return f"{d.month}/{d.day}/{d.year % 100:02d}"


def week_block(first_post: str, monday: dt.date) -> list[str]:
    """Return the timeline bullet (with sub-bullets) for the week of `monday`."""
    header = re.compile(rf"^- \*\*Week of {monday.month}/{monday.day}\b")
    lines = first_post.splitlines()
    for i, line in enumerate(lines):
        if header.match(line):
            block = [line]
            for nxt in lines[i + 1:]:
                if nxt.startswith(" ") and nxt.strip():
                    block.append(nxt)
                else:
                    break
            return block
    return []


def as_checklist(block: list[str]) -> list[str]:
    """Turn a timeline entry's sub-bullets into "- [ ] item" lines."""
    items: list[str] = []
    for line in block[1:]:
        text = line.strip()
        if text.startswith("- "):
            items.append(f"- [ ] {text[2:]}")
        elif items:  # wrapped continuation of the previous item
            items[-1] += f" {text}"
    return items


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--date", help="any day in the target week (YYYY-MM-DD); default today")
    ap.add_argument("--blog", type=Path, default=DEFAULT_BLOG, help="blog directory")
    ap.add_argument("--author", help="byline; default is the first post's author")
    ap.add_argument("--force", action="store_true", help="overwrite the post if it already exists")
    args = ap.parse_args()

    day = dt.date.fromisoformat(args.date) if args.date else dt.date.today()
    monday = day - dt.timedelta(days=day.weekday())
    blog = args.blog if args.blog.is_absolute() else (Path.cwd() / args.blog)

    posts = sorted(p for p in blog.iterdir() if POST_RE.match(p.name))
    if not posts:
        print(f"no posts found in {blog}", file=sys.stderr)
        return 1
    first = posts[0]
    first_text = first.read_text()

    target = blog / f"{monday.isoformat()}.md"
    if target.exists() and not args.force:
        print(f"{target.relative_to(REPO)} already exists; nothing to do (use --force to overwrite)")
        return 0

    block = week_block(first_text, monday)
    last_monday = monday - dt.timedelta(days=7)
    last_items = as_checklist(week_block(first_text, last_monday))
    if not block:
        print(f"warning: no 'Week of {monday.month}/{monday.day}' entry in {first.name}'s timeline",
              file=sys.stderr)

    author = args.author
    if not author:
        m = re.search(r"^\*By (.+?)\*\s*$", first_text, re.M)
        author = m.group(1) if m else "TODO"

    posts = [p for p in posts if p != target]
    number = sum(1 for p in posts if p.stem < monday.isoformat()) + 1
    title = f"Weekly Update #{number} ({short_date(monday)})"
    blog_route = blog.relative_to(REPO / "content").as_posix()

    body = [f"# {title}", "", f"*By {author}*", ""]
    if last_items:
        body += [f"## Last week's goals (week of {last_monday.month}/{last_monday.day})", "",
                 "<!-- TODO: mark finished items [x]; add a short note on anything that slipped -->", "",
                 *last_items, ""]
    if block:
        body += ["## This week's goals", "", *block, ""]
    body += ["## Progress", "",
             "<!-- TODO: what happened this week: progress, photos, problems, next steps -->", "",
             f"The full timeline to finish is in "
             f"[Weekly Update #1](#/{blog_route}/{first.stem}).", ""]
    target.write_text("\n".join(body))
    print(f"created {target.relative_to(REPO)}")

    # Blog index cards: newest first.
    index = blog / "index.md"
    if index.exists():
        text = index.read_text()
        card = f"{title} | {author} | #/{blog_route}/{monday.isoformat()}"
        new = text.replace("```cards\n", f"```cards\n{card}\n", 1)
        if f"#/{blog_route}/{monday.isoformat()}" not in text and new != text:
            index.write_text(new)
            print(f"updated {index.relative_to(REPO)}")

    # Sidebar nav: insert above the newest existing post entry for this blog.
    if NAV.exists():
        nav = NAV.read_text()
        m = re.search(rf'(\s*)\["📝", "[^"]*", "{re.escape(posts[-1].stem)}"\],', nav)
        if f'"{monday.isoformat()}"],' in nav:
            pass
        elif m:
            entry = f'{m.group(1)}["📝", "{title}", "{monday.isoformat()}"],'
            NAV.write_text(nav[:m.start()] + entry + nav[m.start():])
            print(f"updated {NAV.relative_to(REPO)}")
        else:
            print("warning: couldn't find blog entries in nav.js; add the post manually",
                  file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
