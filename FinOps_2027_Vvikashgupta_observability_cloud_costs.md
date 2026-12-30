# Scaling Observability While Cutting Cloud Costs: From $80K to Under $10K per Month

A talk at [Conf42 FinOps 2027](https://www.conf42.com/finops2027) by [Vvikashgupta](https://www.conf42.com/speaker_Vvikashgupta) (Engineering Lead @ Netskope), February 4 2027. Page: https://www.conf42.com/FinOps_2027_Vvikashgupta_observability_cloud_costs

## Abstract

As cloud-native systems grow, observability becomes essential for maintaining reliability and understanding production behavior. However, the cost of collecting, transporting, and processing telemetry can grow rapidly, turning observability into a significant cloud infrastructure expense.

In this talk, I will share a real-world case study from Netskope, where I led engineering initiatives to scale a large distributed observability platform while substantially reducing its infrastructure costs.

As telemetry volume increased, Google Cloud Pub/Sub costs reached approximately $70,000–$80,000 per month. Rather than simply reducing monitoring coverage or limiting telemetry collection, we focused on improving the efficiency of the telemetry ingestion pipeline.

I will explain how we redesigned parts of the ingestion path using gzip compression and backend API changes to reduce data transfer overhead and improve cost efficiency. These changes brought sustained Pub/Sub costs below $10,000 per month while telemetry volume continued to increase.

The talk will explore the engineering trade-offs involved, how we approached cost optimization without compromising observability, and the importance of measuring infrastructure costs alongside system scale and operational requirements.

Attendees will learn practical techniques for identifying cost drivers in telemetry pipelines, evaluating compression and ingestion strategies, and making observability architecture decisions that balance cost, scalability, and reliability.

The goal is to demonstrate how FinOps principles can be applied directly by engineering teams to build more cost-efficient cloud infrastructure without sacrificing operational visibility.

## How to cite this talk

Vvikashgupta, "Scaling Observability While Cutting Cloud Costs: From $80K to Under $10K per Month", Conf42 FinOps 2027, February 4 2027. https://www.conf42.com/FinOps_2027_Vvikashgupta_observability_cloud_costs
