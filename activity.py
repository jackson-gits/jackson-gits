import json, os, urllib.request

USER = "jackson-gits"
KEYS = ["totalCommitContributions", "totalPullRequestReviewContributions",
        "totalIssueContributions", "totalPullRequestContributions"]

def fetch():
    q = '{user(login:"%s"){contributionsCollection{%s contributionCalendar{totalContributions}}}}' % (USER, " ".join(KEYS))
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q}).encode(),
                                 {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"]})
    c = json.load(urllib.request.urlopen(req))["data"]["user"]["contributionsCollection"]
    return [c[k] for k in KEYS], c["contributionCalendar"]["totalContributions"]

def draw(v, total):
    s = sum(v) or 1
    com, rev, iss, prs = [100 * x / s for x in v]
    m = max(com, rev, iss, prs) or 1
    cx, cy, R = 390, 165, 110
    r = lambda p: 6 + (R - 6) * p / m
    pts = [(cx - r(com), cy), (cx, cy - r(rev)), (cx + r(iss), cy), (cx, cy + r(prs))]
    poly = " ".join("%.1f,%.1f" % p for p in pts)
    dots = "".join('<circle cx="%.1f" cy="%.1f" r="4" fill="#fff" stroke="#39d353" stroke-width="2"><animate attributeName="r" values="4;6;4" dur="2s" begin="%ss" repeatCount="indefinite"/></circle>' % (x, y, i / 2) for i, (x, y) in enumerate(pts))
    def label(x, y, p, name):
        return '<text x="%d" y="%d" fill="#e6edf3" font-size="15">%d%%</text><text x="%d" y="%d" fill="#8b949e" font-size="13">%s</text>' % (x, y, round(p), x, y + 18, name)
    head = "" if total is None else '<text x="24" y="32" text-anchor="start" fill="#e6edf3" font-size="14">%d contributions in the last year</text>' % total
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 340" font-family="-apple-system,Segoe UI,sans-serif" text-anchor="middle">'
            '<rect width="780" height="340" rx="14" fill="#0d1117"/>' + head +
            '<path d="M280 165H500M390 55V275" stroke="#39d353" stroke-width="2"/>'
            '<polygon points="%s" fill="#39d353" fill-opacity=".45" stroke="#39d353" stroke-width="2">'
            '<animate attributeName="fill-opacity" values=".3;.65;.3" dur="3s" repeatCount="indefinite"/></polygon>' % poly + dots +
            label(230, 162, com, "Commits") + label(390, 24, rev, "Code review") +
            label(550, 162, iss, "Issues") + label(390, 300, prs, "Pull requests") + "</svg>")

if __name__ == "__main__":
    open("activity.svg", "w").write(draw(*fetch()))
