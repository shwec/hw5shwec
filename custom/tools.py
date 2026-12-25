from functools import cache

cycles = [
    "Viking PSV Stuttgart Brugge Bodo Atletico Fenerbahce Villarreal MU Bayern Betis Arsenal Sabah Napoli".split(),
    "Feyenoord Galatasaray PSG Como Barcelona Sporting City Lens Liverpool Inter Slovan Lille Roma AEK Dortmund Villa Slavia Porto LASK Real Shakhtar Leipzig".split()
]

pts = [
    [7, 5, 7, 9, 7, 8, 9, 9, 8, 8, 13, 11, 3, 7],
    [3, 10, 14, 13, 15, 11, 10, 6, 12, 9, 0, 7, 6, 4, 13, 10, 4, 9, 7, 18, 7, 7]
]

p = {}
for c, a in zip(cycles, pts):
    p.update(zip(c, a))

opp = {0: 3, 1: 1, 3: 0}

games = {}
for c in cycles:
    for i, t in enumerate(c):
        a, b = c[i - 1], c[(i + 1) % len(c)]
        if i % 2 == 0: a, b = b, a
        games[t] = [a, b]

def get(c, s, sgn, fix):
    @cache
    def f(i, a, start):
        if i == len(c): return 0 if a == start else 100
        ans = 100
        t = c[i]
        u = c[(i + 1) % len(c)]
        for b in opp:
            if (t, u) in fix and fix[t, u] != b: continue
            add = (p[t] + a + b - s) * sgn > 0
            ans = min(ans, add + f(i + 1, opp[b], start))
        return ans

    return min(f(0, a, a) for a in opp)

def ucl(team: str, results: dict[str, int]) -> str:
    """Возможные места команды в ЛЧ по очкам. results - фиксированные исходы матчей, например {"MU Bayern": 3}. Для списка команд team = '?'."""
    if team not in p:
        return "\n".join(f"{t}: {a}, {b}" for t, (a, b) in games.items())

    fix = {}
    for match, z in results.items():
        pair = match.split()
        if len(pair) != 2 or z not in opp: return "неверный ввод"
        a, b = pair
        if b not in games.get(a, []): return "нет матча " + match
        if (a, b) in fix and fix[a, b] != z: return "результаты несовместны"
        fix[a, b], fix[b, a] = z, opp[z]

    a, b = games[team]
    ans = [f"{team}: {a}, {b} | очки | границы места"]
    for x in (3, 1, 0):
        for y in (3, 1, 0):
            if fix.get((team, a), x) != x or fix.get((team, b), y) != y: continue
            d = fix.copy()
            d[team, a], d[a, team] = x, opp[x]
            d[team, b], d[b, team] = y, opp[y]
            s = p[team] + x + y
            l = 1 + sum(get(c, s, 1, d) for c in cycles)
            r = 36 - sum(get(c, s, -1, d) for c in cycles)
            ans.append(f"{x} {y} | {s} | {l}-{r}")

    return "\n".join(ans)