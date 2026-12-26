"""Rebuild all published research tables and charts offline. Python 3.9+."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET
from decimal import Decimal as D, ROUND_HALF_UP
from itertools import product

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true", help="Compare all outputs without writing")
args = parser.parse_args()
inputs = {}
for entry in json.loads((HERE / "sources.json").read_text(encoding="utf-8")):
    raw = (HERE / entry["file"]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != entry["sha256"]:
        raise ValueError("Source checksum mismatch for " + entry["file"])
    inputs[Path(entry["file"]).stem] = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))


def jsonfile(name, value):
    save(name + ".json", json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False))


def save(name, text):
    data = (text.rstrip() + "\n").encode("utf-8")
    if args.check:
        if (HERE / name).read_bytes() != data:
            raise ValueError(f"Difference in {name}")
        print("Verified", name)
    else:
        (HERE / name).write_bytes(data)


def table(name, rows):
    text = io.StringIO()
    writer = csv.DictWriter(text, list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    save(name + ".csv", text.getvalue())


INK, MUTED, TEAL, ORANGE, RULE = "#10284c", "#49616c", "#077568", "#b64216", "#d5dfdf"
svg = []


def label(x, y, text, size=21, color=INK, weight=400, anchor="start"):
    svg.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" '
               f'font-weight="{weight}" fill="{color}">{escape(str(text))}</text>')


def line(x1, y1, x2, y2, color=RULE, width=1):
    svg.append(f'<path d="M{x1:.2f} {y1:.2f} L{x2:.2f} {y2:.2f}" '
               f'stroke="{color}" stroke-width="{width}" fill="none"/>')


def dot(x, y, color=TEAL, radius=7):
    svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius}" fill="{color}"/>')


def begin(height, section, title, subtitle):
    svg.clear()
    svg.extend([f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 {height}" '
                f'width="1060" height="{height}" role="img" aria-labelledby="title desc">',
                f'<title id="title">{escape(title)}</title><desc id="desc">{escape(subtitle)}</desc>',
                '<rect width="100%" height="100%" fill="#ffffff"/>',
                '<g font-family="Arial, Helvetica, sans-serif">'])
    label(38, 45, "TAZA     /     DUBAI     +     " + section.upper(), 18, TEAL, 700)
    label(38, 98, title, 37, INK, 700)
    label(38, 138, subtitle, 21, MUTED)


def finish(name, height, credit):
    line(38, height - 66, 1022, height - 66)
    label(38, height - 26, "Taza  ·  taza.ae      /      " + credit, 17, MUTED)
    svg.append("</g></svg>")
    text = "\n".join(svg)
    ET.fromstring(text)
    save(name + ".svg", text)


def primary(rows):
    table("data", rows)
    jsonfile("records", rows)


def bar(y, value, maximum, text, start=295, length=563, color=TEAL, h=24):
    assert 0 <= value <= maximum
    line(start, y, start+length, y, "#e6eff1", h)
    line(start, y, start+length*value/maximum, y, color, h)
    label(1018, y+7, text, 21, INK, 700, "end")


BANK, PROCESSOR, TAX = D("0.01"), D("0.0095"), D("0.05")
EJARI = D("177.50")
PUBLISHED = BANK + PROCESSOR
WITH_BANK_VAT = PUBLISHED + BANK*TAX
SIZES = {"studio": "Studio", "1br": "One bedroom", "2br": "Two bedrooms", "3br": "Three bedrooms"}


def money(x):
    return float(D(x).quantize(D("0.01"), rounding=ROUND_HALF_UP))


def estimate(size, p, annual, percent):
    covered = D(annual)*percent/100
    assert covered >= 5000
    official = covered*PUBLISHED
    alternate = covered*WITH_BANK_VAT
    assert alternate == official + covered*BANK*TAX
    factor = WITH_BANK_VAT*percent/100
    parity = D(annual)/(1+factor)
    assert abs(parity + parity*factor - annual) < D("0.000001")
    return dict(size=size, percentile=p, annual_rent_aed=annual, covered_pct=percent,
                covered_aed=money(covered), outside_plan_aed=money(annual-covered),
                bank_fee_aed=money(covered*BANK), noqodi_fee_aed=money(covered*PROCESSOR),
                dld_fees_aed=money(official), bank_vat_aed=money(covered*BANK*TAX),
                fees_with_bank_vat_aed=money(alternate),
                annual_total_dld_aed=money(annual+official+EJARI),
                annual_total_bank_vat_aed=money(annual+alternate+EJARI),
                principal_6_aed=money(covered/6), principal_12_aed=money(covered/12),
                parity_rent_aed=money(parity), parity_cut_aed=money(annual-parity))


rents = {(r["size"], int(r["percentile"])): int(r["aed_year"])
         for r in inputs["city_rent_percentiles"]}
assert len(rents) == 76
latest = {r["size"]: r for r in inputs["by_year"] if r["period_end"] == "2026-11-30"}
assert sum(int(r["contracts"]) for r in latest.values()) == 223035
for size in SIZES:
    for p, field in ((25, "p25"), (50, "median"), (75, "p75")):
        assert rents[size, p] == int(latest[size][field + "_aed_year"])
    assert all(rents[size, p] <= rents[size, p+5] for p in range(5, 95, 5))
rows = [estimate(size, p, rents[size, p], share)
        for size, p, share in product(SIZES, range(5, 100, 5), (25, 50, 75, 100))]
assert len(rows) == 304
assert estimate("2br", 50, 90000, 100)["annual_total_bank_vat_aed"] == 91977.50
primary(rows)

# A principal limit is a scenario. It ignores any card capacity needed for fees.
limits = []
for size, cap in product(SIZES, (20000, 40000, 60000, 80000, 100000, 150000)):
    fits = [p for p in range(5, 100, 5) if rents[size, p] <= cap]
    next_p = max(fits, default=0)+5
    limits.append(dict(size=size, principal_cap_aed=cap,
                       highest_grid_percentile_within_cap=max(fits, default=None),
                       next_percentile_above_cap=next_p if next_p <= 95 else None,
                       median_outside_cap_aed=max(0, rents[size, 50]-cap)))
table("capacity", limits)

# Costs at an agreed discount from the fee-free comparator. Ejari cancels.
savings = []
for size, cut, share in product(SIZES, (0, 1, 2, 3, 5), (25, 50, 75, 100)):
    base = rents[size, 50]
    price = D(base)*(100-cut)/100
    fee = price*WITH_BANK_VAT*share/100
    savings.append(dict(size=size, comparison_rent_aed=base, discount_pct=cut, covered_pct=share,
                        new_rent_aed=money(price), fee_aed=money(fee),
                        saving_after_fee_aed=money(base-price-fee)))
table("discounts", savings)

height = 600
begin(height, "Rent instalments", "What zero interest can cost in fees",
      "Full median annual rent covered, AED  /  New Dubai flat leases, year to November 2026")
for x, color, title in ((39, TEAL, "Bank fee including VAT"), (433, ORANGE, "Noqodi fee as displayed by DLD")):
    line(x, 182, x+29, 182, color, 14)
    label(x+43, 189, title, 20, color, 700)
label(39, 248, "Flat size", 20, MUTED, 700)
label(328, 248, "Rent", 20, MUTED, 700, "end")
label(1017, 248, "Fees", 20, MUTED, 700, "end")
for i, (size, name) in enumerate(SIZES.items()):
    y = 291+62*i
    rent = rents[size, 50]
    a = 372 + float(rent*BANK*(1+TAX))*0.173
    b = 372 + float(rent*WITH_BANK_VAT)*0.173
    label(39, y+7, name, 21, INK, 700)
    label(328, y+7, f"{rent:,}", 21, MUTED, anchor="end")
    line(372, y, a, y, TEAL, 28)
    line(a, y, b, y, ORANGE, 28)
    label(1017, y+7, f"{rent*WITH_BANK_VAT:,.0f}", 22, INK, 700, "end")
finish("chart", height, "Dubai Land Department and Emirates NBD   •   Scenario including VAT on the bank fee only   •   Ejari excluded")

height = 613
begin(height, "Partial payment", "How much rent stays outside the plan?",
      "Two-bedroom median of AED 90,000  /  Principal only  /  Year to November 2026")
for x, color, title in ((38, TEAL, "Covered by card"), (334, ORANGE, "Paid separately")):
    line(x, 182, x+29, 182, color, 14)
    label(x+44, 189, title, 20, color, 700)
label(38, 248, "Covered", 20, MUTED, 700)
label(1015, 248, "Fees in AED", 20, MUTED, 700, "end")
for i, r in enumerate(t for t in rows if t["size"]=="2br" and t["percentile"]==50):
    y = 294+63*i
    label(38, y+7, str(r["covered_pct"])+"%", 22, INK, 700)
    x = 182
    for key, color in (("covered_aed", TEAL), ("outside_plan_aed", ORANGE)):
        value = r[key]
        if value:
            end = x+value/90000*640
            line(x, y, end, y, color, 40)
            label((x+end)/2, y+7, f"{value:,.0f}", 20, "#ffffff", 700, "middle")
            x = end
    label(1015, y+7, f'{r["fees_with_bank_vat_aed"]:,.0f}', 22, INK, 700, "end")
finish("split", height, "DLD and Emirates NBD   •   Fee estimate includes VAT on bank fee   •   Ejari and deposits excluded")

height = 625
begin(height, "Negotiating the rent", "What remains of a rent discount?",
      "Savings versus AED 90,000 paid without plan fees  /  Full discounted rent on the card")
for tick in (-2000, -1000, 0, 1000, 2000, 3000):
    y = 369-tick*0.059
    line(151, y, 1008, y, INK if tick == 0 else RULE, 2 if tick == 0 else 1)
    label(129, y+7, f"{tick:,}", 18, MUTED, anchor="end")
for i, r in enumerate(t for t in savings if t["size"]=="2br" and t["covered_pct"]==100):
    x = 234 + 172*i
    value = r["saving_after_fee_aed"]
    y = 369-value*0.059
    color = TEAL if value >= 0 else ORANGE
    line(x, 369, x, y, color, 92)
    label(x, y-12 if value>=0 else y-9, f"{value:+,.0f}", 20, color if value>=0 else "#ffffff", 700, "middle")
    label(x, 535, str(r["discount_pct"])+"% cut", 19, INK, 700, "middle")
finish("discount", height, "DLD and Emirates NBD   •   Savings in AED after both fees and VAT on bank fee   •   Same Ejari cost")
