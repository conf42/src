# Check engine light, roadside assistance, Carfax - alerts aren't incidents

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/alerts-incidents-tickets-are-not-the-same

In short: Chris Riley (Splunk) at Conf42 Site Reliability Engineering 2021 on why alerts, incident response and incident management are three different things

If your team uses the words alert, incident and ticket interchangeably, Chris Riley, Senior Technology Advocate at Splunk, has a car analogy for you. At Conf42 Site Reliability Engineering 2021 he separates the three: an alert is the check engine light, incident response is roadside assistance, and incident management is the Carfax history of everything that ever happened to the car. Treat them as one thing, usually by running response out of a ticketing system, and on-call gets slower and noisier than it needs to be.

It is a short, opinionated framing talk rather than a tooling walkthrough. The abstract also mentions on-call scheduling, shift-left and machine learning; the talk itself sticks to the core distinction.

## Why the 1998 Honda doesn't need observability

The setup is his own garage envy. When something broke on a 1998 Honda Accord, it was fairly clear what and how to fix it. A 2020 Tesla has the same brakes and tires plus a pile of software running in a cloud native way, so a check engine light alone won't tell you what's wrong. That's the monolith versus microservices story.

In the monolith days there was always the Billy Bob server that had to be restarted every two weeks, after which everything was magically better. Alerts carried enough context because the infrastructure never changed. With many small services wired together in ways nobody can hold in their head, there is no Billy Bob service to go and poke. As he puts it, we can't expect to go and find the problem; the problem has to find us, with enough context to resolve it quickly. And the first service to scream, often the API gateway, may have nothing to do with the cause.

## The point of all this is on-call

He is refreshingly blunt about the goal. Chris Riley said at Conf42 Site Reliability Engineering 2021: "Nobody wants to be paged at night. Being on call sucks."

Everything the industry builds in monitoring and observability, in his view, serves a better on-call experience: ideally never woken up, and if you are, you're the right person, with enough data to fix it or to know exactly who can. Going from an alert straight to logs doesn't get you there any more. He admits his curmudgeon reflex about the word observability (it's just monitoring, and yes, people abbreviate it o11y), then concedes the term exists because what monitoring has to do has changed.

## Alerts, incidents and tickets, separated

- **Alert, the check engine light.** A system says something is wrong. You get a pointer, not a diagnosis.
- **Incident response, roadside assistance.** Mobilising the right help quickly. Maybe they jump the battery on the spot; maybe they tow you to the shop, where diagnostics pour out.
- **Incident management, the Carfax.** Born from ITSM and driven by a ticketing system: the historical record of what happened, useful later.

An incident is not just an alert. It can be many alerts aggregated by rules that decide when something is significant enough, which means less noise. It carries more context, linked to previous incidents, Confluence articles and runbooks, which means it can drive action. He is still amazed by teams that get 1,000 alerts a day and ignore them; his advice is to fix those first.

## What a slow incident looks like

He describes two mobilisation anti-patterns. Spray and pray blasts the whole organisation and hopes someone picks it up, common in NOC-style setups; the back and forth across people and tools typically ran about six hours and five reroutes, an average he says his team has seen consistently with customers. Lazy mobilisation always calls the one person who fixes everything, which works until you burn them out. And resolution means everything is green again, not just that the service was restarted, because in microservices the failure cascades and recovery takes time.

The model he wants instead flows from observability (alerts with context) to incident response (mobilisation and action) to incident management (the long-term record): alerts roll up into incidents, incidents link to a dashboard, the dashboard leads to logs or traces and spans, and then you act. The aim is to compress the time between those steps and shrink the noise at each.

## Who should watch

Teams whose incident process is a monitoring dashboard plus a ticket queue, and anyone who needs a clean way to explain to management why paging and ticketing are different tools. Experienced incident commanders will know the content, but they may borrow the Carfax line.

## Related Conf42 talks

- Quintessence Anx on [effective incident response](https://www.conf42.com/Site_Reliability_Engineering_2021_Quintessence_Anx_dont_panic_effective_incident_response), from the same event.
- Robert Ross on [pragmatic incident response](https://www.conf42.com/Site_Reliability_Engineering_2021_Robert_Ross_pragmatic_incident_response), also at Conf42 Site Reliability Engineering 2021.
- Birol Yildiz on [cutting alert noise with AIOps](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise).

[Watch Chris Riley's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Chris_Riley_incident_response_incident_management_alerts_CloudOps)

[Watch the talk on YouTube](https://youtu.be/XBteMAAPfGo).

## Watch the talk

[Incident Response, Incident Management, and Alerts - Where do they fit in CloudOps](https://www.conf42.com/Site_Reliability_Engineering_2021_Chris_Riley_incident_response_incident_management_alerts_CloudOps) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
