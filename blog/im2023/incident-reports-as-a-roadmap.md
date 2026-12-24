# Monthly incident reports are a roadmap, once the data is clean

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/im2023/incident-reports-as-a-roadmap

In short: Andre Carvalho (Sportingtech) at Conf42 Incident Management 2023 on turning incident report data into priorities, staffing and prevention

The incident report most teams file and forget can tell you which service to fix first, how many engineers the fix needs, and whether last year's work paid off. That is the case Andre Carvalho, Incident Management Team Lead at Sportingtech, made at Conf42 Incident Management 2023: collect the same handful of metrics every month, clean and structure them, and the report becomes the input for platform priorities, resource allocation and prevention.

He calls it a light presentation, and it is: a short, practical walk through a reporting workflow by someone who writes weekly, monthly and stakeholder reports for a living and admits it's a personal passion.

## What should an incident management lead measure?

He starts with the incident cycle in five steps: detection, investigation, eradication (the fix, deployed and communicated), recovery while you watch the dashboards, and post-event activity. Data piles up through the first four; the fifth is where the incident management lead analyses it.

The role has four jobs: capture what happened each month, coordinate between teams so the next reaction is faster, document the process, and prevent repeats. The four metrics he considers essential are severity, MTTR, SLOs (the agreements with internal and external clients) and frequency, including how many incidents are repeats. He is clear that the exact set differs by company; some care more about financial figures, others about reporting.

## Clean, structure, then visualise

"Data per se doesn't say anything, it's just random numbers," Andre Carvalho said at Conf42 Incident Management 2023. His three steps are unglamorous on purpose. Clean: fix typos, check that fields match, make sure empty values are either filled or have a reason. Structure: relate the tables, Excel and pivot tables in his case. Visualise: the charts, his favourite part, where patterns start to show.

## Cross three metrics before you prioritise

His example dashboard, explicitly illustrative, crosses incident volume, MTTR and impact per service area. Transactional services were the most affected, and the rise in their incidents went with a 5% drop in revenue. Login and access incidents held steady quarter on quarter, and those teams resolved them fast, with low MTTR. DDoS attacks increased over the last two quarters but had little or no end-user impact.

To order the work he uses a prioritisation matrix of urgency against impact, where impact runs from a single user to multiple users to system-wide, and each cell is critical, high, moderate or low. Applied to the example, transactional services come first, then login and access, then DDoS. The same report a year later shows whether the effort worked: fewer incidents, better MTTR and SLOs, less customer impact.

## The report is also a staffing tool

The less obvious use is resource allocation. When a new project or a fix from an incident comes up, the plan runs: define objectives, plan, identify the technical resources, identify the workforce, implement, follow up. The reports supply the history: this many incidents of this type took this many developers and this many hours. Over months that gives a credible estimate of how many people a type of problem needs. The payoff he lists is better MTTR and SLOs, growth in GGR, and the one he likes best, engineers under less stress because the work is sized right.

He ends on prevention. "By leveraging our past, we can prevent or predict till an extent the future," he said: alerts and preventive actions built from the patterns in the reports, so the team spends less time reacting.

## Who should watch

New incident managers and team leads who have the data but no reporting routine, and anyone who has to explain to stakeholders why one service gets the engineering time. Engineers looking for tooling or statistics will find a spreadsheet-level method, which is rather the point.

## Related Conf42 talks

- Fred Moyer on [SLOs and error budgets at scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale) at Conf42 Observability 2023.
- Einat Mahat on [creating on-call heroes](https://www.conf42.com/Incident_Management_2023_Einat_Mahat_oncall_heroes_effective_practices) at the same event.
- Julie Gunderson on [postmortems and continuous learning](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture) at Conf42 Chaos Engineering 2021.

[Watch Andre Carvalho's talk](https://www.conf42.com/Incident_Management_2023_Andre_Carvalho_insights_through_reports)

[Watch the talk on YouTube](https://youtu.be/aiLClzp2cB4).

## Watch the talk

[Unlocking Insights through Incident Management Reports](https://www.conf42.com/Incident_Management_2023_Andre_Carvalho_insights_through_reports) at Conf42 Incident Management 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
