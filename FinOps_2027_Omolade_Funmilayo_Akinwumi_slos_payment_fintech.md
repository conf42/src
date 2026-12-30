# SLOs for Payment and Fintech Flows.

A talk at [Conf42 FinOps 2027](https://www.conf42.com/finops2027) by [Omolade Funmilayo Akinwumi](https://www.conf42.com/speaker_Omolade_Funmilayo_Akinwumi) (Senior DevOps Engineer @ MAX), February 4 2027. Page: https://www.conf42.com/FinOps_2027_Omolade_Funmilayo_Akinwumi_slos_payment_fintech

## Abstract

Standard availability SLOs work poorly for payment systems. A checkout API can return a healthy 200 while a customer is debited and never credited, a webhook arrives twice, or a bank timeout leaves a transaction in limbo. By the dashboard, the service is up. By the customer's wallet, it has failed.

This talk shows how to define SLOs for payment and fintech flows that reflect real outcomes. I'll cover how to choose SLIs that measure completed, correct transactions rather than request success rates, and how to account for pending and unknown states, retries, and duplicate or delayed webhooks. I'll explain how to separate failures you control from those of banks and payment gateways, and how to set error budgets and burn-rate alerts that stay meaningful when third parties are flaky. Using [a real payment flow or incident from your own work], I'll show the first SLO that missed the problem and the changes that fixed it.

Attendees will leave with a practical method for turning transaction correctness, reconciliation and settlement into SLIs, and for agreeing on targets with product, finance and leadership.

Key takeaways:

- How to define SLIs around completed, correct transactions instead of HTTP success
- How to handle pending states, retries and third-party failures in error budgets
- How to set burn-rate alerts and targets that product and finance will trust

## How to cite this talk

Omolade Funmilayo Akinwumi, "SLOs for Payment and Fintech Flows.", Conf42 FinOps 2027, February 4 2027. https://www.conf42.com/FinOps_2027_Omolade_Funmilayo_Akinwumi_slos_payment_fintech
