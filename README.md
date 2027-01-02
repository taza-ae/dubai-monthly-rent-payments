<p align="center"><a href="https://taza.ae/research/studies/dubai-monthly-rent-payments/?utm_source=github&utm_medium=referral&utm_campaign=dubai-monthly-rent-payments&utm_content=cover"><img src="cover.jpg" alt="On AED 90,000 of rent covered in full, Dubai Land Department’s calculator formula gives AED 1,755 in fees. Including the VAT on the bank fee specified by Emirates NBD brings the estimate to AED 1,800, before separate Ejari registration." width="100%"></a></p>

# Dubai monthly rent payments. What does zero interest cost?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25669639.svg)](https://doi.org/10.5281/zenodo.25669639) &nbsp; **Rent starts from December 2025 to November 2026 · Terms checked 26 December 2026** · [Read the study on Taza](https://taza.ae/research/studies/dubai-monthly-rent-payments/) · [Research library](https://taza.ae/research/studies/)

**[Try the interactive comparison](https://taza.ae/research/desk/dubai-monthly-rent-payments/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-monthly-rent-payments) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

**A 2% rent discount on a Dubai flat at AED 90,000 sounds like a saving of AED 1,800. Put the reduced rent on the monthly payment plan through Dubai REST and, under the fee calculation that includes VAT on the bank charge, just AED 36 of that saving survives.**

The reason is in the small gap between two numbers. The Dubai Land Department’s calculator applies fees of 1.95% to the amount covered. The Emirates NBD FAQ also specifies VAT on the bank’s processing fee. Including that line takes the estimate to 2.00% of the covered amount. With a discount the fees apply to a smaller sum, so a 2% cut and a 2% charge almost cancel.

We tested both calculations at 76 points on Dubai’s new-lease rent distributions, from studios to three-bedroom flats. For each rent we put a quarter, half, three quarters or all of it on the plan. The [304 scenarios](data.csv) show the fees, the amount still payable outside the plan and the discount that would bring the total back to the rent offered without payment fees.

![Full coverage of the four median annual rents gives fees of AED 880, 1,300, 1,800 and 2,960 when VAT on the bank fee is included.](chart.svg)

## The cost of splitting a payment

Take a two-bedroom flat at AED 90,000 a year. That was the median of 60,859 new two-bedroom Ejari lease lines starting from December 2025 through November 2026. Suppose the landlord agrees to take the whole amount through Monthly Rent Payment.

| Item on AED 90,000 | DLD calculator formula | Including bank fee VAT |
|---|---:|---:|
| Emirates NBD processing fee, 1% | 900.00 | 900.00 |
| Noqodi fee, 0.95% | 855.00 | 855.00 |
| VAT at 5% on the AED 900 bank fee | — | 45.00 |
| **Total payment fees** | **1,755.00** | **1,800.00** |
| Separate Dubai REST Ejari registration | 177.50 | 177.50 |
| **Rent, fees and registration** | **91,932.50** | **91,977.50** |

All figures are AED. The [DLD service page](https://dubailand.gov.ae/en/eservices/monthly-rent-payment/) applies the bank and Noqodi fees to the same transaction value and says the tenant pays both. They add together. Neither fee is a percentage of the other. The registration fee sits outside the transaction amount.

The [Emirates NBD FAQ, question 4](https://cdn.emiratesnbd.com/enbd/files/pdf/faq-dld.pdf) describes a 0% interest plan with a one-time processing fee of 1% plus 5% VAT. We show that addition separately because the published DLD calculator formula does not add it as a separate line. We leave Noqodi at the displayed rate in both columns. The sources do not establish a further tax amount for that line in this calculation.

The AED 45 difference is a way to reconcile the two published descriptions. It cannot establish what will appear on a particular card statement. The payment screen, the bank’s Key Facts Statement and the terms for the approved transaction determine the actual cost. The figures here reflect the public pages checked on 26 December 2026.

## How much of the rent needs to go on the card?

That depends on the agreement with the landlord. The [bank’s FAQ, questions 7 to 10](https://cdn.emiratesnbd.com/enbd/files/pdf/faq-dld.pdf) describes an option to combine payment methods. The landlord has to offer the service first. An eligible tenant can then cover an agreed portion by card and pay the balance separately. The landlord gets the amount covered upfront.

At AED 90,000, putting half on the card cuts the modelled fee with bank VAT from AED 1,800 to AED 900. It also leaves AED 45,000 for the tenant and landlord to settle another way. That balance changes the practical meaning of the monthly figure.

![At a fixed annual rent of AED 90,000, increasing the covered share from 25% to 100% raises the fee estimate from AED 450 to AED 1,800.](split.svg)

| Rent on plan | Covered AED | Outside plan AED | Monthly principal over 6 payments | Over 12 payments | Fees with bank VAT |
|---|---:|---:|---:|---:|---:|
| 25% | 22,500 | 67,500 | 3,750 | 1,875 | 450 |
| 50% | 45,000 | 45,000 | 7,500 | 3,750 | 900 |
| 75% | 67,500 | 22,500 | 11,250 | 5,625 | 1,350 |
| 100% | 90,000 | 0 | 15,000 | 7,500 | 1,800 |

Look at the two routes to **AED 7,500 a month**. One covers half the rent in six payments and leaves the other half outside the plan. The other covers everything over twelve payments. The second costs twice as much in processing fees because it covers twice the principal. The fee percentages used here are the same across tenors.

A four-cheque agreement on AED 90,000, split evenly, would mean four rent payments of AED 22,500. A tenant comparing that arrangement with the card plan needs both the total and the dates. A deposit, a sum paid separately by cheque and a card repayment can fall in the same month. The security deposit cannot be rolled into this service under the DLD description.

## What if the card can cover AED 60,000?

A principal budget of AED 60,000 would cover the median studio rent in full. It would fall AED 5,000 short of the one-bedroom median, AED 30,000 short of the two-bedroom median and AED 88,000 short of the three-bedroom median.

| Flat size | Annual median | Highest published rank at or below AED 60,000 | Next published rent above it |
|---|---:|---:|---:|
| Studio | 44,000 | 85th at 58,000 | 90th at 62,000 |
| One bedroom | 65,000 | 40th at 60,000 | 45th at 63,000 |
| Two bedrooms | 90,000 | 15th at 59,000 | 20th at 65,000 |
| Three bedrooms | 148,000 | Below the first rank shown | 5th at 63,999 |

The [capacity table](capacity.csv) repeats this exercise for six budgets from AED 20,000 to AED 150,000. It uses the published rent observations in steps of five percentiles. For a three-bedroom flat, for instance, the first point is already above AED 60,000. We cannot infer the number of cheaper leases from that observation alone.

The budget here covers principal alone. Available credit, applicable fees, the bank’s assessment and the agreement with the landlord can all affect the amount a tenant can actually place on the plan. The bank gives AED 5,000 as the minimum transaction for conversion. All 304 study scenarios clear that minimum. The lowest scenario is a quarter of AED 26,000, or AED 6,500.

## What discount would pay for the fees?

A direct comparison starts with two offers on the same flat. In the first the annual rent is AED 90,000, paid without plan charges. In the second the landlord offers a lower annual rent and receives it through the card service. Holding registration and all other costs equal, the second offer breaks even at about **AED 88,235** using the bank VAT calculation.

Divide AED 90,000 by 1.02. The difference from AED 90,000 is AED 1,764.71, or about 1.96% of the original offer. The fee then applies to the reduced price. With the DLD calculator formula alone the equivalent discount is about 1.91%.

![A 1% discount still leaves AED 882 of extra cost. A 2% discount leaves AED 36 of savings and 5% leaves AED 2,790.](discount.svg)

| Discount offered | Revised annual rent | Fees with bank VAT | Saving after fees |
|---|---:|---:|---:|
| None | 90,000 | 1,800 | −1,800 |
| 1% | 89,100 | 1,782 | −882 |
| 2% | 88,200 | 1,764 | +36 |
| 3% | 87,300 | 1,746 | +954 |
| 5% | 85,500 | 1,710 | +2,790 |

A negative saving means the second offer costs more. The [discount comparisons](discounts.csv) change both the rent reduction and the share covered. If the agreed share stays at half of the revised rent, the fee in the second calculation becomes 1% of that rent. A discount of about AED 891 then brings the two offers level.

This is a comparison of nominal annual totals. It gives no value to keeping money longer, assumes the same registration charge either way and excludes rewards, penalties, early settlement, changes in commission or deposit and other card activity. The lease data show no evidence about the discounts landlords might agree to for a particular payment method.

## Questions before comparing offers

**Will the first card bill equal the principal divided by twelve?** The bank says the first instalment typically appears on the second statement after booking and includes applicable one-time processing fees. The amount in our monthly columns is principal divided evenly over the term. It cannot predict a statement balance or due date.

**Does a six-month plan halve the fees?** Holding the amount covered constant, the two published percentage charges produce the same total in our six- and twelve-month examples. The principal repaid each month doubles over six months. The bank’s terms, including any charges for early settlement, still matter.

**How representative are these rents?** The [Taza rent selection](https://github.com/taza-ae/dubai-rent-and-salary/blob/bd36de02a71ef9071b0d245d818328623277f1db/METHOD.md) uses 223,035 new single-home residential flat lease lines in the four size groups. It takes the annualised amount recorded by Dubai Land Department. Renewals, villas and shared rooms are outside the sample. These historical rents give the examples scale. The records include tenants who may be ineligible and cannot tell us who has used the service.

The [method and data dictionary](METHOD.md) explain both calculations and how to reproduce the tables. These scenarios provide information only. They carry no assurance of approval or financial recommendation.

## بالعربية

<p dir="rtl" lang="ar">عند تقسيط إيجار سنوي كامل قدره ٩٠ ألف درهم عبر تطبيق دبي ريست، تبلغ رسوم البنك ونقودي معاً ١٬٧٥٥ درهماً وفق معادلة حاسبة دائرة الأراضي والأملاك. ويذكر بنك الإمارات دبي الوطني أن رسمه يخضع لضريبة قيمة مضافة بنسبة ٥٪. وعند إضافة ٤٥ درهماً على رسم البنك وحده، يصبح التقدير ١٬٨٠٠ درهم، وتُدفع رسوم تسجيل إيجاري بصورة منفصلة.</p>

<p dir="rtl" lang="ar">إذا وافق المالك على خفض الإيجار بنسبة ٢٪ إلى ٨٨٬٢٠٠ درهم، ثم قُسّط المبلغ كله، يتبقى وفر قدره ٣٦ درهماً مقارنة بدفع ٩٠ ألف درهم من دون رسوم التقسيط، وفق الحساب الذي يشمل الضريبة على رسم البنك. أما تقسيط نصف الإيجار الأصلي فقط فيخفض الرسوم التقديرية إلى ٩٠٠ درهم ويترك ٤٥ ألف درهم للسداد بطريقة أخرى. ويتوقف استخدام الخدمة على موافقة المالك والأهلية الائتمانية وشروط البنك عند تأكيد العملية.</p>

## What is in this release

How much would instalments cost at your rent and what discount would offset the fees? [Open the tool](https://taza-ae-dubai-data-desk.static.hf.space/dubai-monthly-rent-payments/explore.html) to change the inputs, download the selected rows or share the comparison. The [complete kit](https://taza-ae-dubai-data-desk.static.hf.space/dubai-monthly-rent-payments/dubai-monthly-rent-payments.zip) includes an offline copy in `explore.html`.

**Main table · 304 rows** · [CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field definitions](DATA-DICTIONARY.md) · [Schema](datapackage.json)

- [capacity.csv](capacity.csv) · 24 rows
- [discounts.csv](discounts.csv) · 80 rows

### Reproduce the analysis

Run `python3 build.py --check` from the extracted folder. [METHOD.md](METHOD.md) describes the inputs, requirements and checks. The [notebook](study.ipynb) works with the local tables. Run `python3 notebook.py` for the same calculation in a terminal.

### Charts and syndication

[High-resolution PNG](chart.png) · Editable SVGs · [Chart](chart.svg) · [Discount](discount.svg) · [Split](split.svg)

[Download the story metadata](story.json) for the key result, scope, limitations and attribution. Use the following HTML to publish a chart with a credit and a link to the interactive version.

```html
<iframe title="Dubai monthly rent payments. What does zero interest cost?" src="https://taza.ae/research/desk/dubai-monthly-rent-payments/embed.html" width="100%" height="720" loading="lazy" referrerpolicy="no-referrer" style="border:0"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/dubai-monthly-rent-payments/">Taza Research (taza.ae)</a> · Dubai monthly rent payments. What does zero interest cost?<br>Data from Dubai Land Department · Ejari and Monthly Rent Payment · Emirates NBD.</p>
```

> [Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-monthly-rent-payments/), “Dubai monthly rent payments. What does zero interest cost?” v1.0.1. Data from Dubai Land Department · Ejari and Monthly Rent Payment · Emirates NBD. https://doi.org/10.5281/zenodo.25669639

[Data and artwork terms](NOTICE.md) · [Software licence](LICENSE) · [Citation](CITATION.cff) · [File checksums](SHA256SUMS)

### Related Taza studies

- [When does Dubai rent stop covering the mortgage?](https://github.com/taza-ae/dubai-rent-vs-mortgage)
- [How many project units did Dubai finish per 1,000 residents added?](https://github.com/taza-ae/dubai-completions-and-population)
- [Taza Data Desk · all studies and downloads](https://taza-ae-dubai-data-desk.static.hf.space/)
