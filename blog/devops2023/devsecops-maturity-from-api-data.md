# Measure DevSecOps maturity from the tools, not from a survey

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/devsecops-maturity-from-api-data

In short: Sandeep Panghal (Tata Consultancy Services) and Juan Antonio Conde (Zurich) at Conf42 DevOps 2023 on DataHook, DevSecOps metrics pulled from tool APIs

Most DevSecOps maturity assessments are a questionnaire filled in once a year by people who would rather be shipping. At Conf42 DevOps 2023, Sandeep Panghal, Senior Engagement Manager at Tata Consultancy Services, and Juan Antonio Conde, Head of Application Portfolio Composition at Zurich Insurance Group, showed the alternative Zurich built with TCS: DataHook, a tool that computes maturity metrics automatically from the data teams already produce in Jira, code quality, security and testing tools, through their APIs.

It is a short case study, closer to a briefing for a CTO than a technical walkthrough, and it is honest about that.

## What question was Zurich trying to answer?

Panghal opens with the questions a CIO of a global insurer actually asks. How mature is the organisation in DevSecOps against industry standards? Which business units, applications or platforms deliver slower and with lower quality, and which are the top class? Where should the next investment go? Can I compare business units with each other, and with other insurers?

Zurich could not answer any of that cleanly. The problem statement had four parts: no standard set of development metrics across the organisation, no harmonised view of DevSecOps adoption, metrics produced with heavy manual effort because the data sat in many sources, and teams spending their time producing measurements instead of delivering product. That last point is the one most engineers will recognise: the dashboard becomes the job.

## How does DataHook work?

Conde describes the design brief they settled on after talking to stakeholders across Zurich and to outside consultancies: automate how metrics are produced, stay tool agnostic, and keep the metric definitions flexible so they can change later. DataHook was built from scratch to that brief. It is cloud based and meant to scale, it hooks into any tool that exposes an API (DevOps platforms, code quality, security testing, other testing tools), and it can feed any BI tool.

A few design choices stand out:

- **Secure by design**, meaning one business unit's data is not shown to another. Benchmarks are presented from group level down to teams without breaking that anonymisation.
- **Error reports aimed at the teams.** When an application's data does not show up on the dashboard, the team gets a readable report explaining why and how to fix the way they record their work.
- **Design thinking and UX principles** applied to the dashboards, because the audience runs from application teams to business unit IT heads to group leaders.

At the time of the talk the tool measured nine metrics and was ready to take on more.

Juan Antonio Conde said at Conf42 DevOps 2023 that with the tool "we have been able to produce metric at a scale almost with no effort or with a very little effort on the team side."

## What did it change?

The outcome slide carries the real numbers:

- 200 applications from 12 business units assessed for DevSecOps maturity across four classes.
- A monthly onboarding ratio of plus 20%, with onboarding of new applications semi-automated through Azure Pipelines.
- Metrics for customer value, organisational effectiveness and service quality measured continuously from several toolsets, with global, business unit and department benchmarks.
- The Lead Time To Market KPI down 9% over nine months.
- Up to a 10% month-on-month increase in technical debt identified for more than 20 business areas over a year.

That last figure is the interesting one. A tool that only reported good news would be a vanity dashboard; one that surfaces technical debt growing at 10% a month in some areas is doing its job.

## Who should watch

Engineering leaders and platform or DevOps enablement teams in large organisations who are being asked for a maturity score and dread the survey. Do not expect code, an architecture diagram or a product you can download: DataHook is Zurich's internal capability, and the talk is about the problem, the design principles and the results.

## Related Conf42 talks

- Pawel Piwosz on [planning CI/CD at the enterprise level](https://www.conf42.com/DevOps_2023_Pawel_Piwosz_cicd_enterprise_level), including where DORA metrics fit, at the same event.
- Josh Hankins on [starting a DevSecOps program](https://www.conf42.com/DevOps_2025_Josh_Hankins_devsecops_program_start) at Conf42 DevOps 2025.
- Rajeshwari Ganesan and Chidambaram Ganapathy Sundaram on [DevSecOps automation](https://www.conf42.com/DevOps_2025_Rajeshwari_Ganesan_Chidambaram_Ganapathy_Sundaram_devsecops_automation_systems).

[Watch Sandeep Panghal and Juan Antonio Conde's talk](https://www.conf42.com/DevOps_2023_Sandeep_Panghal_Juan_Antonio_Conde_automated_devsecops_maturity_assessment_nextgen)

[Watch the talk on YouTube](https://youtu.be/RAeeqF9q11I).

## Watch the talk

[Automated DevSecOps maturity Assessment using Next-gen Technologies](https://www.conf42.com/DevOps_2023_Sandeep_Panghal_Juan_Antonio_Conde_automated_devsecops_maturity_assessment_nextgen) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
