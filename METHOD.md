# Methods for Dubai monthly rent payments

## What the inputs measure

* [Taza’s new-lease percentiles](https://github.com/taza-ae/dubai-rent-and-salary/blob/bd36de02a71ef9071b0d245d818328623277f1db/data/city_rent_percentiles.csv) give annual rent in AED at 19 ranks per size. [Annual tables](https://github.com/taza-ae/dubai-rent-and-salary/blob/bd36de02a71ef9071b0d245d818328623277f1db/data/by_year.csv) verify each quartile, median and latest count. [DLD open records](https://dubailand.gov.ae/en/open-data/) cover new leases of single residential flats starting 1 December 2025 through 30 November 2026. The estimates pool locations and property conditions and may change with late registrations. These aggregates include corporate tenants and contracts outside the plan's eligibility conditions.
* [Dubai Land Department, Monthly Rent Payment](https://dubailand.gov.ae/en/eservices/monthly-rent-payment/) gives the two charges on covered rent and the separate Dubai REST registration figure. The public calculator computes both percentages of the original covered amount and adds them to that principal plus AED 177.50. We reproduce the formula and give **annual** totals including uncovered rent as well. In partial coverage rows the DLD calculator itself covers only the financed amount and applicable charges.
* [Emirates NBD FAQ](https://cdn.emiratesnbd.com/enbd/files/pdf/faq-dld.pdf) questions 3–5 and 7–12 give tenors, the processing fee and VAT, minimum and available credit, partial payments, statement timing and cancellation. [Bank service information](https://www.emiratesnbd.com/en/promotions/uae-debit-rest-rent-installements). Public descriptions checked 26 December 2026. Approval, transaction-specific terms and the displayed charge breakdown govern. Bank fees and Noqodi fees are both included because the DLD explicitly states both apply to the tenant.

## Main table

A row combines `size` (studio, 1br, 2br or 3br), `percentile` (5 to 95 in steps of 5) and `covered_pct` (25, 50, 75 or 100). The 304 scenarios are hypothetical. Adding or averaging them would give no measure of demand or take-up.

Let R be `annual_rent_aed`, s be `covered_pct` divided by 100 and C be `covered_aed` = R × s. All fields ending in `_aed` use dirhams.

| Fields | Calculation |
|---|---|
| `outside_plan_aed` | R − C |
| `bank_fee_aed`, `noqodi_fee_aed` | 0.01C and 0.0095C |
| `dld_fees_aed`, `bank_vat_aed` | 0.0195C and 0.05 × 0.01C |
| `fees_with_bank_vat_aed` | Sum of the preceding two, 0.02C |
| `annual_total_dld_aed`, `annual_total_bank_vat_aed` | R + corresponding fee total + 177.50 |
| `principal_6_aed`, `principal_12_aed` | C ÷ 6 and C ÷ 12, before fees |
| `parity_rent_aed`, `parity_cut_aed` | R ÷ (1 + 0.02s) and R less that reduced rent |

The alternative estimate applies VAT only to the bank fee, leaving Noqodi unchanged. The comparison holds the financed **share** fixed after any discount. Equal registration fees cancel. The formulas do not value payment timing or include deposits, brokerage, utilities, revolving debt, rewards, late charges or early settlement. We use decimal arithmetic, rounding final money values to fils, half up. Displayed instalments and components can differ from totals by fils.

[capacity.csv](capacity.csv) shows the highest published rank at or below each hypothetical principal budget and the next rank above it. Missing ranks mean the cutoff falls outside the grid. Median rent outside the cap is the positive excess over that budget. The cap omits fees and carries no implication of credit approval. [discounts.csv](discounts.csv) uses each median comparison rent, a 0%, 1%, 2%, 3% or 5% price cut and the same four funded shares. Saving equals comparison rent minus reduced rent minus fees including bank VAT.

## Rebuild

Run `python3 build.py --check` in the repository root with Python 3.9 or later and no additional packages. The script checks SHA-256 for each bundled CSV against [sources.json](sources.json), rebuilds the tables and SVGs in memory and compares the bytes. Drop `--check` to write them. Run `python3 notebook.py` for a separate calculation from the release files. [records.json](records.json) preserves the order and values of [data.csv](data.csv), with numbers stored as numbers. Missing values in CSV are empty cells. The source manifest pins the public CSVs by revision and digest. The offline build cannot check subsequent changes to publications or service terms.

## Attribution

Source of the rent aggregates is [Taza](https://taza.ae/), dubai-rent-and-salary, calculated from Dubai Land Department records. Reuse these aggregates and original calculations under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) with attribution and an indication of changes. Official descriptions and bank terms remain with their publishers. Taza’s scenarios carry no endorsement from them.

## Calculator rounding

Edition 1.0.1 keeps amounts as integer fractions until display. Both the selected row and the headline use the same calculation. A half fils rounds away from zero. For AED 90,000, a 0.2% discount, 50% coverage and the displayed 1.95% formula, the AED 180 discount minus AED 875.745 in fees produces a displayed saving of −AED 695.75. The downloadable study tables are unchanged.

Run `node check-fees.cjs` with a current Node.js release to compare the calculator with an independent integer reference across 9,696 combinations of rent, discount, coverage, term and fee basis.
