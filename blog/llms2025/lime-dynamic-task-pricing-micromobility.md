# Moving a scooter two blocks shouldn't pay like a rush-hour rescue

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/llms2025/lime-dynamic-task-pricing-micromobility

In short: Kaan Tas, General Manager at Lime, at Conf42 LLMs 2025 on replacing flat task prices with AI-driven dynamic pricing for micromobility operations.

Moving an e-scooter two blocks in a quiet area and retrieving a broken one from a congested city centre at rush hour are not the same job, yet flat pricing pays them the same. That example anchors Kaan Tas's Conf42 Large Language Models 2025 talk. Tas, General Manager at Lime, explained why fixed prices for street-based tasks like rebalancing bikes and scooters inflate costs and leave urgent work undone, and how AI-driven dynamic pricing addresses it.

The talk is short, about ten minutes by Tas's own estimate, and stays at the level of the pricing model's inputs and logic rather than the code behind it.

## A fast-growing industry that still has to make money

Tas came to micromobility via construction, hospitality startups and AI-driven property investment, which may explain why he frames everything in operational terms. Cities are adding bike lanes and backing shared mobility, and he cites a market projection of roughly fourfold growth by 2033. Growth doesn't mean profit, though. He lists four industry problems: limited parking infrastructure, vehicles piling up in low-demand areas, high operational costs from manual logistics decisions, and static pricing that ignores real conditions. Pricing, he argues, is the easiest lever to pull.

## Why flat prices fail

Set the price too high and costs inflate; too low and tasks go unfulfilled because workers won't take them. His four specific failures of fixed pricing: it ignores real-time labour availability, so you overpay when workers are plentiful and get delays when they're scarce; it doesn't vary by location, so some workers reject low-paid tasks while others are overpaid for easy ones; it ignores task density, so areas that urgently need redistribution get no extra attention; and it doesn't react to weather, traffic or events.

## The inputs: density, workers, urgency, conditions

The AI model he describes prices each task from four signals. Task density: a backlog in an area raises payouts to attract workers there. Worker availability: few workers means higher prices to balance supply. Time sensitivity: urgent jobs, such as pulling a scooter out of a no-parking zone, pay more so they get done fast. Environmental conditions: weather, traffic and city events that change the real cost of the work.

The process runs in four steps: collect real-time task, worker and citywide data; forecast demand with machine learning; adjust prices automatically; and learn from outcomes to refine the strategy.

## Borrowing from Uber and Amazon

Tas explicitly compares the approach to Uber's surge pricing, which raises fares when rider demand outpaces available drivers and adjusts for hotspots like airports and stadiums and for bad weather. He also points to Amazon's dynamic pricing on demand, competitor prices and inventory. The difference here is that the price is paid to a workforce, not charged to a customer, which turns surge logic into a tool for getting operational work done at the lowest cost that still gets it picked up.

The abstract mentions a Lime example where AI cut warehouse task costs by more than 20%; the recorded talk keeps to the model's logic and doesn't walk through that result in detail.

## Who should watch

Operations and product people running gig-style task marketplaces, whether that's fleet rebalancing, deliveries or field service. It's a short primer on the inputs to dynamic task pricing; engineers looking for modelling details won't find them here.

## Related Conf42 talks

- [Building Resilient AI Pricing Platforms: Engineering Real-Time Decision Systems at Scale](https://www.conf42.com/Platform_Engineering_2025_Amaresh_Sahoo_pricing_decision_time) by Amaresh Sahoo at Conf42 Platform Engineering 2025.
- [Transforming Fleet Management with AI, IoT, and Kubernetes](https://www.conf42.com/Cloud_Native_2025_Vamsi_Anumolu_fleet_iot_optimization) by Vamsi Anumolu at Conf42 Cloud Native 2025.
- [Last-Mile Delivery: The Power of Cloud Computing and IoT](https://www.conf42.com/Cloud_Native_2025_Maimoon_Saleem_logistics_optimization_efficiency) by Maimoon Saleem at Conf42 Cloud Native 2025.

[Watch Kaan Tas's talk](https://www.conf42.com/Large_Language_Models_LLMs_2025_Kaan_Tas_task_pricing_costs) or the [YouTube recording](https://youtu.be/-DU_QBkK_Yg).

## Watch the talk

[AI-Driven Task Pricing: Reducing Costs in Micromobility Operations](https://www.conf42.com/Large_Language_Models_LLMs_2025_Kaan_Tas_task_pricing_costs) at Conf42 Large Language Models (LLMs) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
