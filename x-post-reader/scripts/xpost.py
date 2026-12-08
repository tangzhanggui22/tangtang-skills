#!/usr/bin/env python3
"""Read public X posts through the FxTwitter public API.

Adapted from escape9th/x-post-reader, MIT licensed. Python standard library
only. The helper sends public post identifiers, handles, counts, and cursors
to api.fxtwitter.com. It does not use an X login or API key.
"""

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

API_V1 = "https://api.fxtwitter.com"
API_V2 = "https://api.fxtwitter.com/2"
USER_AGENT = "curl/8.0"
POST_RE = re.compile(
    r"(?:https?://)?(?:www\.|mobile\.)?(?:x|twitter)\.com/"
    r"([A-Za-z0-9_]{1,20})/status/(\d{10,25})",
    re.IGNORECASE,
)
BARE_ID_RE = re.compile(r"^\d{10,25}$")


def fetch_json(url):
    request = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace").strip()
        suffix = f" Response: {detail[:300]}" if detail else ""
        raise SystemExit(f"error: FxTwitter returned HTTP {exc.code} for {url}.{suffix}")
    except (urllib.error.URLError, TimeoutError, ValueError) as exc:
        raise SystemExit(f"error: FxTwitter request failed for {url}: {exc}")


def parse_post_ref(value):
    match = POST_RE.search(value.strip())
    if match:
        return match.group(1), match.group(2)
    if BARE_ID_RE.match(value.strip()):
        return None, value.strip()
    raise SystemExit(f"error: could not parse a post id from {value!r}")


def clean_handle(value):
    handle = value.strip().lstrip("@")
    if not re.fullmatch(r"[A-Za-z0-9_]{1,30}", handle):
        raise SystemExit(f"error: invalid X handle {value!r}")
    return handle


def article_text(article):
    if not article:
        return ""
    blocks = (article.get("content") or {}).get("blocks") or []
    parts = []
    title = article.get("title")
    if title:
        parts.append(f"### {title}")
    for block in blocks:
        text = block.get("text") if isinstance(block, dict) else ""
        if text:
            parts.append(text)
    return "\n\n".join(parts)


def format_post(source, post):
    author = post.get("author") or {}
    lines = [
        f"### {author.get('name') or 'Unknown'} (@{author.get('screen_name') or 'unknown'})",
        "",
        f"URL: {post.get('url') or ''}",
        "",
        f"Source: {source}",
    ]
    if post.get("created_at"):
        lines.extend(["", f"Created: {post['created_at']}"])
    metrics = (
        f"likes={post.get('likes')} reposts={post.get('retweets')} "
        f"replies={post.get('replies')} quotes={post.get('quotes')} "
        f"bookmarks={post.get('bookmarks')} views={post.get('views')}"
    )
    lines.extend(["", metrics, "", (post.get("text") or "").strip()])

    article = article_text(post.get("article"))
    if article:
        lines.extend(["", "---", "", "## Long-form post", "", article])

    quote = post.get("quote")
    if quote:
        quoted_author = quote.get("author") or {}
        lines.extend(
            [
                "",
                "## Quoted post",
                "",
                f"@{quoted_author.get('screen_name') or 'unknown'}: "
                f"{(quote.get('text') or '').strip()}",
            ]
        )

    media = post.get("media") or {}
    media_lines = []
    for kind in ("videos", "photos"):
        for item in media.get(kind) or []:
            if isinstance(item, dict) and item.get("url"):
                media_lines.append(f"- {kind}: {item['url']}")
    if media_lines:
        lines.extend(["", "## Media", "", *media_lines])
    return "\n".join(lines).strip()


def format_status(status, full=False):
    author = status.get("author") or {}
    handle = author.get("screen_name") or "unknown"
    post_id = status.get("id") or ""
    text = (status.get("text") or "").strip()
    if not full:
        text = " ".join(text.split())
        if len(text) > 240:
            text = text[:237].rstrip() + "..."
    metrics = []
    for key in ("likes", "reposts", "replies", "quotes", "bookmarks", "views"):
        if status.get(key) is not None:
            metrics.append(f"{key}={status[key]}")
    if status.get("created_at"):
        metrics.append(str(status["created_at"]))
    heading = f"### @{handle} ({post_id})"
    if metrics:
        heading += "\n\n" + " · ".join(metrics)
    url = status.get("url")
    if url:
        heading += f"\n\nURL: {url}"
    return f"{heading}\n\n{text}".strip()


def cursor_note(data):
    cursor = data.get("cursor") or {}
    bottom = cursor.get("bottom") if isinstance(cursor, dict) else None
    if bottom:
        return f"\n\nMore results are available with cursor `{bottom}`."
    return ""


def command_post(args):
    handle, post_id = parse_post_ref(args.ref)
    if handle:
        path = f"{handle}/status/{post_id}"
    else:
        path = f"i/status/{post_id}"
    data = fetch_json(f"{API_V1}/{path}")
    post = data.get("tweet")
    if not post:
        raise SystemExit("error: FxTwitter returned no tweet object")
    print(format_post("fxtwitter", post))


