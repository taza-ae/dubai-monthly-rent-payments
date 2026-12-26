# Dubai monthly rent payments. What does zero interest cost?

Apply DLD’s two percentage fees to the same agreed amount, then show a second estimate with VAT on the bank fee. Test four coverage shares at 19 rent percentiles for each of four flat sizes.

### Main table · 304 rows

Field | Type | Definition
---|---|---
| `size` | string | Ejari flat size group |
| `percentile` | integer | Rank within the size distribution, 5 to 95 |
| `annual_rent_aed` | integer | Annualised rent at that percentile, AED |
| `covered_pct` | integer | Share of rent put on the plan, % |
| `covered_aed` | number | Rent principal covered, AED |
| `outside_plan_aed` | number | Remaining rent, AED |
| `bank_fee_aed` | number | Bank processing fee before VAT, AED |
| `noqodi_fee_aed` | number | Noqodi charge as displayed by DLD, AED |
| `dld_fees_aed` | number | Sum of both displayed fees, AED |
| `bank_vat_aed` | number | 5% VAT on the bank fee, AED |
| `fees_with_bank_vat_aed` | number | Displayed fees plus VAT on bank fee, AED |
| `annual_total_dld_aed` | number | All rent plus displayed fees and one Ejari registration, AED |
| `annual_total_bank_vat_aed` | number | All rent plus fees, VAT on bank fee and one Ejari registration, AED |
| `principal_6_aed` | number | Average monthly principal over six instalments, AED |
| `principal_12_aed` | number | Average monthly principal over twelve instalments, AED |
| `parity_rent_aed` | number | Reduced rent matching fee-free comparison at the same coverage share, bank VAT included, AED |
| `parity_cut_aed` | number | Discount from comparison rent needed for parity, AED |

A blank CSV field or JSON null denotes missing or inapplicable data. [All tables and columns](tables.json) · [Method and definitions](METHOD.md)
