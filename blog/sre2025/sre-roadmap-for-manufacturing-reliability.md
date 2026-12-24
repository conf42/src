# Factories can run SRE too, with SLOs on the assembly line

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/sre2025/sre-roadmap-for-manufacturing-reliability

In short: Kumar Nayan at Conf42 SRE 2025 on bringing SLOs, observability and a four-phase rollout to manufacturing, from PLCs on the shop floor to the cloud.

A robotic welding station can have an SLO. That's the premise of Kumar Nayan's talk at Conf42 Site Reliability Engineering 2025: the practices Google built for web services (service level objectives, observability, blameless incident culture) transfer to manufacturing, provided you treat the factory as one stack running from PLCs on the shop floor to analytics in the cloud. He pairs the argument with an automotive case study and a four-phase rollout plan.

It's a structured half-hour talk aimed at people who'll have to sell SRE to plant managers as much as engineers.

## The reliability crisis is a firefighting habit

Nayan starts with the cost of the status quo, citing research that an hour of unplanned downtime can cost upward of $260,000 across industries, before counting backlogs, late deliveries and lost trust. He blames three habits: break-fix maintenance that waits for failure, operational data scattered across legacy and modern systems with no unified view, and uptime metrics that look fine on paper while hiding constant small disruptions. His line for it is building a resilient vessel instead of patching leaks in a sinking ship.

## One stack from PLC to cloud

The holistic model is the key idea. Manufacturing reliability spans four layers: shop floor systems (PLCs, HMIs, robotics and machine controllers, each with its own protocols and timing), edge computing such as manufacturing execution systems running near the line, core infrastructure (on-prem servers, databases and networks handling everything from batch scheduling to MRP), and cloud services hosting analytics, digital twins and multi-plant enterprise apps.

Each layer needs aligned, measured reliability goals. His example: if a cloud digital twin predicts machine failures from real-time feeds, those feeds need their own uptime SLO, because when the feed fails, predictive maintenance silently stops working. Reliability stops being an engineering problem or an IT problem and becomes a shared objective.

## Observability as a pyramid

He presents monitoring as four layers: comprehensive data collection from PLCs, edge devices, server logs and cloud apps at the base; real-time dashboards showing overall equipment effectiveness, machine states and SLO compliance; contextual correlation, such as tying a slowing robotic arm to an upstream jam sensor or an out-of-spec batch of raw material; and predictive analytics on vibration, temperature, throughput and cycle times at the top. The practical payoff is scheduling a maintenance window when a machine trends out of tolerance instead of waiting for it to break.

Three manufacturing-specific patterns come out of this: reliability for industrial control systems that can't simply be patched or rebooted, so they get redundancy and protocol-aware monitoring instead; a framework that unifies OT and IT observability and accountability; and digital twins as a safe place to simulate failures and train incident response.

## An automaker's numbers

The case study is an unnamed automotive manufacturer that defined SLOs for robotic welding, paint shops and final assembly, its three repeat trouble spots, and consolidated sensor, controller and enterprise data into one dashboard. He reports mean time to recovery down 62%, unplanned downtime down by around 45 to 47%, and an estimated $3.2 million a year saved. He calls the cultural shift the biggest outcome: management began tracking how reliably output was achieved, not just how much was produced.

## Four phases, and the obstacles

The rollout runs assess (inventory, pain points, baselines), pilot (one or two critical systems, an SLO such as 99% or 99.9% uptime, monitoring and incident response), scale (more lines, automation, cross-functional OT/IT teams), then optimise (machine learning and digital twins for prediction). The challenges are honest ones: machines 20 to 50 years old with no telemetry, which need industrial gateways, protocol converters and retrofitted sensors; picking metrics that reflect real production goals, which needs operations, maintenance and quality in the room; and long-tenured staff sceptical of a new methodology. He frames it as a marathon, not a sprint.

## Who should watch

SREs moving into industrial or IoT companies, OT engineers who keep hearing the word SLO, and anyone building the business case for observability on a factory floor.

## Related Conf42 talks

- Nikunj Karoliya on [platform engineering lessons from automotive manufacturing](https://www.conf42.com/Platform_Engineering_2025_Nikunj_Karoliya_complex_automotive_manufacturing).
- Muruga Angamuthu on [AI-driven predictive maintenance in manufacturing](https://www.conf42.com/MLOps_2025_Muruga_Angamuthu_transforming_manufacturing_ai).
- Vinoth Manamala on [AI-powered digital twins for smart manufacturing](https://www.conf42.com/Cloud_Native_2025_Vinoth_Manamala_digital_twins_manufacturing).

[Watch Kumar Nayan's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Kumar_Nayan_ensuring_manufacturing_reliability)

[Watch the talk on YouTube](https://youtu.be/d_pl7xtIzSQ).

## Watch the talk

[Ensuring Manufacturing Reliability: Strategic SRE Roadmaps for Digital Transformation](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Kumar_Nayan_ensuring_manufacturing_reliability) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
