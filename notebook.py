import csv
from decimal import Decimal as D

with open("data.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 304
for row in rows:
    if (row["size"], row["percentile"], row["covered_pct"]) == ("2br", "50", "100"):
        rent = D(row["annual_rent_aed"])
        fee = rent * (D("0.01") * D("1.05") + D("0.0095"))
        assert fee == D(row["fees_with_bank_vat_aed"]) == 1800
        discounted = rent * D("0.98")
        saving = rent - discounted * D("1.02")
        assert saving == 36
        print("Fees including VAT on bank fee, AED", fee)
        print("Saving with 2% discount, AED", saving)
        break
else:
    raise ValueError("Missing two-bedroom median")
