# Half the AWS bill, same product: what a small SaaS team actually changed

A talk at [Conf42 FinOps 2027](https://www.conf42.com/finops2027) by [Asharib Ahmed](https://www.conf42.com/speaker_Asharib_Ahmed) (Founding Software Engineer @ Strictly Boring), February 4 2027. Page: https://www.conf42.com/FinOps_2027_Asharib_Ahmed_aws_bill_saas

## Abstract

At Metal, a US SaaS for venture-fundraising intelligence, our AWS bill had grown faster than our customer base. A small engineering team with no FinOps function cut it by about 50% while keeping 99.9% uptime. No magic tool: we right-sized ECS and Fargate services that were sized "just in case", fixed autoscaling that scaled up fast and never down, moved batch work off always-on capacity, deleted storage and databases nobody owned, and put cost next to latency on the dashboards engineers already watched.

This is an honest experience report: what each change saved relative to the others, what broke along the way, and the one cultural change that mattered most — making cost an engineering metric, not a finance surprise. You leave with a one-afternoon checklist to find the same waste in your own account, plus a short section on applying the same habits to LLM spend.

## How to cite this talk

Asharib Ahmed, "Half the AWS bill, same product: what a small SaaS team actually changed", Conf42 FinOps 2027, February 4 2027. https://www.conf42.com/FinOps_2027_Asharib_Ahmed_aws_bill_saas
