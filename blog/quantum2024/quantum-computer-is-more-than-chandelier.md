# The quantum computer is more than the golden chandelier

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/quantum2024/quantum-computer-is-more-than-chandelier

In short: Archit Srivastava (o9 Solutions) at Conf42 Quantum Computing 2024 on the full quantum hardware stack, the qubit architectures and India's quantum mission

Search for a picture of a quantum computer and you get the golden chandelier: a dilution refrigerator hanging from the ceiling. At [Conf42 Quantum Computing 2024](https://www.conf42.com/Quantum_Computing_2024_Archit_Srivastava_principium_hardware_ecosystem), Archit Srivastava, Senior Technical Consultant in data engineering at o9 Solutions and founder of the quantum hardware community AiQyaM, argues that the fridge is only the bottom of the stack, and that a country without people who understand the rest of it won't get useful quantum software either.

The talk is called Principium, Latin for the beginning, and it's pitched that way: an introduction to quantum hardware, the global market, and where India stands. Expect a guided tour rather than physics derivations.

## What is actually in a quantum computer?

Start at the bottom of the fridge. The qubits sit at around ten millikelvin, under layers of cryogenic shields, quantum amplifiers, superconducting coil lines and input microwave lines, with the temperature dropping at every stage on the way down. "It is not just the dilution refrigerator or the picture that we generally see of a quantum computer," Archit Srivastava said at Conf42 Quantum Computing 2024.

Above the qubits sits a whole classical machine. Control and readout electronics span room temperature down to the cold stages: readout transceivers built on FPGAs, DACs and ADCs that read many qubits at once, and cryogenic CMOS chips to ease the input/output bottleneck. Above that come firmware for hardware error mitigation, error correction, circuit and hardware optimisation, logic-level compilation, and finally the algorithms and user interfaces. If you come from classical systems, it's a familiar layer cake with a very cold bottom layer.

## Which qubit architecture wins?

None yet, which is the point of the section. Srivastava walks through three:

- **Superconducting qubits**, coupled through resonators, the route behind IBM's Condor chip with more than a thousand qubits.
- **Trapped ions**, controlled with laser beams that can entangle any two ions in the chain. He points to a compact trapped-ion demonstrator that fits into standard equipment racks, with modules for optics, readout, electronics and fibre routing.
- **Photonic qubits**, which use photons as the building blocks and, he argues, are easier to realise than superconducting machines.

The architecture matters for more than performance: which one a country can build depends on the materials and suppliers it has access to.

## How big is the market?

He quotes the market forecasts: the global quantum computing market was about $500 million in 2021 and is expected to reach $1.76 billion by 2026, a 30.2% CAGR, rising to $2.5 billion by 2030. Hardware alone was valued at $300 million in 2021, projected to hit $1.3 billion by 2027, dominated by IBM, D-Wave, Rigetti and IonQ with startups closing in. He counts 102 companies shaping the field and notes that the number grows constantly.

## Where is India in all this?

The National Quantum Mission plans to invest about INR 8,000 crore over five years in quantum computing, communication and sensing, skilled people, labs and testbeds. Srivastava lists the Indian ecosystem he's part of, from Quantum Computing India and BosonQ Psi to academic groups such as IIT Madras and TIFR, and expects India to become a significant contributor by 2030, with a focus on cryptography, simulation and AI applications. His theme throughout: quantum programmes need academia, industry and government working together.

Use cases get a quick roll call at the end: protein folding, quantum chemistry, design optimisation, supply chains, disease risk prediction and portfolio optimisation, on a 50 to 100 year horizon.

## Who should watch

Software people who have only ever seen quantum through an SDK and want a picture of the hardware underneath, and anyone tracking India's quantum ecosystem. Hardware engineers will find it introductory.

## Related Conf42 talks

- Archit Srivastava's earlier talk, [In Ignotis: quantum computing and astrophysics](https://www.conf42.com/Quantum_Computing_2023_Archit_Srivastava_in_Ignotis_introduction_astrophysics), which he recommends at the end.
- Sam Samuel on [quantum communication challenges in scaling quantum computers](https://www.conf42.com/Quantum_Computing_2022_Sam_Samuel_communication_challenges_scaling_quantum).
- Peter den Haan on [the state of play in quantum annealing](https://www.conf42.com/Quantum_Computing_2023_Peter_den_Haan_annealing_state_of_play).

[Watch the talk on YouTube](https://youtu.be/BuZ85d0w58c).

## Watch the talk

[Principium : Diving into the Quantum Hardware Ecosystem](https://www.conf42.com/Quantum_Computing_2024_Archit_Srivastava_principium_hardware_ecosystem) at Conf42 Quantum Computing 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
