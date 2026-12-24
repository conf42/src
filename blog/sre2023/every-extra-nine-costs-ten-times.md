# Every extra nine cuts your error budget by ten, and costs about ten times

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/every-extra-nine-costs-ten-times

In short: Ramon Medrano Llamas (Google) at Conf42 SRE 2023 on building an SLO step by step, from critical user journeys to SLIs, targets and alerts

Ask product how reliable the service should be and the answer is the highest possible. Ramon Medrano Llamas, Senior Staff SRE at Google working on identity, has a way to end that meeting: put the price on the table. In his [Conf42 SRE 2023 talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Ramon_Medrano_Llamas_reliability_production) he builds one SLO end to end on a demo shop, and his central warning is that each added nine cuts the error budget to a tenth and multiplies operational cost by roughly ten.

It is a compact workshop for people who know the acronyms but have never shipped an SLO, built on a demo app you can deploy yourself.

## Why not just aim for 100%?

Medrano Llamas opens with his thesis: the most important feature of any system is its reliability towards its users, and he includes security in that, because users must trust you with their payments and their files. Then the hard question, what level of reliability do we need? 100% is wrong because nothing in a distributed system is unbreakable. A shrug and a wait-and-see is wrong too, because then nobody can set expectations.

The terms get a 30-second tour. Critical user journeys (CUJs) are the functionality users care about. SLIs are metrics describing the user experience of that functionality, which can be as broad as checkout or as narrow as storing one value in a Redis cache. SLOs are the targets. SLAs are the contract, with refunds or credits when you miss. And SLOs are the lingua franca across the product lifecycle, from concept and business case through development and operations to market, discussed by product, dev and SRE alike.

## Which user journeys come first?

The example is Hipster Shop, the microservices demo in Google Cloud's Cloud Operations Sandbox, a click-to-deploy playground with synthetic load where you can inject faults and watch the SLIs move. Its CUJs are browsing products, adding to cart and checking out. Ordered by business impact, checkout comes first, since that is where the sale happens, then add to cart, then browse.

The word to stress is user. A CUJ that names your Redis cache leaks your abstractions. For infrastructure teams, the user is often another product: for his authentication service, Gmail is the user, and its journey is credentials being issued so it can reach mailboxes.

## How do you turn a journey into an SLI?

Metrics should be as simple as possible but rich enough to capture what users expect. Pick the type first: request/response services get availability, latency and quality; data pipelines get freshness, coverage, correctness and throughput; storage gets throughput and latency. Then the specification, for availability the proportion of valid events served successfully. Then the implementation, where the trade-offs live: application metrics scraped by something like Prometheus, logs (slower but more precise), front-end infrastructure metrics, synthetic clients, or client-side instrumentation, which is the only option that sees last-mile network latency.

For checkout, the SLI covers the front end and the checkout service, and counts requests to the checkout service's response counts that don't return a 5xx, measured at the Istio service mesh.

## Where does the hard part start?

Setting the target. The example SLO is 99.9% of checkout requests successful over the past 28 days, leaving 0.1% as an error budget to spend on faster rollouts or riskier schema changes. Go to four nines and the budget is a tenth of that, with operational complexity and cost growing roughly tenfold.

His tactic is to get product, developers and SRE in one room. "Sure, we can do like five, six nines, but this is going to cost you this much headcount, this much development time," Medrano Llamas said at Conf42 SRE 2023. Things balance quickly after that. Journeys at the top of the list get tighter SLOs; accessory ones get more headroom. Pick a measurement period too, a sliding window or a calendar month.

Then alerts become almost trivial: fire when the SLI sits under the SLO for a window, from five minutes to an hour, with smaller windows for higher SLOs.

## Who should watch

Teams writing their first SLO, and anyone who needs a clean five-step process (journeys, SLIs, targets and windows, dashboards, alerts) to show their product manager. He closes by pointing to Google's four SRE books, free at sre.google.

## Related Conf42 talks

- Muhammad Jihad on [starting an SLO implementation](https://www.conf42.com/Site_Reliability_Engineering_2023_Muhammad_Jihad_starting_slos_implementation) at Conf42 SRE 2023.
- Jayaganesh Kalyanasundaram on [product management in SRE](https://www.conf42.com/Site_Reliability_Engineering_2023_Jayaganesh_Kalyanasundaram_product_management), including a rollback SLO that started at 40%.
- Fred Moyer on [SLOs and error budgets at scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale).

[Watch the talk on YouTube](https://youtu.be/IgVj74_bNKQ).

## Watch the talk

[Measuring Reliability in Production](https://www.conf42.com/Site_Reliability_Engineering_2023_Ramon_Medrano_Llamas_reliability_production) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
