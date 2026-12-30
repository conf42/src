# Duplicate charges and reconciliation drift: where billing money leaks and how to measure it

A talk at [Conf42 FinOps 2027](https://www.conf42.com/finops2027) by [Al Tikhonou](https://www.conf42.com/speaker_Al_Tikhonou) (Hands-on CTO & Principal Engineer @ Abriss), February 4 2027. Page: https://www.conf42.com/FinOps_2027_Al_Tikhonou_duplicate_reconciliation_billing

## Abstract

Most billing losses don't come from one big mistake. They come from small duplicates and small mismatches that nobody counts. A retried request charges twice. A switch exports the same call record again. One pipeline deduplicates inside each shard and misses the copies that landed in different shards. At the end of the month the totals don't match the counterparty's, and finance spends days working out why.

I've spent a lot of my career on high-load billing in telecom and fintech, and I wrote two open-source reference projects around exactly this. cdr_billing rates wholesale VoIP call records and treats deduplication as part of billing correctness, not cleanup. high-volume-billing-example is a Go hot path where the end-of-call request is idempotent and the PostgreSQL writes are duplicate-safe.

The talk covers:

- where duplicates enter a billing pipeline, and what each one costs
- exact dedup vs Bloom filters, and why that choice should come from measurement
- duplicates that cross shard boundaries
- idempotent request handling so retries don't charge or refund twice
- reconciliation as a report: matched rows, variances, rows missing on each side, with a defined tolerance and decimal rounding instead of floating point
- the cost side: compute spent on dedup and reconciliation, and why a slow reconciliation is useless in practice

In one committed example, 49,923 rated rows were compared with a counterparty file: 48,882 matched within tolerance, 528 were variances, and there were rows missing on both sides. The numbers are synthetic, but the shape of the report is what a finance team needs.

## How to cite this talk

Al Tikhonou, "Duplicate charges and reconciliation drift: where billing money leaks and how to measure it", Conf42 FinOps 2027, February 4 2027. https://www.conf42.com/FinOps_2027_Al_Tikhonou_duplicate_reconciliation_billing
