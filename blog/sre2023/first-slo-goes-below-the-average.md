# Set your first SLO below where the graph already sits

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/first-slo-goes-below-the-average

In short: Muhammad Jihad (SocketSpace) at Conf42 SRE 2023 on building a first SLO from the four golden signals, and why its target starts below today's average

The most common first-SLO mistake is picking 99% because it sounds right, then discovering the service has been sitting at 90-95% all along and was in breach from day one. Muhammad Jihad, CEO of SocketSpace, used his [Conf42 SRE 2023 talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Muhammad_Jihad_starting_slos_implementation) to walk through a first SLO built from the Google SRE book and workbook, ending with a worked example that turns a 95% target into a concrete count: 432 bad five-minute windows a month.

It is a beginner's talk, and it says so by doing it: definitions, a formula, one example, done.

## What problems is an SLO supposed to solve?

Jihad starts with three arguments every tech company has had. A third-party provider says its service will be down "for a while", and nobody knows if that means a minute or two years. Product and operations debate whether a new deployment is stable, because product wants to change things fast and operations wants to keep things steady. And the two sides don't share a definition of down. An SLO gives all three a number to argue about instead.

## Where do you get your first SLI?

He quotes the book's definitions, then gives his own: the SLI is "The Metrics that you want to observe", and the SLO is the target value or range for that metric. If you don't know which metrics to pick, start with the four golden signals: latency, traffic, errors and saturation. Errors include the implicit kind, an HTTP 200 with the wrong content, and saturation is how full the service is. If you collect nothing yet, deploy Prometheus or use a service mesh on Kubernetes.

Building the SLI is two steps. The specification says what you observe, such as HTTP responses that are not errors, meaning 2xx or 3xx. The implementation says where and how you get it, from API gateway metrics, the service mesh, or a WAF or cloud proxy, and in Prometheus that means writing PromQL. The generic formula is good events divided by total events, times 100%.

## Which time windows do you need?

Two. The aggregation window is how often you evaluate a point, since requests don't arrive at a constant rate: every one, five or ten minutes. The SLO window is the period you judge the target over: a week, a month, a year, but not the ten years a web server may have been running.

## Why put the target below the average?

His boundary rule: visualise the SLI over the chosen window, find its average movement, and put the first SLO below it, around the minimum point. Put it above and the service breaches by default. "If you put the boundaries on top of your average movement, then by default your system was breaching the SLO," Jihad said at Conf42 SRE 2023. First SLOs commonly start at 90%, then move up through 95%, 99% and 99.5% as tuning lifts the normal behaviour.

## How do you know you breached it?

The worked example uses five-minute aggregation, a 30-day window and a 95% SLO. The allowance is (1 - 0.95) x 30 days = 36 hours. At five minutes per point, that is 36 hours / 5 minutes = 432 points. If more than 432 five-minute points fall below 95% within 30 days, the SLO is breached. In general: the SLO is breached when the count of points below target exceeds (1 - SLO) x SLO window / aggregation window.

Back to the three arguments. The partner can't be down for a while, it can be down for, say, five minutes. Errors after a deploy are fine as long as the SLI stays above the SLO. And down now has one definition for everyone, which leaves room to agree on experiments.

He flags the follow-ups as the next topics in his series: error budgets and error budget policies (which he says make breach detection cleaner than counting dots), SLOs for services that depend on each other, alerting on SLOs, and canary releases that improve SLOs without killing agility.

## Who should watch

Teams that have Prometheus and dashboards but no SLOs yet, and engineers who need to explain error budgets with arithmetic rather than slogans. Experienced SREs will want the more advanced follow-ups instead.

## Related Conf42 talks

- Ramon Medrano Llamas on [measuring reliability in production](https://www.conf42.com/Site_Reliability_Engineering_2023_Ramon_Medrano_Llamas_reliability_production) at Conf42 SRE 2023.
- Fred Moyer on [SLOs and error budgets at scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale).
- Marco Coulter on [avoiding Goodhart's Law with SLOs](https://www.conf42.com/Site_Reliability_Engineering_2021_Marco_Coulter_aviuding_Goodharts_Law_SLOs_Tools_Cudgels).

[Watch the talk on YouTube](https://youtu.be/Pgx9Y0VwdUU).

## Watch the talk

[Starting the SLOs Implementation](https://www.conf42.com/Site_Reliability_Engineering_2023_Muhammad_Jihad_starting_slos_implementation) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
