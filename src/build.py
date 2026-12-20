"""Turn the raw World Bank files into the results tables and the dashboard data.

Run from anywhere:  python src/build.py
"""
import pandas as pd

import worldbank as wb

RURAL, URBAN = "SH.H2O.BASW.RU.ZS", "SH.H2O.BASW.UR.ZS"
FIRST, LAST = 2000, 2024


def gaps(rural, urban, people):
    """Town minus village, then and now, for countries with all four figures."""
    table = pd.DataFrame({"country": people["name"], "rural_then": rural[FIRST], "urban_then": urban[FIRST],
                          "rural": rural[LAST], "urban": urban[LAST]}).reindex(people.index).dropna()
    table["gap_then"] = table["urban_then"] - table["rural_then"]
    table["gap"] = table["urban"] - table["rural"]
    return table


def main():
    """Build everything."""
    rural, urban = wb.load(RURAL), wb.load(URBAN)
    people = wb.countries(RURAL)
    table = gaps(rural, urban, people)
    worst = table.loc[table["gap"].idxmax()]
    gap = urban.loc["SSF"] - rural.loc["SSF"]
    head = {
        "first": FIRST, "last": LAST, "countries": len(table), "narrowed": int((table["gap"] < table["gap_then"]).sum()),
        "africa_rural": round(rural.loc["SSF", LAST]), "africa_urban": round(urban.loc["SSF", LAST]),
        "africa_gap_before": round(float(gap[FIRST]), 1), "africa_gap": round(float(gap[LAST]), 1), "africa_closed": round(gap[FIRST] - gap[LAST]),
        "world_rural": round(rural.loc["WLD", LAST]), "world_urban": round(urban.loc["WLD", LAST]),
        "kenya_rural": round(rural.loc["KEN", LAST]), "kenya_urban": round(urban.loc["KEN", LAST]),
        "widest": worst["country"], "widest_before": round(worst["gap_then"]), "widest_gap": round(worst["gap"]),
    }
    wb.write_table("gaps", table.round(1).rename_axis("code").reset_index())
    wb.publish(6, head, {"rural": rural, "urban": urban}, people, gaps={c: [round(r["gap_then"], 1), round(r["gap"], 1)] for c, r in table.iterrows()})
    return table


if __name__ == "__main__":
    main()
