# At 2am, check the login-to-dashboard ratio before the logs

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/page-on-business-value-proxy-metrics

In short: Gonzalo Maldonado (FireHydrant) at Conf42 SRE 2023 on business value proxy metrics, alerts that tell on-call whether an incident is actually hurting the business

Your test suite has 800 tests for the user model, 80 for the login endpoint, 40 for the React login component and eight Playwright or Cypress end-to-end runs. Then someone uploads a button colour that matches the background and nobody can log in. Gonzalo Maldonado, Staff Engineer at FireHydrant, used his [Conf42 SRE 2023 talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Gonzalo_Maldonado_incidents_align_platform_product_engineering) to propose the metric that catches that: a business value proxy metric (BPM), a simple ratio that tells you whether the system is still doing its job for the business, and is good enough to page on.

The talk is built as a choose-your-own-adventure, and the joke works: the first run-through ends with you losing.

## How does the 2am adventure go wrong?

Your pager buzzes. You revert the latest code and pray; it doesn't help. You look deeper, find a typo, ship a fix. Your shift ends in 30 minutes, so you go back to bed. The next engineer reverts your fix, causing a bigger outage, and your main customer calls demanding an explanation. The rest of the talk is about the option he calls something else.

## Why do severe incidents get through good defences?

Maldonado uses James Reason's Swiss cheese model, with unit tests, synthetic tests and monitoring as the slices. "Bacteria cause cheese, and bugs create incidents," Maldonado said at Conf42 SRE 2023. You can't predict where the holes are, and when they line up, three good layers act like none.

The standard responses all have a catch. More monitoring helps, but the wrong metric leads to the wrong fix. Anomaly detection fires on all the noise distributed systems produce: unreliable networks, power fluctuations in a data centre. Asking developers to instrument their apps without guidance is expensive and possibly misleading. He also warns about survivorship bias: like armouring the right parts of an aircraft, look at what isn't failing too, because that may be the load-bearing part.

And testing alone won't catch a deleted S3 bucket, a route misconfiguration or a DNS issue.

## What is a business value proxy metric?

He admits he made the name up. His login example: of the people who reach the login page, how many reach the dashboard? Work out the normal ratio, say 70%, and alert when it moves sharply either way. Up to 80 or 90% might mean your simpler login flow is paying off. Down might mean someone deleted a button. A suspicious value might mean login is broken and unauthenticated users are landing straight on the dashboard. One ratio catches all three.

He anchors business value in Coda Hale's definition: "Business value is anything which makes people more likely to give us money." And code generates business value when it runs, not when it is written or tested.

From there platform engineering and product management become BFFs, business focused friends, and he maps the RARR metrics onto BPMs: retention is logins per hour, activation is sign-ups per hour, revenue is subscriptions per day, referral is marketing page views. Product teams are already moving from user stories to capabilities with measurable signals and experiments, so platform teams measuring the same signals puts both sides on one dashboard.

## What does FireHydrant's dashboard look like?

They call it mission control: a small board of BPMs where a spike, such as a large orange one on login, prompts the obvious questions. Did someone ship something? Did a feature flag flip? Back at 2am, the third option is to check mission control first. If the BPMs look normal, mute the alert and deal with it in business hours. If one looks off, correlate it with other signals, fix it, and go back to sleep trusting the BPMs to alert if anything else breaks.

## How do incidents feed the loop?

His closing tips: capture learnings in incident management software, so people can join mid-incident and catch up from the record. In every retrospective, ask which BPM would have caught this, and add it. Tie BPMs to the company's KPIs, OKRs or V2MOMs, and share them with product and other departments. Use the same tooling for business metrics as for infrastructure, OODA loops included. And finding the root cause is not enough: preventive measures, BPMs, tests and dashboards matter as much as the bug fix.

## Who should watch

On-call engineers tired of being woken by alerts that don't matter, and platform teams that want a shared language with product. The talk is about a practice, not FireHydrant's product.

## Related Conf42 talks

- Ramon Medrano Llamas on [postmortem culture at Google](https://www.conf42.com/Site_Reliability_Engineering_2022_Ramon_Medrano_Llamas_postmortem_culture_google) at Conf42 SRE 2022.
- Madhumita Mantri and Suvodeep Pyne on [business metrics monitoring with StarTree ThirdEye](https://www.conf42.com/Internet_of_Things_IoT_2023_Madhumita_Mantri_Suvodeep_Pyne_business_metrics_startree_thirdeye).
- Yury Niño on [postmortem culture](https://www.conf42.com/Chaos_Engineering_2020_Yury_Nino_postmortem_culture).

[Watch the talk on YouTube](https://youtu.be/CKv3o9oBu-M).

## Watch the talk

[Bridging the Gap: Leveraging Incidents to Align Platform and Product Engineering](https://www.conf42.com/Site_Reliability_Engineering_2023_Gonzalo_Maldonado_incidents_align_platform_product_engineering) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
