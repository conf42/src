# Old Data, Smaller Bill: Cutting PostgreSQL Storage by 75-80%

A talk at [Conf42 FinOps 2027](https://www.conf42.com/finops2027) by [Sramakrishnakurapati-arch](https://www.conf42.com/speaker_Sramakrishnakurapatiarch) (Database Administrator @ CaprusIT Inc., Frisco, Texas, USA), February 4 2027. Page: https://www.conf42.com/FinOps_2027_Sramakrishnakurapatiarch_postgresql_storage_data

## Abstract

Time-series data is often stored at the same cost whether it is a minute or several years old. On a large telematics platform, I designed age-based TimescaleDB compression that saved 75-80% of storage.

This session explains how to find similar savings: measure what is growing, learn how data is queried as it ages, set compression and retention rules with the business, and check that performance still meets its targets.

FinOps and engineering teams will leave with a shared set of questions for turning data retention into a clear cost decision.

## How to cite this talk

Sramakrishnakurapati-arch, "Old Data, Smaller Bill: Cutting PostgreSQL Storage by 75-80%", Conf42 FinOps 2027, February 4 2027. https://www.conf42.com/FinOps_2027_Sramakrishnakurapatiarch_postgresql_storage_data
