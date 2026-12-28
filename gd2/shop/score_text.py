"""report.md, worded from the numbers of report.json and nothing else."""

from __future__ import annotations

import time
from collections.abc import Iterable, Sequence
from typing import Any

Record = dict[str, Any]
Number = Sequence[float | None] | None  # [value, low, high]

VERDICT = {"holds_up": "**holds up**", "undecided": "undecided", "falls_short": "**falls short**", "waiting": "cannot be asked yet"}
MEASURE = {"rank": "ranking score", "right": "right twins", "gap": "calibration gap", "lean": "too high (+) or too low (-) by", "log_odds": "extra log-odds"}


def plain(x: Number, digits: int = 3, sign: bool = False) -> str:
    if x is None:
        return "-"
    show = lambda v: f"{v:{'+' if sign else ''}.{digits}f}"  # noqa: E731
    return show(x[0]) if x[1] is None else f"{show(x[0])} ({show(x[1])} to {show(x[2])})"


def percent(x: Number) -> str:
    if x is None:
        return "-"
    return f"{x[0]:.1%}" if x[1] is None else f"{x[0]:.1%} ({x[1]:.1%} to {x[2]:.1%})"


def points(x: Number, sign: bool = False) -> str:
    return plain(x and [None if v is None else 100 * v for v in x], 1, sign)


def table(header: Sequence[str], rows: Iterable[Sequence[Any]]) -> list[str]:
    cells = [[str(x) for x in row] for row in rows]
    if not cells:
        return ["Nothing yet.", ""]
    line = lambda row: "| " + " | ".join(row) + " |"  # noqa: E731
    return [line(list(header)), "|" + "---|" * len(header), *map(line, cells), ""]


def few(row: Record, key: str = "few") -> str:
    return " (few)" if row[key] else ""


def markdown(r: Record) -> str:
    p, names = r["progress"], r["names"]
    out = [f"# {'MOCK report' if r['mock'] else 'Report'}: {p['run']}", ""]
    out += [f"> **{r['notice']}**", ""] if r["notice"] else []
    when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(r["made"]))
    out += [f"Made {when} from {p['scored']:,} test orders. Answers by `{p['model']}`.", "",
            "Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "
            "\"Few\" marks fewer than 30 customers or pairs.", ""]  # fmt: skip
    out += _verdicts(r) + _scores(r, names) + _twins(r, names) + _groups(r, names) + _evidence(r) + _rest(r, names)
    return "\n".join(out).rstrip() + "\n"


def _who(x: Record) -> str:
    return f"{x['pairs']:,}: " + ", ".join(f"{name} {percent(x['right'].get(k))}" for k, name in (("google", "Google"), ("gbm", "GBM")))


def _photos(x: Record) -> str:
    m = x["moved"]
    return (f"{percent(x['right'])} with photos, {percent(x['right_no_photos'])} without. The photos move Google from the wrong customer to the right one in {m['wrong_to_right']:,} "
            f"pairs and from the right one to the wrong one in {m['right_to_wrong']:,}.")  # fmt: skip


PARTNER = {"harmless": "something harmless here", "ended": "something over, and said so", "other_person": "somebody else's problem"}


def _part(x: Record) -> str:
    more = " minus " in x["what"]
    text = (percent(x["value"]) if x["measure"] == "right" and not more else plain(x["value"], 3, more) if x["measure"] in ("rank", "log_odds")
            else f"{points(x['value'], more or x['measure'] == 'lean')} points")  # fmt: skip
    return f"{x['what']}, {x['on']}: {MEASURE[x['measure']]} {text}, n = {x['n']:,}" + (f" of {x['customers']:,} customers" if x["customers"] < x["n"] else "")


