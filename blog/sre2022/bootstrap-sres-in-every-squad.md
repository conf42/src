# A bootstrap team, an SRE in every squad, and predictions over pages

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/bootstrap-sres-in-every-squad

In short: Rohit Sinha (T-Systems International) at Conf42 Site Reliability Engineering 2022 on rolling out SRE in a services company with bootstrap SREs and ML predictions

A product company can stand up a central SRE team and spread the practice from there. A services company, where every customer unit runs its own P&L and behaves like its own little firm, can't. Rohit Sinha, Director of Cloud Application Services at T-Systems International, described at Conf42 Site Reliability Engineering 2022 how his organisation dealt with that: a small bootstrap team of experienced SREs mentoring a designated SRE in every squad, plus data science that predicts failures so engineers stop waiting for incidents.

His framing is that SRE is a cultural and data shift more than a technology one, and the talk is honest that the predictive part was still work in progress.

## How do you roll out SRE across customer units that act like separate companies?

Each customer unit delivers similar services slightly differently, at different levels of tooling and SRE maturity. The answer was the bootstrap site reliability engineer: a group of ten to twelve SREs, mostly hired from outside because they had done it before, acting as the ideological mentors of the whole SRE community. Sinha calls them the horizontal SREs. The vertical ones are designated SREs inside every squad of every customer unit, trained by the bootstrap group, which also introduces the new tooling and the analytics. In a company Sinha puts at $5 billion, that is a lot of squads. Ideally everyone would be an SRE, he says, but that is a maturity target, not reality.

## Why does he call automation an output?

He lists four transformation drivers (cultural shift, technology refresh, data and visibility engineering, process and automation) and insists the first is the hardest. Culture here means throwing a lot of not-my-problem out of the window, reskilling people, and replacing consequence management (finding the culprit) with a culture that accepts failure.

Automation comes last on purpose. "Automation is after you know what you need to do and then automation does what it does," Sinha said at Conf42 Site Reliability Engineering 2022. Analysis decides what is worth automating. He also wants processes measured and, where needed, removed: too many stage gates turn structure into shackles.

## What is visibility engineering?

It is his name for the data layer that gives SREs something better than Excel. The first stage was ITSM analysis: a machine learning model, with separate pipelines per customer because each has different incident thresholds and ways of working, that categorises incidents automatically from historical records, showing what the problem is rather than where. The data is integrated across customers rather than centralised, because GDPR and many different toolchains rule out one big data lake. Sinha is explicit: they are not building a data lake.

The second stage is log analysis with dynamic, moving-average thresholds and predictions, correlating dependent and independent variables across component and system data. The abstract adds the details the talk skips: ARIMA as an example model, data captured every five minutes, and a correlation matrix of around 20 to 30 parameters per machine.

## What does an operator do with a prediction?

This is the question most AIOps pitches dodge, and the best part of the talk. ITIL is built around incident and change management, and problem management is reactive. If a prediction says something will break eight to ten hours from now, what is the standard procedure? Their answer: when a prediction says it will go wrong (Sinha mentions a 75% mark), the squad's SRE leads a project to bend the trend down before it becomes an incident. That only works if the predictions are accurate, which is why he says organisations need to invest in data science.

The second process change was a failure budget for application change management. Each team gets credits based on its historical change performance; while it has credits it can move through the quality gates freely, and after a breach or two it goes back to the full gates. It is a neat way of rewarding teams that have earned the right to take risk.

## What went wrong?

His challenges list is candid: people use transformations to chase numbers when the return is long-term, heavy governance gets in the way, organisations work from spreadsheets instead of tools, and leaders avoid bold decisions. His closing analogy for error budgets is a smartwatch: you look at the numbers every day to see whether you are improving.

## Who should watch

Leaders rolling out SRE in a large IT services or managed-services organisation, and anyone wondering how ML predictions fit into an ITIL world. Engineers looking for implementation detail on the models will find the talk light on it.

## Related Conf42 talks

- Niladri Choudhuri on [SRE anti-patterns](https://www.conf42.com/Site_Reliability_Engineering_2022_Niladri_Choudhuri_sre_antipatterns), also at Conf42 SRE 2022.
- Christopher Harrison on [changing culture, not just tools](https://www.conf42.com/DevOps_2023_Christopher_Harrison_change_culture__not_just_tools) at Conf42 DevOps 2023.
- Michele Dodic on [chaos experiments under the lens of AIOps](https://www.conf42.com/Chaos_Engineering_2022_Michele_Dodic_chaos_experiments_under_the_lens_of_aiops).

[Watch Rohit Sinha's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Rohit_Sinha_transformation_cultural_shift_data_science)

[Watch the talk on YouTube](https://youtu.be/SQ1esrAJk9g).

## Watch the talk

[Transformation & Cultural Shift using Site Reliability Engineering (SRE) & Data Science](https://www.conf42.com/Site_Reliability_Engineering_2022_Rohit_Sinha_transformation_cultural_shift_data_science) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
