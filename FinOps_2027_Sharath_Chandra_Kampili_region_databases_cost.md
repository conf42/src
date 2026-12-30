# The Price of Surviving a Region: Cost vs. Resilience in Databases That Span Regions

A talk at [Conf42 FinOps 2027](https://www.conf42.com/finops2027) by [Sharath Chandra Kampili](https://www.conf42.com/speaker_Sharath_Chandra_Kampili) (Staff Enterprise Architect @ Amazon Web Services), February 4 2027. Page: https://www.conf42.com/FinOps_2027_Sharath_Chandra_Kampili_region_databases_cost

## Abstract

"We need to survive a region outage." It's one of the most expensive sentences anyone can say in a cloud architecture meeting, and it's usually said before anyone has looked at what it will cost.

For a distributed database, that one decision quietly sets a lot of numbers. How many copies of your data you keep. How many nodes you run and how big they are. Which regions they live in. How much you pay every month to move data between regions. And how much slower every write gets for your users, every day, even when nothing is broken.

Most teams make this choice once, early, based on a gut feeling. Then they live with the bill for years.

In this talk I put real numbers on it. Using Terraform and a real CockroachDB deployment, I build the same application three different ways and compare them honestly:

Design 1: Survive a zone failure within one region. The cheapest option, and often enough.

Design 2: Survive a full region failure. More copies, more regions, more cross region traffic.

Design 3: A mixed design, where only the data that truly needs region level protection gets it, and everything else stays cheaper and faster.

For each design I show the monthly infrastructure cost, the cross region data transfer charges that most teams underestimate, read and write latency from different parts of the world, and how the cluster behaves when a zone or region actually goes down.

I also cover the cost traps I see most often: overprovisioning every region equally when traffic isn't equal, paying for global data that only one region ever reads, and shrinking a cluster to save money in a way that leaves it unable to survive the next maintenance window.

You will leave with a simple framework for putting a price on resilience, so the next time someone says "we need to survive a region," you can answer with a number. The Terraform code and cost model are public so you can run them against your own workload.

## How to cite this talk

Sharath Chandra Kampili, "The Price of Surviving a Region: Cost vs. Resilience in Databases That Span Regions", Conf42 FinOps 2027, February 4 2027. https://www.conf42.com/FinOps_2027_Sharath_Chandra_Kampili_region_databases_cost
