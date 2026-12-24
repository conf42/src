# SLOs for 1,000 engineers need formulas, time ranges and raw histograms

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/obs2023/slo-formulas-for-thousand-engineers

In short: Fred Moyer at Conf42 Observability 2023 on SLO and error budget formulas that scale across 1,000+ engineers, and why averaged percentiles lie

Average two servers' p95 latencies and you can be off by almost 100%. At Conf42 Observability 2023, Fred Moyer, an SRE observability engineer who has spent years rolling SLOs out to organisations of more than 1,000 engineers, distilled that work into a short list: SLI, SLO and error budget formulas that humans and code can both parse, an explicit time range on every objective, and raw histograms instead of percentiles for latency.

He calls it the greatest-hits version of the SLO talks he has given over the past six or so years, and his opinions are his own, not his employer's.

## Why the books weren't enough

When Fred was first asked to bring SLOs to a 1,000+ engineer organisation, he went back to the sources: the Google SRE book, the SRE workbook, and Liz Fong-Jones and Seth Vargo's talk "SLIs, SLOs, SLAs, oh my!". He found no prescription. The books were vague on concrete SLIs, and some workbook examples had subtle omissions. Then came what he calls the Cambrian SLO explosion, with SLO conferences and Alex Hidalgo's book, but he still needed formulas that left little room for creative variance across hundreds of teams.

## The formulas he shipped

He picked the SLI definition that splits good requests from bad ones, which he found more practical than the SRE book's "measurement of system performance". Each SLI is a metric identifier, an operator and a value: `home page request response code != 5xx`, `home page request served in < 100ms`.

An SLO is then a success objective, the SLI and a period: 99.95% of home page requests served in under 100 ms over the last 24 hours. Leave the period out and it isn't an SLO, and he sees that omission constantly, in the literature too. Use the same SLI with different periods for different audiences: a week for an engineering manager scheduling reliability work, a month for a director, a quarter for a VP reporting upwards.

The error budget is the inverted SLO: 1 minus 0.9995 gives 0.05%, so out of a million requests only 500 may be slow or fail. Alert when, say, 80% of the budget is spent, or when the burn rate predicts exhaustion before the period ends. An untouched budget is a signal too: a miscalibrated SLO, too little feature work, or a case for deliberate burns like Google's Chubby. Combining both conditions gives one SLI for latency and availability: not a 5xx and served in under 100 ms.

## Where does 99.95% come from?

An engineering VP he worked with set three and a half nines as the bar, and Fred argues that's what enterprise customers demand. With the objective fixed, the SLI's threshold is the only variable, so he calibrates it: take a period of known good performance, set 99.95%, and iterate over latency values until the numbers match (100 ms, in his example). He built a dashboard so teams could do exactly that.

## Why averaged percentiles lie

The talk opens with an RRD graph from the dot-com era, when bandwidth was billed at the 95th percentile, the habit that StatsD later carried into latency with p95 in 2011. His 2019 SREcon example: one bimodal fast server and one slower one. Averaging their p95s gives about 430 ms; computing p95 over the combined raw values gives 230 ms. "And many, if not all, of the monitoring and observability tools out there will happily let you use an averaging function for percentiles generated from different hosts, nodes or clusters," Fred Moyer said at Conf42 Observability 2023. Fine on one node, wrong the moment nodes behave differently.

The fix is histograms with latency bands. He compares log-linear histograms (OpenHistogram's circllhist), Prometheus-style cumulative histograms, and an inverse cumulative variant he designed, tagging a 125 ms sample as above 10, 50 and 100 ms. The SLI is then plain counting: sum of requests under 100 ms divided by all requests, times 100, at least 99.95. Fast, exact, arbitrary precision. Sketches and approximations (t-digest, DDSketch, HDR Histogram) do well on one node, but across hundreds of asymmetric nodes or arbitrary windows their errors are likely unbounded, so he recommends raw histograms. He also points to Adrian Cockcroft's work splitting bimodal latency into normal distributions with the R mixtools package, a path to per-mode SLOs such as cache versus block device writes.

## SLOs across a distributed system

Give every service an SLO and error budget, third-party vendors included, then roll error rates up from upstream towards the client. In his example the in-house backend runs at 0.1%, but a third party pushes the mid tier to 1%, past its 1% budget, so that's where the reliability work goes. "The goal here is not to assign blames to teams or to different services. It's to prioritize reliability work," he said.

## Who should watch

Anyone writing SLOs for more than a handful of teams, and anyone whose latency SLO is built on averaged percentiles.

## Related Conf42 talks

- Ricardo Castro on [alerting on SLOs with error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies) at Conf42 SRE 2022.
- Marco Coulter on [avoiding Goodhart's Law with SLOs](https://www.conf42.com/Site_Reliability_Engineering_2021_Marco_Coulter_aviuding_Goodharts_Law_SLOs_Tools_Cudgels) at Conf42 SRE 2021.
- Muhammad Jihad on [starting an SLO implementation](https://www.conf42.com/Site_Reliability_Engineering_2023_Muhammad_Jihad_starting_slos_implementation) at Conf42 SRE 2023.

[Watch Fred Moyer's talk](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale)

[Watch the talk on YouTube](https://youtu.be/c8Tjbmq66UU).

## Watch the talk

[Techniques for SLOs and Error Budgets at Scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale) at Conf42 Observability 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
