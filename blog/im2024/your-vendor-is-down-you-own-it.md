# Your vendor is down, and your customers still blame you

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/im2024/your-vendor-is-down-you-own-it

In short: Mandi Walls (PagerDuty) at Conf42 Incident Management 2024 on tiering vendors, writing vendor runbooks and running post-incident reviews on their outages

The 500s are coming from your payment provider, the status page is all green, and 80 people are on the bridge call waiting. At Conf42 Incident Management 2024, Mandi Walls, DevOps Advocate at PagerDuty, makes the case that a vendor's outage is still your incident, and that almost everything that decides how it goes for your customers happens before it starts: tiering your vendors, naming an owner for each, writing vendor runbooks, and reviewing their incidents as seriously as your own.

It is a vendor-neutral talk despite the employer (she says up front that the opening is as much PagerDuty as she is going to talk about), and full of detail you only learn on those bridge calls.

## Why is a vendor outage your problem?

Walls starts from the old cloud mantra that you own your own availability, pointing to John Allspaw's Kitchen Soap post from around 2013. Your providers don't know your KPIs. "Your vendors, Whether it's your cloud provider, another SaaS provider, they're just your landlord on the internet," Walls said at Conf42 Incident Management 2024. So you need your own insurance for when the landlord has a bad day. Her extreme example is the OVHcloud data centre in Strasbourg that burned down in 2021. The common case is smaller: configuration errors, DDoS, a subsystem quietly misbehaving.

## Sort vendors into tiers

Most companies have dozens of SaaS tiles in their SSO portal, so she sorts them:

- **Tier 1**: customer-facing or in support of production. IaaS, shopping cart and payments, search, and the metrics, monitoring and alerting you need when things break. An outage here can mean a revenue hit; if you know the cost per minute, write it down.
- **Tier 2**: the build and test path. QA tools, CI/CD, infrastructure as code, source control, maybe user docs. Customers may not notice, but you cannot ship the fix.
- **Tier 3**: everything outside the path to production, such as experiments and internal reporting. Should never block production work.
- **Other**: the tools your own incident response runs on: video calls, team chat, wikis. PagerDuty's own backup plan is knowing where to go if Zoom or Slack is down, with accounts already set up there.

Then put the vendors on your service diagrams instead of the usual cloud shape drifting off the edge, so responders know exactly which customer flows go through which third party.

## Buy support for the relationship, not the help

The most counter-intuitive advice: for Tier 1 vendors, consider a premium support package even if you never need implementation help. "You buy up to support, not because you need help with the implementation, but because you want a closer relationship with the vendor," she said. Run the numbers; ten minutes of their outage may pay for the whole contract. Then take the regular check-in calls, file good bug reports, and become a customer they know by name. That gets you a direct line and a place on the first-notified list.

## Who owns the vendor at 3am?

Ownership drifts from procurement and legal to project managers to whoever runs the thing day to day. Her rule: whoever relies on the vendor in production, ideally a team already on call, is the internal contact. The team that built the shopping cart integration owns the cart vendor. If tech writers chose the docs platform, they need an on-call responsibility for it too, because engineering cannot fix it.

Each Tier 1 and 2 vendor gets a runbook, available to everyone: account numbers and user IDs, where the keys live in the vault, what features you actually bought (so support does not tell you that you never paid for that), your support level (the reason nobody answered in 30 minutes may be that you bought two-hour support), contacts and shared Slack channels, renewal date, and how they want errors reported. It also helps when you caused the problem yourself, say by hammering their API until they locked you out.

## During and after the incident

Contact or wait? Big outages make the news; small subsystem failures often do not even reach the status page, so call your account team, which also helps them scope it by region or database segment. If you wait, release the bridge, appoint one person to watch vendor updates, and keep stakeholders and the support team informed. On public status pages, no trash talk: you chose the vendor, so it is still your problem.

Then run a post-incident review, even though it is not your bug. Over time it replaces "your vibes and your feelings about this vendor with actual data," which is exactly what you want at contract renewal. Invite the vendor; they may send an executive. Decide on switching vendors only after things calm down, never mid-outage, unless the data centre has actually burned down.

## Who should watch

Incident commanders, SREs and platform teams who depend on SaaS (everyone), and especially anyone who owns vendor contracts without realising they also own the incidents.

## Related Conf42 talks

- Mandi Walls on [tackling alert fatigue with SLOs](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Mandi_Walls_tackling_alert_fatigue) at Conf42 SRE 2025.
- Julie Gunderson on [postmortems and blameless culture](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture) at Conf42 Chaos Engineering 2021.
- Eleftheria Batsou on why [your app is up but your business is down](https://www.conf42.com/Observability_2026_Eleftheria_Batsou_healthchecks_outages_dependencies) at Conf42 Observability 2026.

[Watch Mandi Walls's talk](https://www.conf42.com/Incident_Management_2024_Mandi_Walls_25_vendor_incidents_management)

[Watch the talk on YouTube](https://youtu.be/P8dsVCjJ7MU).

## Watch the talk

[Managing Vendor Incidents](https://www.conf42.com/Incident_Management_2024_Mandi_Walls_25_vendor_incidents_management) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
