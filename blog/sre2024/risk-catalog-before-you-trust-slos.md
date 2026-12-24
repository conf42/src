# Before you trust your SLO, price your risks in bad minutes

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/risk-catalog-before-you-trust-slos

In short: Jaiprakash Pherwani (Tata Consultancy Services) at Conf42 SRE 2024 on testing SLOs against a risk catalog of bad minutes per year

An SLO is a promise, and most teams never check whether their architecture can keep it. Jaiprakash Pherwani, Offerings Lead at Tata Consultancy Services, used his Conf42 SRE 2024 talk to show how to answer that with a risk catalog: list what can go wrong, estimate how long it takes to detect and repair, convert each risk into bad minutes per year, and compare the total against your error budget.

"Risks are very, very vital for any SRE," Pherwani said at Conf42 SRE 2024. The talk is short and practical, built around the risk analysis approach from Google's SRE material, which is the right place to start if your SLOs were picked by gut feel.

## Are your SLOs realistic?

He opens with an application made of services, each with sub-services, and a list of uncomfortable questions. Is detection and alerting in place? Can the architecture deliver the response times and user experience you promised? What happens when the underlying cloud infrastructure disappears for a moment? Is there auto-healing? If a release breaks something, can you roll back?

Risk analysis is how you answer them. It covers dependencies, capacity, monitoring, operations and release processes, and measures each risk by mean time to detect (MTTD), mean time to repair (MTTR), the percentage of users affected, and how often it happens (MTBF).

## What goes into a risk catalog?

A risk catalog is a structured list of every risk per service, built by brainstorming across teams: developers, system engineers and cloud architects. It should span infrastructure and software and include SLIs, MTTD, MTTR and MTBF. Two inputs matter most. Map the customer journey (in a retail example: browse the catalogue, pick a product, add to cart, check out, ship) and note which services each step touches. And mine your history: "Past incidents give you a lot of data to define and include it in your risk catalog."

The sample catalog he walks through, credited to Google's SRE playbook, shows how concrete it gets:

| Risk | MTTD | MTTR | Bad mins/year |
|---|---|---|---|
| Config mishap reduces capacity, causing overload | 30 min | 120 min | 91 |
| New release breaks a small set of requests, unnoticed for a day | 1,440 min | 40 min | 120 |
| Operator accidentally deletes the database, restore from backup | 5 min | 510 min | 129 |
| Cloud provider regional VM/network outage | 2 min | 30 min | 16 |

Each row also carries the share of users affected (20% for the config mishap, 100% for the database deletion) and the time between failures, which gives incidents per year. The database deletion is rare, about once every four years, but its 510-minute restore makes it the most expensive risk on the list. The numbers start as estimates and get refined as production incidents add real data.

## Which risks can you accept?

Rank the risks by bad minutes and compare them against the error budget. The slides use three bands. Red risks cannot be accepted: a single occurrence would exceed the error budget for one risk. Amber risks should not be accepted, since they are major consumers of the budget, though you might live with a hard-to-fix amber risk by fixing some cheaper green ones to buy budget back. Green risks are acceptable: in aggregate they don't push you over budget, though fixing them adds headroom for the unexpected.

The output is a decision list: is the SLO achievable given these risks, how will you reach it, and which engineering work goes first because it removes an unacceptable risk. That last part is where product management may need to approve the extra engineering effort.

Rating also points at the levers. Better observability, log ingestion and log management shrink time to detect; automation shrinks time to repair; more stable releases stretch the time between failures.

## Where does chaos engineering fit?

As the calibration tool. Estimates of MTTD and MTTR are guesses until you inject faults (infrastructure, application, network) and measure how long detection and recovery actually take. Chaos experiments also surface blind spots: risks nobody would have written down. Feed those back into the catalog, re-rank, and adjust the SLOs and the engineering plan.

## Who should watch

SREs and service owners setting their first SLOs, or inheriting ones nobody can justify. It is a brisk walkthrough of a method rather than a deep case study, and the slides make a good template to copy into a spreadsheet.

## Related Conf42 talks

- Ricardo Castro on [SLOs for event-based systems](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Ricardo_Castro_slos_eventbased_navigating), from the same event.
- Hareesh Iyer on [practical chaos engineering](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Hareesh_Iyer_chaos_engineering_practical), from the same event.
- Evgenii Korneev on [SRE habits for teams without an SRE team](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Evgenii_Korneev_resilient_teams_blueprint).

[Watch Jaiprakash Pherwani's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Jaiprakash_Pherwani_manage_service_risk)

[Watch the talk on YouTube](https://youtu.be/fLlI72gv-k0).

## Watch the talk

[Manage service reliability by managing risk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Jaiprakash_Pherwani_manage_service_risk) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
