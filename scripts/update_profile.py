"""GitHub の組織トップ（profile/README.md）を最新のデータで更新する。

GitHub Actions から定期的に実行し、開発状況の数字と、週ごとのマージ数のグラフを作り直す。

使い方:
    GH_TOKEN=... python3 scripts/update_profile.py --org nok-Inc-jp --readme profile/README.md
    python3 scripts/update_profile.py --fixture tests/fixture.json --readme profile/README.md --now 2026-11-27T09:00:00+00:00

ACTIVITY_TOKEN（非公開リポジトリを読めるトークン）があるときは、非公開リポジトリの件数も集計する。
非公開リポジトリの名前や PR のタイトルは出力しない。
標準ライブラリだけで動く。
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone

JST = timezone(timedelta(hours=9))
WEEKS = 12  # グラフに出す週の数（JST の月曜はじまり）
SELF = ".github"  # このページ自身。bot の更新で数字が動かないよう、集計から外す

BLOCKS = {
    "activity": ("<!-- activity:start -->", "<!-- activity:end -->"),
}

# ロゴとサイト（nok-inc.jp）と同じ色。どの文字色も地に対して 4.5:1 以上、図形は 3:1 以上。
PALETTE = {
    "light": {"bg": "#fafbfe", "edge": "#dbe2ec", "box": "#e9eef5", "fg": "#0f2b4c", "sub": "#5b6b80",
              "accent": "#1565c0", "on": "#ffffff", "line": "#dbe2ec", "private": "#78899f"},
    "dark": {"bg": "#10294a", "edge": "#24476f", "box": "#142f56", "fg": "#fafbfe", "sub": "#a9bfdd",
             "accent": "#7cc0ff", "on": "#0b1f38", "line": "#24476f", "private": "#78899f"},
}
JP = "'Hiragino Sans', 'Hiragino Kaku Gothic ProN', 'Noto Sans JP', 'Yu Gothic', Meiryo, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

REPOS_QUERY = """
query($org: String!, $after: String, $privacy: RepositoryPrivacy!) {
  organization(login: $org) {
    repositories(first: 100, after: $after, privacy: $privacy) {
      pageInfo { hasNextPage endCursor }
      nodes { name url isPrivate isArchived isFork pushedAt }
    }
  }
}
"""

PULLS_QUERY = """
query($q: String!, $after: String) {
  search(query: $q, type: ISSUE, first: 100, after: $after) {
    pageInfo { hasNextPage endCursor }
    nodes {
      ... on PullRequest {
        title url mergedAt
        author { __typename login }
        repository { name isPrivate }
      }
    }
  }
}
"""

# ---- 集める ----------------------------------------------------------------


def gql(token: str, query: str, variables: dict, strict: bool = True) -> dict:
    body = json.dumps({"query": query, "variables": variables}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json", "User-Agent": "update-profile"},
    )
    with urllib.request.urlopen(req, timeout=30) as res:
        data = json.load(res)
    if data.get("errors") and strict:
        raise SystemExit("GitHub API がエラーを返しました: " + json.dumps(data["errors"], ensure_ascii=False))
    return data.get("data") or {}


def paginate(token: str, query: str, variables: dict, pick) -> list[dict]:
    items: list[dict] = []
    after = None
    while True:
        page = pick(gql(token, query, {**variables, "after": after}))
        items.extend(n for n in page["nodes"] if n)
        if not page["pageInfo"]["hasNextPage"]:
            return items
        after = page["pageInfo"]["endCursor"]


def collect(org: str, token: str, since: datetime, private_token: str | None = None) -> dict:
    """tests/fixture.json と同じ形にまとめる。非公開の分は private_token があるときだけ読む。"""
    pick_repos = lambda d: d["organization"]["repositories"]  # noqa: E731
    repos = paginate(token, REPOS_QUERY, {"org": org, "privacy": "PUBLIC"}, pick_repos)
    if private_token:
        repos += paginate(private_token, REPOS_QUERY, {"org": org, "privacy": "PRIVATE"}, pick_repos)

    q = f"org:{org} is:pr is:merged merged:>={(since - timedelta(days=1)):%Y-%m-%d}"
    if not private_token:
        q += " is:public"
    pulls = paginate(private_token or token, PULLS_QUERY, {"q": q}, lambda d: d["search"])

    return {"private": bool(private_token), "repos": repos, "pulls": pulls}


# ---- 数える ----------------------------------------------------------------


def parse(iso: str) -> datetime:
    return datetime.fromisoformat(iso.replace("Z", "+00:00"))


def week_start(t: datetime) -> datetime:
    j = t.astimezone(JST).replace(hour=0, minute=0, second=0, microsecond=0)
    return j - timedelta(days=j.weekday())


def window_start(now: datetime) -> datetime:
    return week_start(now) - timedelta(weeks=WEEKS - 1)


def is_bot(author: dict | None) -> bool:
    a = author or {}
    return a.get("__typename") == "Bot" or "[bot]" in (a.get("login") or "")


def counted(repos: list[dict], include_private: bool) -> dict[str, set[str]]:
    live = [r for r in repos if not r["isArchived"] and not r["isFork"] and r["name"] != SELF]
    return {
        "public": {r["name"] for r in live if not r["isPrivate"]},
        "private": {r["name"] for r in live if r["isPrivate"]} if include_private else set(),
    }


def summarize(data: dict, now: datetime) -> dict:
    include_private = bool(data.get("private"))
    names = counted(data["repos"], include_private)
    start = window_start(now)
    this_week = week_start(now)
    public, private = [0] * WEEKS, [0] * WEEKS

    for p in data["pulls"]:
        if is_bot(p.get("author")):
            continue
        t = parse(p["mergedAt"])
        i = (week_start(t) - start).days // 7
        if not 0 <= i < WEEKS:
            continue
        repo = p["repository"]
        if repo["name"] in names["public"] and not repo["isPrivate"]:
            public[i] += 1
        elif repo["name"] in names["private"]:
            private[i] += 1  # 件数だけ。名前もタイトルも持ち出さない

    touched = {"public": 0, "private": 0}
    for r in data["repos"]:
        side = "public" if r["name"] in names["public"] else "private" if r["name"] in names["private"] else None
        if side and r.get("pushedAt") and parse(r["pushedAt"]) >= this_week:
            touched[side] += 1

    return {
        "include_private": include_private,
        "now": now,
        "weeks": [start + timedelta(weeks=i) for i in range(WEEKS)],
        "this_week": this_week,
        "public": public,
        "private": private,
        "touched": touched,
    }


# ---- 文字の整形 ------------------------------------------------------------


def xml(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def mmdd(t: datetime) -> str:
    return f"{t.astimezone(JST):%m/%d}"


# ---- 書く：開発状況 --------------------------------------------------------


def activity_alt(s: dict) -> tuple[str, str]:
    total, pub = sum(s["public"]) + sum(s["private"]), sum(s["public"])
    week = s["public"][-1] + s["private"][-1]
    touched = s["touched"]["public"] + s["touched"]["private"]
    scope = f"（うち公開リポジトリ {pub} 件）" if s["include_private"] else "（公開リポジトリ）"
    stats = (f"開発状況。直近{WEEKS}週にマージした PR は {total} 件{scope}。"
             f"今週は {week} 件。今週更新があったリポジトリは {touched} 件。")
    totals = [a + b for a, b in zip(s["public"], s["private"])]
    weeks = f"週ごとにマージした PR の棒グラフ。{mmdd(s['weeks'][0])} の週から今週までの{WEEKS}週分"
    if total:
        peak = max(range(WEEKS), key=lambda i: (totals[i], i))
        weeks += f"。最も多いのは {mmdd(s['weeks'][peak])} の週の {totals[peak]} 件"
    return stats, weeks + "。"


def svg_stats(s: dict, theme: str) -> str:
    c = PALETTE[theme]
    W, H = 1200, 230
    pub, prv = sum(s["public"]), sum(s["private"])
    tiles = [
        (f"直近{WEEKS}週にマージした PR", pub + prv, (pub, prv),
         "公開リポジトリのみ" if not s["include_private"] else "bot を除く"),
        ("今週マージした PR", s["public"][-1] + s["private"][-1], (s["public"][-1], s["private"][-1]),
         f"{mmdd(s['this_week'])}（月）から"),
        ("今週更新があったリポジトリ", s["touched"]["public"] + s["touched"]["private"],
         (s["touched"]["public"], s["touched"]["private"]), "push があったもの"),
    ]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{xml(activity_alt(s)[0])}">',
        f'  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="{c["bg"]}" stroke="{c["edge"]}"/>',
    ]
    pad, gap = 20, 16
    tw = (W - 2 * pad - 2 * gap) / 3
    for i, (label, n, (a, b), note) in enumerate(tiles):
        x = round(pad + i * (tw + gap), 1)
        tx = x + 24
        out += [
            f'  <rect x="{x}" y="{pad}" width="{tw:.1f}" height="{H - 2 * pad}" rx="10" fill="{c["box"]}"/>',
            f'  <text x="{tx}" y="{pad + 40}" font-family="{JP}" font-size="20" font-weight="700" fill="{c["sub"]}">{xml(label)}</text>',
            f'  <text x="{tx}" y="{pad + 112}" font-family="{MONO}" font-size="68" font-weight="700" fill="{c["accent"]}">{n:,}</text>',
        ]
        if s["include_private"]:
            out.append(f'  <text x="{tx}" y="{pad + 146}" font-family="{JP}" font-size="18" fill="{c["fg"]}">公開 {a:,} · 非公開 {b:,}</text>')
        out.append(f'  <text x="{tx}" y="{pad + 172}" font-family="{JP}" font-size="16" fill="{c["sub"]}">{xml(note)}</text>')
        if s["include_private"] and n:
            bw = tw - 48
            wa = round(bw * a / n, 1)
            out += [
                f'  <rect x="{tx}" y="{pad + 180}" width="{wa}" height="5" fill="{c["accent"]}"/>',
                f'  <rect x="{round(tx + wa, 1)}" y="{pad + 180}" width="{round(bw - wa, 1)}" height="5" fill="{c["private"]}"/>',
            ]
    out.append("</svg>")
    return "\n".join(out) + "\n"


def nice_step(top: int) -> int:
    for step in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000):
        if top / step <= 5:
            return step
    return 10 ** len(str(top))


def svg_weeks(s: dict, theme: str) -> str:
    c = PALETTE[theme]
    W, H = 1200, 400
    totals = [a + b for a, b in zip(s["public"], s["private"])]
    step = nice_step(max(totals) or 1)
    ymax = step * max(1, -(-max(totals) // step))
    x0, x1, base, tall = 96, 1160, 320, 220
    slot = (x1 - x0) / WEEKS
    bar = 46
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{xml(activity_alt(s)[1])}">',
        f'  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="{c["bg"]}" stroke="{c["edge"]}"/>',
        f'  <text x="40" y="54" font-family="{JP}" font-size="22" font-weight="700" fill="{c["fg"]}">週ごとにマージした PR</text>',
    ]
    if s["include_private"]:
        out += [
            f'  <rect x="{x1 - 330}" y="38" width="18" height="18" rx="3" fill="{c["accent"]}"/>',
            f'  <text x="{x1 - 304}" y="54" font-family="{JP}" font-size="18" fill="{c["sub"]}">公開</text>',
            f'  <rect x="{x1 - 230}" y="38" width="18" height="18" rx="3" fill="{c["private"]}"/>',
            f'  <text x="{x1 - 204}" y="54" font-family="{JP}" font-size="18" fill="{c["sub"]}">非公開（件数のみ）</text>',
        ]
    v = 0
    while v <= ymax:
        y = base - tall * v / ymax
        out += [
            f'  <rect x="{x0}" y="{y:.1f}" width="{x1 - x0}" height="1" fill="{c["line"]}"/>',
            f'  <text x="{x0 - 14}" y="{y + 6:.1f}" font-family="{MONO}" font-size="16" fill="{c["sub"]}" text-anchor="end">{v}</text>',
        ]
        v += step
    for i in range(WEEKS):
        x = round(x0 + i * slot + (slot - bar) / 2, 1)
        mid = round(x + bar / 2, 1)
        if totals[i]:
            h_all = round(tall * totals[i] / ymax, 1)
            h_pub = round(tall * s["public"][i] / ymax, 1)
            out += [
                f'  <clipPath id="w{i}"><rect x="{x}" y="{base - h_all}" width="{bar}" height="{h_all}" rx="6"/></clipPath>',
                f'  <g clip-path="url(#w{i})">',
            ]
            if s["private"][i]:
                out.append(f'    <rect x="{x}" y="{base - h_all}" width="{bar}" height="{round(h_all - h_pub, 1)}" fill="{c["private"]}"/>')
            if s["public"][i]:
                out.append(f'    <rect x="{x}" y="{base - h_pub}" width="{bar}" height="{h_pub}" fill="{c["accent"]}"/>')
            out += ["  </g>",
                    f'  <text x="{mid}" y="{base - h_all - 10}" font-family="{MONO}" font-size="18" font-weight="700" fill="{c["fg"]}" text-anchor="middle">{totals[i]}</text>']
        now = i == WEEKS - 1
        out.append(f'  <text x="{mid}" y="{base + 32}" font-family="{MONO}" font-size="17" font-weight="{700 if now else 400}" '
                   f'fill="{c["fg"] if now else c["sub"]}" text-anchor="middle">{mmdd(s["weeks"][i])}</text>')
    out.append(f'  <text x="{x1}" y="{base + 62}" font-family="{JP}" font-size="16" fill="{c["sub"]}" text-anchor="end">週は月曜はじまり（日本時間）。右端が今週。</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


STAMP = re.compile(r"最終更新 \d{4}-\d{2}-\d{2}")


def render_activity(s: dict) -> str:
    stats_alt, weeks_alt = activity_alt(s)
    scope = ("非公開リポジトリは件数のみ集計し、名前や内容は表示していません。" if s["include_private"]
             else "公開リポジトリのみ集計しています。")
    return "\n".join([
        "<picture>",
        '  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">',
        f'  <img src="assets/stats-light.svg" alt="{xml(stats_alt)}" width="100%">',
        "</picture>",
        "<picture>",
        '  <source media="(prefers-color-scheme: dark)" srcset="assets/weeks-dark.svg">',
        f'  <img src="assets/weeks-light.svg" alt="{xml(weeks_alt)}" width="100%">',
        "</picture>",
        "",
        f"<sub>各リポジトリの既定ブランチにマージされた PR の数です（bot によるものを除く）。{scope}"
        f"最終更新 {s['now'].astimezone(JST):%Y-%m-%d}</sub>",
    ])


# ---- README を差し替える ---------------------------------------------------


def replace_block(readme: str, markers: tuple[str, str], block: str) -> str:
    start, end = markers
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if not pattern.search(readme):
        raise SystemExit(f"README に {start} と {end} がありません。")
    return pattern.sub(lambda _: f"{start}\n{block}\n{end}", readme, count=1)


def write_if_changed(path: str, text: str, same=lambda a, b: a == b) -> None:
    old = None
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            old = f.read()
    if old is None or not same(old, text):
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--org", default="nok-Inc-jp")
    p.add_argument("--readme", default="profile/README.md")
    p.add_argument("--assets", help="SVG の出力先（既定は README と同じ階層の assets/）")
    p.add_argument("--fixture", help="GitHub API を呼ばず、この JSON を使う（テスト用）")
    p.add_argument("--now", help="現在時刻の上書き（ISO 8601、テスト用）")
    a = p.parse_args(argv)

    now = datetime.fromisoformat(a.now) if a.now else datetime.now(timezone.utc)
    if a.fixture:
        with open(a.fixture, encoding="utf-8") as f:
            data = json.load(f)
    else:
        token = os.environ.get("GH_TOKEN")
        if not token:
            print("GH_TOKEN が設定されていません。Actions では secrets.GITHUB_TOKEN を渡してください。", file=sys.stderr)
            return 1
        data = collect(a.org, token, window_start(now), os.environ.get("ACTIVITY_TOKEN") or None)

    s = summarize(data, now)
    assets = a.assets or os.path.join(os.path.dirname(a.readme), "assets")
    os.makedirs(assets, exist_ok=True)
    for theme in PALETTE:
        write_if_changed(os.path.join(assets, f"stats-{theme}.svg"), svg_stats(s, theme))
        write_if_changed(os.path.join(assets, f"weeks-{theme}.svg"), svg_weeks(s, theme))

    with open(a.readme, encoding="utf-8") as f:
        new = f.read()
    new = replace_block(new, BLOCKS["activity"], render_activity(s))
    # 日付だけが変わった場合は書き込まない（意味のないコミットを増やさない）
    write_if_changed(a.readme, new, same=lambda x, y: STAMP.sub("", x) == STAMP.sub("", y))
    return 0


if __name__ == "__main__":
    sys.exit(main())
