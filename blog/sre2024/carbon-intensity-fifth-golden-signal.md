# Carbon intensity should be the fifth golden signal

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/carbon-intensity-fifth-golden-signal

In short: Pini Reznik (re:cinq) at Conf42 SRE 2024 on adding Software Carbon Intensity to the golden signals and running carbon budgets like error budgets

Latency, traffic, errors and saturation tell you whether a service is healthy. None of them tells you what it costs the planet. At Conf42 SRE 2024, Pini Reznik, co-founder and CEO of re:cinq, argued that SREs are the people best placed to fix that: add Software Carbon Intensity as a fifth golden signal and treat emissions with the same SLO machinery that already governs reliability.

## Why should an SRE care about carbon?

Reznik builds the case quickly. The world emits about 56 billion tons of carbon equivalent a year. COVID cut that by about 5% in 2020, and a year later it was as if it never happened. The IT industry emits roughly 3 to 5% of the total, more than aviation, and on current trends that could reach 14% by 2040 as AI and cloud grow.

Regulation is catching up. The EU's Fit for 55 commits member states to cut emissions by 55% by 2030, and CSRD reporting is now required of large enterprises. Reporting is only the first step: his expectation is fines and carbon taxes on whoever does not reduce. And because your cloud provider's scope 1 and 2 emissions become your scope 3, you will need detailed, near real-time numbers from your suppliers, more like a nutrition label than an annual report.

## What does not work

He names three traps. Greenwashing, now under a new EU directive that requires companies to prove their claims. Carbon offsets, most of which, he says, are not real. And follow the sun, chasing greener grids across regions, which sounds good but needs spare capacity in each region, ignores embodied carbon and idle energy, and gets worse if everyone moves to Norway at once.

## SCI, measured like an SLI

The core proposal uses the Green Software Foundation's Software Carbon Intensity specification: energy consumed by the software, times the carbon intensity of the grid (Poland runs about 80% on coal, Norway and Sweden almost entirely on green energy), plus embodied hardware emissions, per functional unit such as an API call. Pini Reznik said at Conf42 SRE 2024 that we should "start using the fifth golden signal", and then run it like an SLO: measure today's emissions and set that as the initial target, eliminate the obvious waste, lower the target step by step, and nudge teams when they break it. An error budget, only the budget is carbon.

Measurement is the hard part, and he is honest about the tooling. Kepler exports Kubernetes energy consumption to Prometheus using eBPF; Scaphandre works at the bare-metal and kernel level. re:cinq's own open source Aether converts energy and embodied carbon in cloud and on-prem systems into emissions using the live grid mix. Below that, profilers can attribute energy down to the line of code.

## Where are the cheap wins?

His advice is to "kill the zombies, descale your clusters", right-size everything, autoscale, and consider ARM over x86. Running stable services and spiky batch jobs in the same cluster over-provisions it; splitting them can shrink a cluster sometimes by 50%. Do not spin up an environment for every commit nobody tests. Do not buy availability the business does not need: more nines mean more redundancy and more emissions. Ask whether you need Cassandra when a small Postgres would do.

Hardware lifespan matters too, because embodied carbon is spent before the server is switched on. He cites Amazon extending server life to six years and saving $900 million along with the emissions. His rule of thumb from re:cinq's work: about 50% off by removing infrastructure waste, then another 20 to 30% from optimising software.

And the bananas from his opening question? About 110 grams of CO2 each. Not that bad. Air-freighted asparagus is the real villain.

## Who should watch

SREs and platform engineers who will be asked for carbon numbers before long, and anyone who wants a reason to delete idle clusters that finance will also like. His closing homework: read Building Green Software and start measuring.

## Related Conf42 talks

- Neel Shah on [green and sustainable software](https://www.conf42.com/DevOps_2024_Neel_Shah_green_sustainable_software) at Conf42 DevOps 2024.
- Clifton Reddy on [green code](https://www.conf42.com/DevSecOps_2024_Clifton_Reddy_green_code_sustainable) at Conf42 DevSecOps 2024.
- Julia Ziebinska on [reducing the web's carbon emissions](https://www.conf42.com/JavaScript_2023_Julia_Ziebinska_better_web_reducing_carbon_emissions) at Conf42 JavaScript 2023.

[Watch Pini Reznik's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Pini_Reznik_error_carbon_empowering)

[Watch the talk on YouTube](https://youtu.be/9S7A--sNdPc).

## Watch the talk

[From Error Budgets to Carbon Budgets: Empowering SREs for Eco-Efficiency](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Pini_Reznik_error_carbon_empowering) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