def _verdicts(r: Record) -> list[str]:
    out = ["## Verdicts", ""]
    rows = []
    for v in r["verdicts"]:
        ends = [v["note"]] if v["note"] else []
        if v.get("ceiling") and v["ceiling"]["adds"]:
            c = v["ceiling"]
            ends.append(f"What M1 can show is limited: {c['told']:,} of these orders ({percent(c['share'])}) run into something the customer had told. "
                        f"Knowing all of that perfectly adds {plain(c['adds'])} to the ranking score.")  # fmt: skip
        if x := v.get("against_tables"):
            ends.append(f"Beside it, without a say in the verdict: {_part(x)}." + (f" **{x['note']}**" if x["note"] else ""))
        if v["id"] == "M1" and v["verdict"] == "undecided":
            ends.append(x["note"] if (x := v["could_find"]) else "There is no power analysis for this shop, so the smallest difference that could have been found is not known.")
        if v["too_few"]:
            ends.append("Too few customers or pairs for a verdict.")
        if v["mark_met"] == 1 and v["verdict"] == "undecided" and not v["too_few"]:
            ends.append("The mark is met, but not by a contestant that is clearly better than guessing.")
        for x in v.get("by_partner") or ():
            ends.append(f"Hard pairs whose other customer told of {PARTNER[x['key']]}{few(x)}, {_who(x)}.")
            ends += [f"Of these, an agent {'answered' if y['answered'] else 'did not answer'} that it does not stand in the way{few(y)}, {_who(y)}." for y in x.get("by_answer") or ()]
        if x := v.get("both_showed"):
            ends.append(f"These {x['pairs']:,} pairs{few(x)}: {_photos(x)}")
            ends.append("To compare: " + "; ".join(f"{y['what'][0].lower() + y['what'][1:]}, {y['share']:.0%}" for y in v["yardsticks"]) + f" ({v['yardsticks'][0]['source']}).")
        if x := v.get("matching_photos"):
            ends.append(f"Without a say in the verdict: {x['pairs']:,} pairs{few(x)} remain without the {x['left_out']:,} in which a customer's words describe another view than the picture: {_photos(x)}")
        if x := v.get("all_hard"):
            ends.append(f"All {x['pairs']:,} hard pairs told by photo only{few(x)}: {_photos(x)}"
                        + (f" Merely noticing who sent a photo of some circumstance is right in {percent(x['noticing'])} of them." if x.get("noticing") else ""))  # fmt: skip
        if v["products_redrawn"] and v["products_redrawn"]["verdict"] != v["verdict"]:
            ends.append(f"With products redrawn instead of customers: {VERDICT[v['products_redrawn']['verdict']].strip('*')}.")
        if v.get("with_doubt_about_the_weights"):
            ends.append(f"With doubt about the formula's weights: {plain(v['with_doubt_about_the_weights'], 3, True)}.")
        known = ("MOCK: " if r["mock"] else "") + VERDICT[v["verdict"]] + (", so far" if v["provisional"] and v["verdict"] != "waiting" else "")
        rows.append([v["id"], v["question"], known, "<br>".join([*map(_part, v["parts"]), *ends])])
    return out + table(["#", "Question", "Verdict", "Numbers"], rows)


def _scores(r: Record, names: Record) -> list[str]:
    out = []
    for key, title in (("everyday", "Everyday orders"), ("twins", "Twin orders")):
        s = r["scores"][key]
        out += [f"## {title}: {s['n']:,}, of {s['customers']:,} customers", ""]
        if not s["n"]:
            continue
        if s["customers"] < s["n"]:
            out += [f"Orders of one customer are alike, so they tell as much as {s['effective']['true_odds']:,} independent orders would about the true odds, "
                    f"and as {s['effective']['returned']:,} about what came back.", ""]  # fmt: skip
        out += [f"{percent(s['came_back'])} came back. Saying that of every order would give a log loss of {plain(s['log_loss_of_guessing'])}.", ""]
        out += table(["", "Ranking score", "AUROC", "Log loss", "Calibration gap, points", "Too high (+) or low (-), points"],
                     ([names[k], plain(x["rank"]), plain(x["auroc"]), plain(x["log_loss"]), points(x["gap"]), points(x["lean"], True)] for k, x in s["of"].items()))  # fmt: skip
        main = [d for d in r["differences"][key] if {d["a"], d["b"]} <= set(r["contestants"])]
        out += table(["Difference", "Ranking score", "AUROC", "Log loss"],
                     ([f"{names[d['a']]} minus {names[d['b']]}", plain(d["rank"], 3, True), plain(d["auroc"], 3, True), plain(d["log_loss"], 3, True)] for d in main))  # fmt: skip
        risk = r["risk"][key]
        out += ["Share of all returns among the orders rated riskiest, by the true odds:", ""]
        out += table(["", *(f"Riskiest {x:.0%}" for x in risk["shares"])], ([names[k], *map(percent, x["expected"])] for k, x in risk["of"].items()))
    return out


def _twins(r: Record, names: Record) -> list[str]:
    t = r["twins"]
    out = [f"## Twins: {t['pairs']:,} pairs, {t['hard']['pairs']:,} of them hard", "",
           "How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does "
           "guessing give 50%: in the rest, it is enough to notice that the subject came up.", ""]  # fmt: skip
    if t["unsaid"]:
        out += [f"Left out of the hard pairs, of question 4 and of question 7: {t['unsaid']:,} pairs whose other customer told something that is over but never said that it is. "
                "Nobody who reads the shop's records can tell such customers apart.", ""]  # fmt: skip
    parts = {"Hard pairs": t["hard"], "All pairs": t} | {x["title"]: x for x in t["partners"]}
    out += table(["", *(f"{name}{few(x)}, {x['pairs']:,}" for name, x in parts.items())],
                 ([names[k], *(percent(x["right"].get(k)) for x in parts.values())] for k in t["right"]))  # fmt: skip
    out += ["Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.", ""]
    return out + table(["", "Hard pairs", "All pairs"], ([x["title"] + (", clearly above 50%" if x["above_half"] else ""), percent(x["hard"]), percent(x["all"])] for x in t["rules"]))


