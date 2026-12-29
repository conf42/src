# Latency budgets in CI: failing the build when a green API gets slow

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Al Tikhonou](https://www.conf42.com/speaker_Al_Tikhonou) (Principal QA & Performance Engineer @ Findpet), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Al_Tikhonou_latency_ci_build

## Abstract

A functional API test passes as long as the endpoint answers correctly. It says nothing about time, so an endpoint that used to reply in 40 ms can take 120 ms after a change and the build stays green.

This talk shows how I add latency and error-rate budgets to CI with two small open-source tools. pytest-sla adds p95, p99, error-rate and availability budgets to existing pytest API tests and fails the test with the breached threshold and a per-endpoint table. api-sla-gate is a GitHub Action driven by a YAML file: status, header, JSON path and JSON Schema checks plus SLA budgets, with one sticky pull request comment updated on every run.

I'll also cover the part that decides whether these gates survive contact with a team: picking budgets from a measured baseline, requiring a minimum number of samples before a percentile means anything, and accepting that noisy CI runners catch big regressions better than small ones.

I'll finish with email and SMS checks for sign-up and password-reset flows, which functional tests usually skip.

## How to cite this talk

Al Tikhonou, "Latency budgets in CI: failing the build when a green API gets slow", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Al_Tikhonou_latency_ci_build
