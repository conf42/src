# Battery chips need power estimates that update as the design does

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/adaptive-power-estimates-for-battery-chips

In short: Block's Puneet Gupta at Conf42 SRE 2025 on adaptive power calculation in battery-operated chip design, from architecture to sign-off.

A power budget fixed at the architecture stage is a forecast, and chip designs never stop changing after the forecast is made. Puneet Gupta, principal ASIC physical design engineer at Block, argued at [Conf42 Site Reliability Engineering 2025](https://www.conf42.com/sre2025) that power calculation for battery-operated chips should be adaptive: re-estimated at every design milestone from the best data available, with automation flagging gaps and feeding mismatches back to the teams that can fix them.

Fair warning for the SRE crowd: this is a hardware talk about ASIC flows, toggle files and power grids. The reliability lesson is general, though. It is the hardware cousin of a capacity plan that goes stale the moment it is written.

## Why static power numbers drift

Gupta walks through the stages of a chip project (architecture, RTL, physical design, sign-off) and the parameters that move between them: switching activity files, load capacitance, frequency and voltage. Features added late, especially high-frequency switching ones, change the power picture and cascade. A design that grows in area needs more current, which means a more robust power network, which adds load capacitance and power again.

The current practice he describes is a fixed calculation from the architecture spec plus static assumptions about area growth. His example of how that goes wrong: during area recovery a designer swaps in leakier low-threshold cells that shrink area but raise power. Mix enough of those decisions together and you get a suboptimal design with higher consumption, lower performance and a battery that drains fast.

## Recalculate at every milestone

The adaptive method starts with a comprehensive estimate from the preliminary spec, padded with statistical models built from prior designs and technology experience. Then it refines as real data arrives: workload analysis and simulation once RTL exists, more realistic load capacitance and toggle rates after placement, clock tree synthesis and routing, and rigorous checks at sign-off across functional and DFT activity files and every operating mode.

He gives input-quality thresholds for each phase. Early on, at least 45% of sequential elements and I/Os should have annotated activity, with parasitic data assumed to be mostly modelled. By the end of place and route he expects toggle-rate coverage in the 95 to 100% range and parasitic completeness of 85 to 100%. Tracking those numbers tells you how much to trust the estimate in front of you.

## Automate the nagging

The automation layer is the part that will look familiar to anyone who has built CI. The flow uses an activity file if it exists and falls back to a pessimistic toggle rate if not. It flags missing activity files, missing libraries or suspiciously low toggle rates and routes the report to the right owner, whether that's architecture, RTL or physical design. Predictive models fill gaps, for example estimating activity when the DFT file is missing, and a shared dashboard keeps all teams looking at the same numbers. Checkpoints in synthesis and place and route write power reports automatically, so a jump between phases is easy to trace to its cause.

## The results, and a nice feedback story

Power distribution network work rides on the better estimates: size the grid to the real current demand, avoid IR drop and electromigration, leave routing room for clocks and signals, and use power gating and dynamic voltage and frequency scaling where logic can idle.

Gupta reports savings in the 30 to 40% range from these techniques, 37% in his own case, along with a 42% performance-efficiency improvement with no area penalty and 2.8 times better battery longevity on a high-frequency battery-operated device. His favourite example of feedback in action: four cores switching simultaneously drew too much power, so the architecture team staggered turning them on by load, and spread the switching when all four were needed. He also notes the honest cost: ML-assisted calculation needs compute and runtime.

## Who should watch

Physical design and power engineers working on battery-operated silicon, and platform or EDA tooling engineers who build flows for them. Software SREs can watch it as a well-argued case for treating estimates as living data, but there is no cloud content here.

## Related Conf42 talks

- [Power efficiency in semiconductor design with backside power delivery](https://www.conf42.com/Golang_2025_Ramalinga_Reddy_Kotapati_semiconductor_power_efficiency), Ramalinga Reddy Kotapati (Intel Corporation), Conf42 Golang 2025
- [AI-powered observability in semiconductor design](https://www.conf42.com/Observability_2025_Naveen_Desai_design_semiconductor_40), Naveen Desai (Marvell Technology), Conf42 Observability 2025
- [Environmental benefits of efficient power moding in vehicle software](https://www.conf42.com/Machine_Learning_2025_Ravinder_Katla_sustainability_vehicle_software), Ravinder Katla, Conf42 Machine Learning 2025

[Watch Puneet Gupta's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Puneet_Gupta_adaptive_power_optimization)

[Watch the talk on YouTube](https://youtu.be/orlZ0ZybIXE).

## Watch the talk

[Adaptive Power Optimization: Enhancing Efficiency and Reliability in Battery-Operated Chip Design](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Puneet_Gupta_adaptive_power_optimization) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
