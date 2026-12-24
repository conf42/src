# Gate-all-around fixes the transistor and hands the problems to layout

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/iot2024/gate-all-around-physical-design

In short: Ramalinga Reddy Kotapati (Infineon Technologies) at Conf42 Internet of Things (IoT) 2024 on what the move from FinFET to GAA means for chip physical design

Gate-all-around transistors buy roughly 20% better power, 15% better performance and 30% better area than FinFET at advanced nodes, according to Ramalinga Reddy Kotapati of Infineon Technologies at Conf42 Internet of Things (IoT) 2024. His talk is about the bill that comes with those gains: denser, rule-heavy layouts that push more of the work onto physical design and EDA tools.

It is an unusual talk for an IoT event, one level below the device: what happens inside the chips that every sensor, gateway and accelerator runs on.

## Why did the industry move past FinFET?

Kotapati walks the lineage. In a planar transistor the gate sits on top of the channel and has limited control over it. FinFET raised the channel into a fin and wrapped the gate around three sides, which brought faster switching, higher current density and lower leakage, and you can put multiple fins under one gate for more drive strength.

At 3 nm and 2 nm, FinFET scaling runs out of road; the slides name channel width variation as one of the issues. Gate-all-around (GAA) surrounds the channel completely, and stacks planar channels vertically, which raises the effective channel width. More drive current, less leakage, lower power.

His summary of the shift is blunt. "So we have to adopt like advanced EDA tools," Ramalinga Reddy Kotapati said at Conf42 Internet of Things (IoT) 2024, and the rest of the talk explains why.

## What gets harder for physical design?

This is the core of the talk. GAA moves complexity from the device to the layout:

- **Layout complexity**: many more design rules, and more of them interacting.
- **Interconnect**: reduced metal pitches need smarter routing, and via optimisation (multi-cut vias) becomes critical for performance and yield.
- **Power distribution**: with thinner metals, IR drop and electromigration need planning up front, or the design ends up burning power it shouldn't.
- **Multi-patterning**: metal layers and even standard cell pins are multi-patterned, so placement legalisation and routing have to respect those rules or you get shorts, DRC violations and congestion.

## Which tools and techniques does he lean on?

His answer is better EDA. AI-powered tools that predict layout issues early and speed up convergence. Multi-patterning-aware placement and routing. Support for 3D-IC design, including through-silicon vias and die-to-die interfaces.

On the design side he lists standard cell optimisation for GAA (track height reduction, pin access), careful clock tree synthesis with multi-point CTS to control latency and skew, shielding and buffer insertion for signal integrity as nets get more dominant, and design-for-manufacturing rules so the chip after fabrication matches the chip in the tool. For high-density designs he adds thermal management, statistical on-chip variation analysis (POCV) for process variation, non-default routing rules on higher metals for crosstalk, planning which clocks really need a full tree, and Network-on-Chip architectures for on-chip data movement.

## Where is it heading?

His outlook: 3D integration, stacking dies built on different technologies in one package; EDA tools for quantum designs; and tighter integration of analog and mixed-signal blocks. And more AI-driven methodology throughout, to keep design and manufacturing correlated as scaling continues.

## Who should watch

Physical design and backend engineers who want a compact checklist of what GAA changes, and software or IoT engineers curious about why chip schedules and costs keep climbing at the leading edge. The delivery is dense with acronyms and light on worked examples; treat it as a map of the problem areas.

## Related Conf42 talks

- Ramalinga Reddy Kotapati on [backside power delivery for power efficiency](https://www.conf42.com/Golang_2025_Ramalinga_Reddy_Kotapati_semiconductor_power_efficiency) at Conf42 Golang 2025.
- Naveen Desai on [AI-powered observability in semiconductor design](https://www.conf42.com/Observability_2025_Naveen_Desai_design_semiconductor_40) at Conf42 Observability 2025.

[Watch Ramalinga Reddy Kotapati's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Ramalinga_Reddy_Kotapati_chip_technology)

[Watch the talk on YouTube](https://youtu.be/fs3lNnFNrS0).

## Watch the talk

[Revolutionizing Physical Design: Unlocking the Potential of FinFET to Gate-All-Around Technologies for Next-Gen Chips](https://www.conf42.com/Internet_of_Things_IoT_2024_Ramalinga_Reddy_Kotapati_chip_technology) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
