"""Check the published figures against the raw files, without using build.py.

Run:  python src/check.py
"""
import sys

from checklib import claims, expect, finish, headline, opening, points_match, read


def main():
    """Run every check."""
    head, data = opening()
    rural, urban = read("SH.H2O.BASW.RU.ZS"), read("SH.H2O.BASW.UR.ZS")
    points_match(data, {"rural": (rural, 1), "urban": (urban, 1)})
    expect(max(rural["WLD"]) == 2024, "2024 is the latest year")

    def gap(code, year):
        return urban[code][year] - rural[code][year]

    both = [c for c in data["countries"] if all(y in t.get(c, {}) for t in (rural, urban) for y in (2000, 2024))]
    worst = max(both, key=lambda c: gap(c, 2024))
    expect(set(both) == set(data["gaps"]) and all(abs(gap(c, y) - v) < 0.0501 for c in both for y, v in zip((2000, 2024), data["gaps"][c])), "gaps match the raw files")
    expect(head.pop("widest") == data["countries"][worst]["name"], "the widest gap is the named country")
    headline(head, {
        "first": 2000, "last": 2024, "countries": len(both), "narrowed": sum(gap(c, 2024) < gap(c, 2000) for c in both),
        "africa_rural": rural["SSF"][2024], "africa_urban": urban["SSF"][2024], "africa_gap_before": gap("SSF", 2000), "africa_gap": gap("SSF", 2024),
        "africa_closed": gap("SSF", 2000) - gap("SSF", 2024), "world_rural": rural["WLD"][2024], "world_urban": urban["WLD"][2024],
        "kenya_rural": rural["KEN"][2024], "kenya_urban": urban["KEN"][2024], "widest_before": gap(worst, 2000), "widest_gap": gap(worst, 2024),
    }, dict.fromkeys(head, 0.5001) | {"countries": 0, "narrowed": 0, "africa_gap_before": 0.0501, "africa_gap": 0.0501})
    claims(f"{head['africa_rural']} of every 100 people in villages have basic drinking water, against {head['africa_urban']} of every 100 in towns. "
           f"The gap has closed by only {head['africa_closed']} points since 2000.")
    return finish()


if __name__ == "__main__":
    sys.exit(main())
