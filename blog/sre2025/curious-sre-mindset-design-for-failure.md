# The SRE mindset starts with the customer and assumes failure

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/curious-sre-mindset-design-for-failure

In short: Google's Saurabh Phaltane at Conf42 SRE 2025 on the habits behind reliable systems: customer-first metrics, designing for failure, T-shaped learning.

Before you pick a tool, pick a mindset. That was the pitch from Saurabh Phaltane, Senior Site Reliability Engineer on Google Search infrastructure, at Conf42 Site Reliability Engineering 2025. His argument: reliability work starts with what the customer actually expects, assumes that everything will break, and gets better through small, continuous steps rather than one heroic project.

This is a talk about thinking, not tooling. There are no dashboards or YAML on screen. What you get is a senior SRE's checklist for how to frame a reliability problem, drawn from a career that runs from small startups to Google.

## Reliability is defined by the person on the other end

Phaltane's first principle is to ask what the end user is expecting and build the reliability story around that. He contrasts two jobs. At Google Search, the critical promise is delivering a page of results accurately and fast, so most of the optimisation energy goes into latency. At a previous company, latency mattered much less; the promise there was uptime, published on a status page as 99.99% over the last 30 days.

Same discipline, different target. Once you know which one your customer cares about, the tools, the metrics and the SLOs follow. Pick them first and you end up measuring whatever your monitoring vendor made easy.

## Define before you dive

The second habit is planning: write down the metrics of success, the end goals and the SLO definitions before taking on a project. Phaltane is honest that this doesn't solve the problem by itself. What it does is keep you from getting distracted by work you shouldn't be doing, and it gives other people something to review.

He pairs this with balancing velocity against reliability. As an organisation grows, its reliability bar should rise with it, but there is always a trade-off with shipping speed, and real people depend on the result.

## You can't build for success, only design for failure

The core of the talk is failure-first design. Things will fail, and some failure modes will be ones nobody considered. At Google, he describes running through failure scenarios before a feature reaches production, with three questions: does the failure degrade the customer experience, do we have alerting that fires before the customer notices, and do we have a mitigation ready before customers "feel the heat"?

His earlier company ran multi-availability-zone, multi-data-center infrastructure with replication, standby backups and a third backup on top, all coming from the same instinct.

## Hacky scripts count as progress

Phaltane frames reliability as a curve that never reaches the goal: every improvement takes you closer, none finishes the job. His advice for getting started is refreshingly unglamorous. Every great piece of automation began as a hacky script someone wrote the third time they did something by hand, and that's fine. Start at 99%, then push to 99.9% next year; he notes that each extra nine is a much bigger investment than the last.

## Learn T-shaped, write things down, go blameless

The last section covers how an SRE grows. With a field that spans kernel interrupts, TCP/IP and now agentic AI applications, he recommends a T model: breadth through talks, conferences and reading, and one domain where you go deep. Admitting you can't know everything beats pretending you can fix everything.

On incidents, he pushes blameless postmortems, a shift from firefighting to fire prevention (the second time a fire happens, invest in the long-term fix rather than another short-term mitigation), principles over tools, and writing your standards down so the next SRE inherits them. He closes on community: share what you learn, because everyone is building on layers other people made.

## Who should watch

Engineers moving into SRE, and team leads who want a vocabulary for why their team should define SLOs before buying an observability platform. Veterans will recognise most of the principles; the value is in hearing how a Google SRE prioritises them.

## Related Conf42 talks

- Cristina Buenahora Bustamante on [evangelizing the SRE mindset and a culture of ownership](https://www.conf42.com/Site_Reliability_Engineering_2021_Cristina_Buenahora_Bustamante_evangelizing_culture_ownership).
- Ramon Medrano Llamas on [postmortem culture at Google](https://www.conf42.com/Site_Reliability_Engineering_2022_Ramon_Medrano_Llamas_postmortem_culture_google).
- Joe Blubaugh with [Don't get out of bed for anything less than an SLO](https://www.conf42.com/DevOps_2023_Joe_Blubaugh_bed_less_slo).

[Watch Saurabh Phaltane's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Saurabh_Phaltane_curious_sre_cultivating)

[Watch the talk on YouTube](https://youtu.be/T5Kpdb7iEJs).

## Watch the talk

[The Curious SRE: Cultivating a Mindset for System Resilience](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Saurabh_Phaltane_curious_sre_cultivating) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
