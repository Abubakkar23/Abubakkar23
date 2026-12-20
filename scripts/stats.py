"""Draws assets/stats.svg from live GitHub data. Needs GITHUB_TOKEN. Run daily by the workflow."""
import json
import os
import urllib.request

from build import BG, BLUE, LINE, MINT, MUTED, OUT, TEXT, VIOLET, panel, save, text

USER = "Abubakkar23"
MARKUP = {"HTML", "CSS", "SCSS"}  # page styling would drown out the programming languages
QUERY = """query($user: String!) { user(login: $user) {
  followers { totalCount }
  repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
    totalCount nodes { stargazerCount languages(first: 10) { edges { size node { name } } } } }
  contributionsCollection { contributionCalendar { totalContributions
    weeks { contributionDays { contributionCount } } } } } }"""


def main():
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"user": USER}}).encode(),
        headers={"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "profile-stats"})
    with urllib.request.urlopen(request, timeout=30) as response:
        reply = json.load(response)
    if "errors" in reply:
        raise SystemExit(reply["errors"])
    user = reply["data"]["user"]
    repos = user["repositories"]
    calendar = user["contributionsCollection"]["contributionCalendar"]

    sizes = {}
    for repo in repos["nodes"]:
        for edge in repo["languages"]["edges"]:
            if edge["node"]["name"] in MARKUP:
                continue
            sizes[edge["node"]["name"]] = sizes.get(edge["node"]["name"], 0) + edge["size"]
    total = sum(sizes.values()) or 1
    top = sorted((i for i in sizes.items() if i[1] >= total * 0.01), key=lambda item: -item[1])[:5]

    body = panel(900, 300)
    numbers = [(calendar["totalContributions"], "contributions this year"), (repos["totalCount"], "public repositories"),
               (sum(r["stargazerCount"] for r in repos["nodes"]), "stars"), (user["followers"]["totalCount"], "followers")]
    for i, (number, label) in enumerate(n for n in numbers if n[0]):
        x = 28 + i * 190
        body += f'<rect x="{x}" y="24" width="174" height="86" rx="12" fill="{BG}" stroke="{LINE}"/>'
        body += text(x + 18, 70, f"{number:,}", 34, BLUE, 700) + text(x + 18, 94, label, 12, MUTED)

    # language donut
    colours = [BLUE, VIOLET, MINT, "#ffd37a", "#ff8f9b"]
    turned = 0.0
    for i, (name, size) in enumerate(top):
        share = size / total * 100
        body += (f'<circle cx="490" cy="75" r="42" fill="none" stroke="{colours[i]}" stroke-width="13" pathLength="100" '
                 f'stroke-dasharray="{max(share - .8, .5):.1f} 100" stroke-dashoffset="{-turned:.1f}" transform="rotate(-90 490 75)"/>')
        turned += share
        y = 36 + i * 21
        body += f'<circle cx="575" cy="{y - 4}" r="5" fill="{colours[i]}"/>' + text(590, y, name, 13, TEXT)
        body += text(866, y, f"{share:.0f}%", 13, MUTED, 400, 'text-anchor="end"')

    # weekly activity as a smooth area
    weeks = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in calendar["weeks"]][-52:]
    peak = max(weeks) or 1
    points = [(28 + i * 844 / (len(weeks) - 1), 268 - 108 * count / peak) for i, count in enumerate(weeks)]
    line = f"M{points[0][0]:.1f} {points[0][1]:.1f}"
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        middle = (x1 + x2) / 2
        line += f" C{middle:.1f} {y1:.1f} {middle:.1f} {y2:.1f} {x2:.1f} {y2:.1f}"
    body += text(28, 142, "WEEKLY ACTIVITY, LAST 12 MONTHS", 11, MUTED, 600)
    body += f'<linearGradient id="a" x1="0" x2="0" y1="0" y2="1"><stop stop-color="{BLUE}" stop-opacity=".45"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></linearGradient>'
    body += f'<path d="M28 268H872" stroke="{LINE}"/><path d="{line} L872 268 L28 268Z" fill="url(#a)"/>'
    body += f'<path class="d" d="{line}" fill="none" stroke="url(#g)" stroke-width="2.5" pathLength="100"/>'
    style = ".d{stroke-dasharray:100;animation:dr 2.5s ease-out}@keyframes dr{from{stroke-dashoffset:100}}"
    OUT.mkdir(exist_ok=True)
    save("stats.svg", 900, 300, f"GitHub stats: {calendar['totalContributions']} contributions in the last year", body, style)


if __name__ == "__main__":
    main()
