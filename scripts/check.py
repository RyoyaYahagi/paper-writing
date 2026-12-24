import sys
import re
import csv
import json
import difflib
from pathlib import Path
from collections import Counter


def read(path):
    return Path(path).read_text(encoding="utf-8-sig")


def diff(a, b):
    old, new = read(a), read(b)

    if old == new:
        if not old.strip():
            raise ValueError("empty input")
        return 0

    x = old.splitlines(True)
    y = new.splitlines(True)

    matcher = difflib.SequenceMatcher(
        None, x, y, autojunk=False
    )

    for tag, i, j, k, m in matcher.get_opcodes():
        if tag != "equal":
            print(json.dumps(
                [tag, i + 1, x[i:j], k + 1, y[k:m]],
                ensure_ascii=False
            ))

    rx = r"[+\-−]?\d+(?:[.,]\d+)*(?:[eE][+\-]?\d+)?%?"

    p, q = (
        Counter(re.findall(rx, t))
        for t in (old, new)
    )

    print(json.dumps(
        {"removed": p - q, "added": q - p},
        ensure_ascii=False
    ))

    return 1


def rows(path, allowed):
    data = {}

    for row in csv.reader(
        read(path).splitlines(),
        delimiter="\t"
    ):
        if (
            len(row) < 2
            or not row[0].strip()
            or row[0] in data
            or row[1] not in allowed
        ):
            raise ValueError(row)

        data[row[0]] = row[1]

    if not data:
        raise ValueError("empty file")

    return data


def score(key, judged):
    g = rows(key, {"M", "I", "N"})
    r = rows(
        judged,
        {"hit", "clear", "wrong", "hold"}
    )

    if g.keys() != r.keys():
        raise ValueError(
            sorted(g.keys() ^ r.keys())
        )

    bad = {
        i for i in g
        if g[i] != "N"
    }

    hit = {
        i for i in r
        if r[i] == "hit"
    }

    if hit - bad:
        raise ValueError(
            sorted(hit - bad)
        )

    wrong = {
        i for i in r
        if r[i] == "wrong"
    }

    miss = bad - hit
    normal = len(g) - len(bad)

    def ratio(n, d):
        return n / d if d else None

    print(json.dumps(dict(
        recall=ratio(
            len(hit), len(bad)
        ),
        precision=ratio(
            len(hit), len(hit) + len(wrong)
        ),
        fpr=ratio(
            len(wrong - bad), normal
        ),
        hold=ratio(
            list(r.values()).count("hold"),
            len(g)
        ),
        missed=sorted(miss),
        major=sorted(
            i for i in miss
            if g[i] == "M"
        ),
        wrong=sorted(wrong),
        pending=sorted(
            i for i in r
            if r[i] == "hold"
        )
    )))

    return int(bool(
        miss or wrong or "hold" in r.values()
    ))


if __name__ == "__main__":
    if (
        len(sys.argv) != 4
        or sys.argv[1] not in ("diff", "score")
    ):
        sys.exit(
            "usage: check.py diff BEFORE AFTER "
            "| score KEY JUDGED"
        )

    sys.exit({
        "diff": diff,
        "score": score
    }[sys.argv[1]](*sys.argv[2:]))
