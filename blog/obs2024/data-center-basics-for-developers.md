# Your SLA lives on a diesel generator - a data center tour for developers

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/obs2024/data-center-basics-for-developers

In short: Egor Karitskiy (Wildberries) at Conf42 Observability 2024 on why developers of critical systems need to know power, cooling and connectivity

Plenty of architecture diagrams end at three instances behind a load balancer. At Conf42 Observability 2024, Egor Karitskiy, Head of IT Infrastructure at Wildberries, takes developers one floor further down, into the data center itself, and argues that how much of it you need to understand depends on how critical your system is. "The more critical system is, the deeper infrastructure awareness should be", he said at Conf42 Observability 2024.

It's a short, deliberately introductory tour from someone who has run critical infrastructure for more than 15 years, including an infrastructure transformation at a large European bank before the marketplace job. If you have never stood in a data hall, it fills a real gap. If you have racked servers yourself, you'll mostly enjoy the free-cooling enthusiasm.

## What is infrastructure awareness?

His analogy: picking where to host a system is like picking a daycare for your child. You could choose the cheapest or the closest, but a responsible parent checks. Egor's team calls the equivalent infrastructure awareness: understanding the engineering and IT systems under the product layer.

How deep you go scales with criticality. A pet project on your laptop can fail at no cost but your evening. A back-office lunch-ordering app down for a week is inconvenient. A customer-facing marketplace going down can put the business itself at risk. For anything in the last category, stopping at several instances where the rest take the load isn't enough. You need to know where the servers and virtual servers actually run, which cloud provider is involved, how old the hardware is, what quality of data center hosts it, and in which country and region. Many root causes of critical failures, he points out, live at that level: racks, servers, connectivity.

## Data centers are measured in kettles

The three pillars are electricity, cooling and connectivity. Fire suppression, physical access control and automation matter, but in his framing they're optional; without the three pillars a data center is useless.

Capacity is measured in power, not floor space or rack count, which Egor likes to put in kettles. Small data centers go up to 3 MW, medium ones 3 to 10 MW, large ones beyond 10. One megawatt powers about 200 homes. Hyperscalers such as Amazon, Google and Meta build at gigawatt scale.

Power flows like a tree: high-voltage lines from the grid, transformers down to medium and then low voltage, a primary distribution panel, UPS units that carry the load during grid failures, busbars over the racks with hanging outlets, and diesel generators that take over in a long outage and can run for months if fuelled.

## Every watt becomes heat

His trick question for the audience is what all that electricity is used for. The answer: "Electricity is 100% transformed into heat and to nothing else." So the cooling plant is the other half of the bill.

He walks through the options. Air conditioning, the most common, works like the units at home, only bigger. Chillers move heat out with water and are more efficient but harder to install and maintain. Adiabatic cooling evaporates water in chambers or mats, usually as a supplement. The exotic end includes Peltier elements and underwater data centers like Microsoft's Project Natick.

His favourite is free cooling: push outside air through the IT equipment and do nothing else. Warm day? Move more air. It needs only fans and the outdoors, which makes it one of the most energy-efficient methods there is.

## Can PUE go below 1?

Free cooling also gives some of the best power usage effectiveness (PUE), the ratio of total facility energy to the energy that reaches IT equipment, ideally 1.0 and never quite reached. You can measure it instantaneously or as an annual average, and many companies, in Egor's words, "worship pue as a sacred animal".

Below 1? Only if you switch from energy to money. A few data centers in the US and Europe sell their waste heat as hot water to nearby towns, and in money terms their PUE drops under 1.

He ends in the data hall: racks, units, ports and drive slots on the front for the engineers. And GPUs. A GPU node is physically small but draws a lot of power and produces just as much heat, so AI capacity forces data centers to upgrade both electrical and cooling infrastructure.

## Who should watch

Developers and architects of critical systems who have never asked where their servers physically sit, and SREs who want the vocabulary to question a hosting provider. It's a primer, not a design guide.

## Related Conf42 talks

- Ashok Jonnalagadda on [AI in data center operations](https://www.conf42.com/DevOps_2025_Ashok_Jonnalagadda_ai_datacenter_operations) at Conf42 DevOps 2025.
- Neel Shah on [green and sustainable software](https://www.conf42.com/DevOps_2024_Neel_Shah_green_sustainable_software) at Conf42 DevOps 2024.
- Preetham Vemasani on [dynamic resource allocation and cloud cost efficiency](https://www.conf42.com/Observability_2024_Preetham_Vemasani_dynamic_resource_allocation) at the same event.

[Watch Egor Karitskiy's talk](https://www.conf42.com/Observability_2024_Egor_Karitskiy_data_developers_insights)

[Watch the talk on YouTube](https://youtu.be/CkXgKuPtHZI).

## Watch the talk

[Understanding Data Center Engineering Systems: A Concise Guide for Developers. Key Insights to Consider](https://www.conf42.com/Observability_2024_Egor_Karitskiy_data_developers_insights) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
