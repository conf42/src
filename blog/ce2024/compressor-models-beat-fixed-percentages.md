# Your gas compressor is a planning bug worth millions a year

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/compressor-models-beat-fixed-percentages

In short: Eugene Lykov (Visionis) at Conf42 Chaos Engineering 2024 on why rotary equipment breaks simulation tools and what flat fuel-gas estimates cost

Most oil and gas companies plan 20 years of production with a fudge factor: take a fixed percentage off the top for the gas the plant burns itself, and move on. At Conf42 Chaos Engineering 2024, Eugene Lykov, Senior Software Engineer at Visionis, argues that this flat percentage is a slow, cumulative modelling error, and that the culprit is the hardest machine in the plant to simulate: the rotary compressor.

It is an unusual talk for a chaos engineering conference. There are no fault injections and no Kubernetes. The chaos here is physical: a machine whose operating point never sits still, and software that pretends it does.

## What do engineers model well, and where does it fall apart?

Lykov starts with the engineering idea of a process: a chain of tasks that turns inputs into an output, whether that is a car plant, a brewery or an oil refinery. Any of them can be written down as a mathematical model. His ladder of difficulty is a useful one:

- **Modelled best:** single physical parameters (temperature, pressure, flow rate, energy). Excel handles these when the relationships are simple and linear.
- **Modelled well:** well-described combinations such as thermodynamics, hydrodynamics and chemical reactions.
- **Modelled not so well:** machines where many parameters move together, above all industrial rotary equipment such as compressors (for gases) and pumps (for liquids).

## Why is a compressor so hard to simulate?

A compressor's job sounds trivial: raise the pressure of a gas. The problem, in Lykov's word, is variation. Every model of machine has its own performance curves, a fingerprint that ties pressure ratio, flow rate and power together for a specific impeller at a specific rotation speed. Change the speed and the whole map shifts. Multiply that by every hardware design on the market, then run machines in parallel or in series so they influence each other.

"So literally it is almost impossible to do universal software solution," Eugene Lykov said at Conf42 Chaos Engineering 2024.

Commercial process simulators exist, and he names Aspen, ProSim and SimTech among the powerful ones. His complaint is flexibility: they are mostly proprietary and closed, they simplify, and they tend to skip rotary complexity. If your machine does not fit, you can file a support request and wait for the next version, sometimes for years, or build your own.

## What did the home-grown model actually do?

Lykov's own example comes from a company with a full simulation model of a project's assets, where everything simulated fine except the compressors: a series of 16 MW machines driven by gas turbines, with various impellers installed. He built separate Python models for each part of the chain (compressor, shaft, turbine, fuel gas), passing values along from pressure, flow rate and RPM through mechanical power and losses to heat power, calorific value and gas composition. By approximating the performance curves, the combined model calculated fuel gas consumption per machine across the whole operating range.

The neat trick was integration. The Python code plugged into Petroleum Experts software through its OpenServer interface, driven from Python via pywin32, an interface that was originally used to pull out reports. Nobody had to replace the existing modelling stack; the precise compressor model just slotted in beside it.

## Why does the precision matter?

Fuel gas burned by compressors is product the company never sells. On a typical 20-year production profile, Lykov compares three lines: raw production, production minus a fixed own-use percentage, and the simulated figure. The gap between the last two looks small in any one year, but it compounds, and he puts the scale at up to hundreds of millions of dollars per year on big projects. The divergence is visible by the middle of the project's life.

The sharper point is the abandonment phase, when production can no longer be profitable and decommissioning should start. A wrong own-use estimate moves that date. In his example the two estimates land almost a year apart, a year in which costs exceed profits. His summary is blunt: take the conservative average and probably lose millions later, or invest in modelling software now.

## Who should watch?

Engineers who build software for industrial operators, anyone curious how digital twins of physical plant get made, and SREs who like seeing capacity planning in a domain where the hardware is the size of a house. It is a short talk, a problem statement plus one worked example, closing with a call for more open-source work between industry and the software world. Do not expect code on screen.

## Related Conf42 talks

- Avinash Sista on [vectorized motor health monitoring for industrial operations](https://www.conf42.com/DevOps_2026_Avinash_Sista_maintenance_industrial_ai) at Conf42 DevOps 2026.
- Muruga Angamuthu on [ML platforms for industrial IoT predictive maintenance](https://www.conf42.com/Platform_Engineering_2025_Muruga_Angamuthu_industrial_iot_maintenance) at Conf42 Platform Engineering 2025.
- Gunnar Grosch on [resilience modeling for better hypotheses](https://www.conf42.com/Chaos_Engineering_2024_Gunnar_Grosch_hypothesis_development_resilience_modeling), at the same event.

[Watch Eugene Lykov's talk](https://www.conf42.com/Chaos_Engineering_2024_Eugene_Lykov_shaping_tomorrow_advancements)

[Watch the talk on YouTube](https://youtu.be/aDTeOh-1n-M).

## Watch the talk

[Shaping Tomorrow: Exploring the Advancements and Persistent Effects of Industrial Equipment Modeling](https://www.conf42.com/Chaos_Engineering_2024_Eugene_Lykov_shaping_tomorrow_advancements) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
