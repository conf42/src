# Moving the power grid to the back of the chip frees the front for signals

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/golang2025/backside-power-delivery-chips-intel

In short: Intel physical design lead Ramalinga Reddy Kotapati at Conf42 Golang 2025 on backside power delivery, nano-TSVs and why sub-2nm chips need them.

For decades, chips have carried power and signals on the same side of the wafer, fighting over the same metal layers. At Conf42 Golang 2025, [Ramalinga Reddy Kotapati](https://www.conf42.com/Golang_2025_Ramalinga_Reddy_Kotapati_semiconductor_power_efficiency), Technical Lead Physical Design Engineer at Intel, explained backside power delivery networks (BSPDN): move the power to the back of a thinned wafer, feed it through nano through-silicon vias, and give the front side back to signals.

Fair warning on scope: this is a semiconductor physical design talk, with no Go in it. It earns a place on a software engineer's watch list because it explains a change in the hardware your services will run on, and it is one of the more unusual sessions in the Conf42 Golang archive.

## The front side has run out of room

Ramalinga starts with how a conventional chip is wired. With, say, 15 metal layers, the top ones carry power, the next ones the clock, and only what is left is available for signal routing. At five nanometres and below, he says, power delivery can take around 40% of routing resources. As wires shrink, IR drop (the voltage lost along the power network) gets worse, supply voltages approach 0.7 volts so every millivolt of droop matters, and switching activity adds power supply noise that hurts timing predictability.

In short, the power grid has become the noisy neighbour that takes the best parking spots.

## Flip the wafer, drill tiny vias

Backside power delivery moves most of the power routing to the back of the chip. To make that possible, the silicon substrate is thinned dramatically, and power reaches the transistors through nano-TSVs: vias he describes as under 200 nanometres in diameter, with very high aspect ratios. A dedicated backside metal stack, built with advanced copper metallisation, carries the power network.

The payoff he walks through comes in three parts. Lower IR drop and a more stable supply, because the power network is short and wide. More routing resources for signals on the front, so interconnects get shorter and crosstalk drops. And fewer front-side metal layers for the same design, which he puts at roughly seven or eight instead of ten to fifteen.

## Manufacturing is the hard part

A good portion of the talk covers what has to go right in the fab: thinning wafers with tight thickness control across a 300-millimetre wafer, etching near-vertical TSV sidewalls, and placing TSVs to manage thermal gradients, since heat now has a different path out of the chip. On the design side, he describes machine learning used to optimise the power network and TSV placement, and 3D electromagnetic simulation that he says correlates closely with measurements on real silicon.

## Who is shipping it

Ramalinga surveys the big three. Intel's implementation is PowerVia, which he ties to its 18A generation. TSMC is investing in backside power for its two-nanometre-class process, and Samsung is working on vertical power delivery with its own TSV designs. He compares the three on power efficiency, TSV yield and current density, with Intel ahead in his figures, and closes on costs: higher manufacturing cost per wafer, balanced by efficiency gains that he expects to pay back for data-centre parts.

The audio is hard going in places and some of the figures are best read off the slides, so watch with them open.

## Who should watch

Hardware-curious software engineers who want to know why the next generation of server CPUs will look different, and anyone in performance or capacity planning who likes to know where efficiency gains come from. Chip designers will find it a compact survey.

## Related Conf42 talks

- [Ramalinga's earlier talk on moving from FinFET to Gate-All-Around transistors](https://www.conf42.com/Internet_of_Things_IoT_2024_Ramalinga_Reddy_Kotapati_chip_technology) at Conf42 IoT 2024, the transistor half of the same story.
- [AI-Powered Observability in Semiconductor Design](https://www.conf42.com/Observability_2025_Naveen_Desai_design_semiconductor_40) by Naveen Desai, on monitoring the design flow itself.

[Watch Ramalinga Reddy Kotapati's talk](https://www.conf42.com/Golang_2025_Ramalinga_Reddy_Kotapati_semiconductor_power_efficiency).

[Watch the talk on YouTube](https://youtu.be/_rmxRErGpN4).

## Watch the talk

[Unlocking the Future of Power Efficiency in Semiconductor Design with Backside Power Delivery](https://www.conf42.com/Golang_2025_Ramalinga_Reddy_Kotapati_semiconductor_power_efficiency) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