def _groups(r: Record, names: Record) -> list[str]:
    who = [k for k in r["contestants"] if all(k in g["of"] for g in r["groups"] if g["n"])]
    out = ["## Groups of everyday orders", "", "Ranking score. No verdicts here: with this many groups, some differences look clear by luck.", ""]
    return out + table(["", "Orders", *(names[k] for k in who)],
                       ([g["title"] + few(g), f"{g['n']:,}", *(plain(g["of"][k]["rank"], 2) if g["n"] else "-" for k in who)] for g in r["groups"]))  # fmt: skip


def _evidence(r: Record) -> list[str]:
    out = ["## What the customers told", "",
           "\"Found\" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run "
           "into something told.", ""]  # fmt: skip
    row = lambda x: [x["title"] + few(x), f"{x['n']:,}", percent(x["found"]), f"{x['pairs']:,}", percent(x["right"].get("google")), percent(x["right"].get("gbm"))]  # noqa: E731
    head = ["", "Orders", "Found", "Pairs", "Google right", "GBM right"]
    out += table(head, (row(x) for part in r["told"].values() for x in part))
    out += ["### By circumstance", ""] + table([*head, "False leads", "False alarms"], (row(x) + [x["false_leads"], percent(x["false_alarms"])] for x in r["kinds"]))
    out += ["### The question itself", ""] + table(["", "Orders", "Told", "AUROC", "Found", "False alarms"],
        ([k, f"{x['n']:,}", f"{x['told']:,}", plain(x["auroc"]), percent(x["found"]), percent(x["false_alarms"])] for k, x in r["clash"].items()))  # fmt: skip
    e = r["photos"]["everyday"]
    out += ["### What the photos add", "", f"Everyday orders with a photo in view{few(e)}, {e['n']:,}: ranking score {plain(e['rank'])} with photos, "
            f"{plain(e['rank_no_photos'])} without, difference {plain(e['difference'], 3, True)}.", ""]  # fmt: skip
    out += table(["Twins", "Pairs", "Right with photos", "Right without", "Difference, points"],
                 ([x["title"] + few(x), f"{x['pairs']:,}", percent(x["right"]), percent(x["right_no_photos"]), points(x["difference"], True)] for x in r["photos"]["told"]))  # fmt: skip
    leads = r["false_leads"]
    out += ["### False leads", "", "How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:", ""]
    name = {"any": "any", "ended": "over", "near_miss": "no problem with this product", "misleading": "over or somebody else's",
            "misleading_against_all": "over or somebody else's, against all others", "other_person": "somebody else's", "harmless": "no problem with this product"}  # fmt: skip
    out += table(["", "False leads", "Others", "Google", "GBM", "GBM, tables only"], ([f"{where}, {name[k]}", x["n"], x["without"], *(plain(x["of"].get(k), 2, True) for k in ("google", "gbm", "gbm_tables"))]
                                                                  for where, rows in leads["lift"].items() for k, x in rows.items()))  # fmt: skip
    return out


def _rest(r: Record, names: Record) -> list[str]:
    out = ["## Tokens and time", ""]
    out += table(["Run", "Condition", "Answered", "Blocked", "Failed", "Tokens", "Per request", "Largest", "Seconds"],
                 ([x["run"], x["condition"], f"{x['answered']:,}", x["blocked"], x["failed"], f"{x['tokens']:,}", f"{x['tokens_median'] or 0:,.0f}", f"{x['tokens_most'] or 0:,}",
                   x["seconds_median"] if x["seconds_median"] is not None else "-"] for x in r["use"]))  # fmt: skip
    curve = r["learning_curve"]
    if curve:
        out += ["## Learning curve", "", "Average ranking score of models trained on fewer past orders" + (f". Google: {curve['google']['spearman']:.3f}." if curve["google"] else "."), ""]
        rows = {n: [f"{n:,}"] for n in curve["sizes"]}
        for points in curve["curves"].values():
            for x in points:
                rows[x["n"]].append(f"{x['rank'][0]:.3f}")
        out += table(["Past orders", *(names.get(k, k) for k in curve["curves"])], rows.values())
    out += ["## Examples", "", r["examples"]["rule"], ""]
    out += table(["Group", "Order", "Product", *(names[k] for k in r["contestants"]), "True odds", "Came back"],
                 ([x["group"], x["checkout_id"], x["title"], *(f"{x['said'][k]:.0%}" if k in x["said"] else "-" for k in r["contestants"]), f"{x['said']['true_odds']:.0%}",
                   "yes" if x["returned"] else "no"] for x in r["examples"]["examples"]))  # fmt: skip
    return out
