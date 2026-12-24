# Cloud sanity is transparency, simplicity and no lock-in

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/cloud2025/predictable-cloud-bills-qumulus

In short: Qumulus developer relations engineer Denish Tomar at Conf42 Cloud Native 2025 on taming surprise cloud bills with transparent, predictable pricing.

The scariest cloud alert is the one that arrives at the end of the month as an invoice. At Conf42 Cloud Native 2025, Denish Tomar, a developer relations engineer at Qumulus, told a short, personal story about cloud chaos, and argued that the fix is less about new tooling than about three properties you should demand from any cloud setup: transparency, simplicity and flexibility.

Honest scope up front: this is a brief, light talk from a vendor's DevRel, and the solution it presents is Qumulus's own pricing model. Watch it for the framing and the questions it gives you to ask your provider, not for implementation detail.

## The small update that wasn't

Denish opens with a scene most of us have lived. You push what you think is a tiny change, and within minutes your Slack lights up like New Year's Eve fireworks. Then the real damage turns up weeks later on the bill. His description of cloud billing as a mystery novel where you never know the ending will land with anyone who has tried to explain a spike to finance.

His conclusion from that morning is the useful sentence of the talk: the cloud itself isn't the problem, the way we manage it is.

## Three things to demand

From there he boils cloud sanity down to three requirements:

- **Transparency**: know exactly what you are paying for. His restaurant line is a good one; you wouldn't order from a menu with no prices, so why accept it from a cloud?
- **Simplicity**: cut configuration complexity. Complexity, he says, doesn't make you smarter, it just makes troubleshooting harder. Think flat-pack furniture without the manual.
- **Flexibility**: no vendor lock-in. No provider should own your infrastructure choices, so keep your options open.

None of these is new, but they make a decent checklist when you're evaluating a platform or reviewing your current one. If you can't say what a workload costs per month, or how you would move it, you're missing at least two of the three.

## Where Qumulus comes in

The case study is a Qumulus client struggling with unpredictable costs across several vendors, with a surprise bill every month. Qumulus moved them to a fixed-cost model without per-operation metering, priced in a simple unit-based system instead of a charge for every resource and call. Denish compares the result to moving from a pay-per-minute phone plan to unlimited data: the spend became predictable.

The talk doesn't go into how the units map to resources or what trade-offs fixed pricing brings, such as paying for headroom you don't use. Those are the questions to take to any vendor offering flat pricing, Qumulus included.

## Who should watch

Engineers and team leads who are tired of explaining cloud invoices and want a quick framing for the conversation, and anyone evaluating alternatives to metered hyperscaler pricing. If you want FinOps mechanics (tagging, allocation, rightsizing), pair it with something more technical.

## Related Conf42 talks

- [Deepak Talasila on cost transparency for AI platforms](https://www.conf42.com/Kube_Native_2024_Deepak_Talasila_ai_platforms_cost_transparency), the transparency requirement made concrete on Kubernetes.
- [Manoj Kalakoti on autonomous FinOps cost governance](https://www.conf42.com/Kube_Native_2025_Manoj_Kalakoti_finops_costgovernance_autonomous), for teams that stay on metered pricing.
- [Michael Levan on Kubernetes cost and resource optimization](https://www.conf42.com/Kube_Native_2023_Michael_Levan_cost_resource_optimization), the hands-on side of simplifying spend.

[Watch Denish Tomar's talk](https://www.conf42.com/Cloud_Native_2025_Denish_Tomar_management_simplicity_clarity)

[Watch the talk on YouTube](https://youtu.be/6UHyZGKY9vU).

## Watch the talk

[From Chaos to Clarity: Simplifying Cloud Management with a Personal Touch](https://www.conf42.com/Cloud_Native_2025_Denish_Tomar_management_simplicity_clarity) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
