# An m4.large in Ireland emits about 5 grams of CO2 an hour

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/iot2023/your-cloud-emits-co2-measure-it

In short: Olivier Bierlaire (Carbonifer) at Conf42 IoT 2023 on measuring cloud carbon with the SCI formula, then cutting it by right-sizing and carbon-aware shifting

Moving to the cloud doesn't make emissions disappear, it moves them into your scope 3. At Conf42 IoT 2023, Olivier Bierlaire, founder of Carbonifer, shows how to estimate what your cloud infrastructure emits with the Green Software Foundation's Software Carbon Intensity (SCI) formula, which tools fill in the numbers you can't see, and how to cut the total with right-sizing, region choice and carbon-aware scheduling.

It is one of the more practical sustainability talks around: a worked calculation, a tool list, and a set of reductions you could start on Monday.

## How big is the problem?

His figures: data centres use 20 to 25% of the electricity consumed by the digital sector, which itself is about 1.3% of electricity worldwide, excluding crypto mining (IEA). Digital technology accounts for around 4% of greenhouse gas emissions and its energy use grows about 9% a year (The Shift Project). The cloud emits about 330 megatons of CO2 a year, comparable to France or the UK, and more than civil aviation.

Companies have reasons to care beyond conscience: ESG funds, hiring and retention, customer retention, cost, and regulation. He covers the EU's CSRD (large companies from 2024, listed SMEs from 2026, scopes 1, 2 and 3), the SFDR for financed emissions, and the SEC climate disclosure rule with scope 3 optional.

## Where does cloud fall in the GHG scopes?

Scope 1 is direct emissions (your diesel generator), scope 2 is purchased energy (your electricity bill), scope 3 is everything else in the value chain. On a private cloud, the electricity is scope 2 and the servers you bought are scope 3. On a public cloud, it is all scope 3. Where scope 3 ends is up to you: Mozilla's 2019 report counted people using Firefox and found 98% of its footprint came from product use.

## The SCI formula, worked through

SCI adds usage emissions (energy × PUE × grid carbon intensity) to a share of embodied emissions from manufacturing, delivery and disposal of the hardware. His example, from the slides:

- An AWS m4.large (2 vCPU, 8 GB RAM) at 50% use: about 10 Wh, or 0.01 kWh.
- PUE in AWS Ireland: 1.2.
- Grid intensity in Ireland: 316 gCO2/kWh.
- Usage: 0.01 × 1.2 × 316 = 3.8 gCO2eq per hour.
- Add 1.2 g of embodied emissions per hour and the SCI is 5 gCO2eq per hour.

The units are CO2 equivalent because generation also emits gases like methane, which he puts at 84 times more potent than CO2.

Grid intensity and PUE are easy to find (Electricity Maps shows live grid intensity). The hard parts on a public cloud are the hardware's energy profile, which CPU and memory you actually have, embodied emissions, and future energy mix. Estimates and coefficients help, but carefully: an energy-efficient Arm-based Graviton instance can come in under 1 on the coefficient scale while a legacy CPU climbs to 8.

## Which tools fill the gaps?

From one-click to fine-grained: the AWS Carbon Footprint Tool, Google Cloud Carbon Footprint and the Microsoft Azure Sustainability Calculator for monthly per-account totals; Cloud Carbon Footprint, open source, which reads your cloud bills and gives daily emissions; Scaphandre, which measures real CPU power if you have physical machines; the Climatiq and Boavizta APIs, which take an instance type and duration and return usage and embodied emissions; and his own open-source Carbonifer, which reads a Terraform project and estimates emissions before you apply it. The Green Software Foundation's awesome-green-software list has more.

## Cutting it: FinOps, then carbon awareness

The reductions start with the obvious: optimise the code so you don't buy bigger machines to hide it, pick the right instance type and the latest CPU generation, and right-size. A well-run hyperscaler beats a room of underused on-premises servers kept for traffic spikes. FinOps practices like night-time shutdowns and autoscaling groups save money and carbon together. One caveat: reserved instances save a lot of money, but you still run the same number of instances and emit the same CO2.

Region choice is the cheapest big lever: on Google Cloud's European regions he shows Paris at about 70 grams of CO2 per kWh and europe-central2 above 700.

Then the carbon-aware patterns:

- **Temporal shifting**: run batch work, video processing, model training, DB indexing, when the grid is cleaner, as Google does for its own workloads.
- **Demand shaping**: do less when the grid is dirty, such as dropping video quality or running fewer CI workers, so PRs build a little slower during a CO2 peak.
- **Spatial shifting**: route load to the greenest region. A HotCarbon'23 paper he cites added grid carbon intensity to a multi-cloud load balancer and cut emissions by 21% with no latency compromise, or 51% with acceptable latency.

Olivier Bierlaire said at Conf42 IoT 2023: "You cannot reduce what you cannot measure." Collect usage metrics, estimate kWh, estimate grams per hour, then reduce and schedule.

## Who should watch

Platform engineers and FinOps people asked to report cloud emissions, and anyone who'd like a defensible number instead of a vendor dashboard they can't explain.

## Related Conf42 talks

- Dr. Anubha Jain on [green IoT](https://www.conf42.com/Internet_of_Things_IoT_2023_Dr_Anubha_Jain_green_sustainability_smart_living) at Conf42 IoT 2023.
- Pini Reznik on [error budgets and carbon](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Pini_Reznik_error_carbon_empowering) at Conf42 SRE 2024.
- Julia Ziebinska on [reducing the carbon emissions of the web](https://www.conf42.com/JavaScript_2023_Julia_Ziebinska_better_web_reducing_carbon_emissions) at Conf42 JavaScript 2023.

[Watch Olivier Bierlaire's talk](https://www.conf42.com/Internet_of_Things_IoT_2023_Olivier_Bierlaire_your_cloud_emits_co2)

[Watch the talk on YouTube](https://youtu.be/kFX9E5PkqLo).

## Watch the talk

[Your cloud emits CO2](https://www.conf42.com/Internet_of_Things_IoT_2023_Olivier_Bierlaire_your_cloud_emits_co2) at Conf42 Internet of Things (IoT) 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