def command_thread(args):
    _, post_id = parse_post_ref(args.ref)
    data = fetch_json(f"{API_V2}/thread/{post_id}")
    thread = data.get("thread") or []
    print(f"# Thread\n\nPosts returned: {len(thread)}")
    for status in thread:
        print("\n\n" + format_status(status, full=True))
    print(cursor_note(data), end="")


def command_replies(args):
    _, post_id = parse_post_ref(args.ref)
    data = fetch_json(f"{API_V2}/conversation/{post_id}")
    root = data.get("status")
    thread = data.get("thread") or []
    replies = data.get("replies") or []
    if root:
        print("# Root post\n\n" + format_status(root, full=True))
    if thread:
        print(f"\n\n# Author thread ({len(thread)})")
        for status in thread:
            print("\n\n" + format_status(status, full=True))
    print(f"\n\n# Replies ({len(replies)})")
    for status in replies[: args.count]:
        print("\n\n" + format_status(status, full=True))
    print(cursor_note(data), end="")


def command_timeline(args):
    handle = clean_handle(args.handle)
    query = urllib.parse.urlencode(
        {
            "count": args.count,
            "with_replies": "1" if args.replies else "0",
            **({"cursor": args.cursor} if args.cursor else {}),
        }
    )
    data = fetch_json(f"{API_V2}/profile/{handle}/statuses?{query}")
    results = data.get("results") or []
    print(f"# Timeline for @{handle}\n\nPosts returned: {len(results)}")
    for status in results:
        if isinstance(status, dict) and status.get("type") == "status":
            item = status
        elif isinstance(status, dict):
            item = status.get("status") or status
        else:
            continue
        print("\n\n" + format_status(item))
    print(cursor_note(data), end="")


def text_value(value):
    if isinstance(value, dict):
        return value.get("text") or ""
    return value or ""


def command_profile(args):
    handle = clean_handle(args.handle)
    data = fetch_json(f"{API_V2}/profile/{handle}")
    user = data.get("user") or data
    if not user:
        raise SystemExit("error: FxTwitter returned no user object")
    name = user.get("name") or "Unknown"
    screen_name = user.get("screen_name") or handle
    lines = [f"# {name} (@{screen_name})", ""]
    description = text_value(user.get("description"))
    if description:
        lines.extend([str(description).strip(), ""])
    website = user.get("website") or user.get("url")
    if isinstance(website, dict):
        website = website.get("display_url") or website.get("url")
    verification = user.get("verification")
    if isinstance(verification, dict):
        verified = verification.get("verified")
    else:
        verified = user.get("verified")
    fields = [
        ("Followers", user.get("followers")),
        ("Following", user.get("following")),
        ("Posts", user.get("statuses") or user.get("posts")),
        ("Likes", user.get("likes")),
        ("Media", user.get("media_count") or user.get("media")),
        ("Joined", user.get("joined")),
        ("Location", user.get("location")),
        ("Website", website),
        ("Protected", user.get("protected")),
        ("Verified", verified),
    ]
    for label, value in fields:
        if value is not None and value != "":
            lines.append(f"- {label}: {value}")
    if user.get("avatar_url"):
        lines.append(f"- Avatar: {user['avatar_url']}")
    if user.get("banner_url"):
        lines.append(f"- Banner: {user['banner_url']}")
    print("\n".join(lines).strip())


def build_parser():
    parser = argparse.ArgumentParser(
        prog="xpost",
        description="Read public X posts through FxTwitter.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    post = subparsers.add_parser("post", help="read one public post")
    post.add_argument("ref", help="X post URL or bare post id")
    post.set_defaults(function=command_post)

    thread = subparsers.add_parser("thread", help="read an author thread")
    thread.add_argument("ref", help="X post URL or bare post id")
    thread.set_defaults(function=command_thread)

    replies = subparsers.add_parser("replies", help="read a post and its replies")
    replies.add_argument("ref", help="X post URL or bare post id")
    replies.add_argument("--count", type=int, default=20)
    replies.set_defaults(function=command_replies)

    timeline = subparsers.add_parser("timeline", help="read a public timeline")
    timeline.add_argument("handle", help="X handle, with or without @")
    timeline.add_argument("--count", type=int, default=20)
    timeline.add_argument("--replies", action="store_true")
    timeline.add_argument("--cursor")
    timeline.set_defaults(function=command_timeline)

    profile = subparsers.add_parser("profile", help="read a public profile")
    profile.add_argument("handle", help="X handle, with or without @")
    profile.set_defaults(function=command_profile)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if getattr(args, "count", 20) < 1 or getattr(args, "count", 20) > 100:
        parser.error("--count must be between 1 and 100")
    args.function(args)


if __name__ == "__main__":
    main()
