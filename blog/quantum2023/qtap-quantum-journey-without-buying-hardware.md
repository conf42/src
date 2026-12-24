# Start your quantum journey before the hardware is ready, not after

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/quantum2023/qtap-quantum-journey-without-buying-hardware

In short: Daniel Goldsmith and Pippa Spencer-Williams (Digital Catapult) at Conf42 Quantum Computing 2023 on why business users should upskill for quantum now

Quantum computers today are small, noisy and of little direct use to most businesses, and that is exactly why Daniel Goldsmith and Pippa Spencer-Williams of Digital Catapult think you should start learning now. At Conf42 Quantum Computing 2023 the pair walk through what a qubit actually is, why the current NISQ machines are limited, which near-term use cases look plausible, and how Digital Catapult's free quantum Technology Access Programme (qTAP) gets end users hands-on before they have to bet any money.

It is an introduction pitched at business and technical decision makers, not physicists. If you already know your Hadamard from your CNOT, skip to the second half.

## What is a qubit, minus the maths?

Daniel Goldsmith, Senior Quantum Computing Technologist, uses a thought experiment he calls the quantum egg timer. It starts full and ends empty like the kitchen version, but because sand comes in lumps (quantum means a lump) it cannot be half full halfway through. Measure it then, and half the time it is full, half the time empty. A qubit driven by a pulse of exactly the right frequency and duration lands in the same kind of superposition.

His one-line version of why that matters: classical computers read a book letter by letter. "Whereas quantum computer is like reading the whole book all at the same time," Daniel Goldsmith said at Conf42 Quantum Computing 2023. He adds entanglement, notes that it underpins quantum key distribution, and then walks a two-qubit circuit (a Hadamard gate, a controlled two-qubit gate, a measurement) mainly to show where today's hardware runs out of road.

## Why can't today's quantum computers do much yet?

Three reasons, all visible in that tiny circuit:

- **Noise limits gate depth.** Stack too many gates and the signal washes out.
- **Too few qubits.** Useful work needs thousands of error-free qubits; IBM's Osprey had 433 noisy ones in 2022.
- **Limited connectivity.** A qubit may talk to only two or three neighbours instead of all of them.

The history slide runs from Feynman and Deutsch in 1985 through Shor's algorithm in 1994 and Grover's search in 1996, to the number fifteen being factorised on an NMR machine in 2002. The speculative end of the timeline puts a commissioned fault-tolerant quantum computer around 2035, with a question mark. Getting to millions of qubits, he stresses, needs fundamental research breakthroughs, error correction (grouping physical qubits into logical ones) chief among them.

Until then the workhorse is the variational quantum algorithm: a parameterised circuit runs, a classical optimiser scores the output and feeds new parameters back, and the loop repeats. A quantum computer trained by a classical one, which is a nice inversion of the usual hype.

## Which use cases are realistic in the near term?

Pippa Spencer-Williams, Senior Innovation Partner, takes the business half. Her three buckets:

- **Optimisation** via quantum annealing or variational algorithms: energy networks with ever more assets on them, telecoms networks, parcel and air cargo routing, factory flows.
- **Simulation of physical systems**: computational fluid dynamics over an aerofoil or a hull, and molecules for drug discovery, since a molecule is itself a quantum system.
- **Quantum machine learning**: speed, accuracy and scalability gains for existing ML workloads; network fault detection is one application being evaluated.

## What should a business do today?

Two things. First, sort out your encryption. Shor's algorithm could undermine RSA within a decade, the slides warn about store-now-break-later attacks, and the migration is not quick. "There is massive amounts of information encrypted using the RSA encryption today," Pippa Spencer-Williams said at Conf42 Quantum Computing 2023, and replacing all of it will take a long time, so the inventory should start now.

Second, avoid future shock. If quantum suddenly matters to a core business process, how long would your team need to catch up? Her argument is that a small investment in education today is cheaper than being on the back foot later.

## What is qTAP?

The programme is part of Digital Catapult's Quantum Data Centre of the Future project, which embeds a quantum computer in a classical data centre. qTAP runs for five months with 5-12 end-user participants, picked through an application, a questionnaire and a one-to-one interview. It moves through onboarding, discovery (education, masterclasses, hands-on training), experimentation on simulators, and demonstration, in three streams: fault tolerant, optimisation and quantum machine learning. Participants run algorithms on an ORCA photonic quantum computer, with consortium partners including ORCA, Riverlane, KETS, BT and PQShield. The 2023 open call opened in July.

## Who should watch

Managers and architects being asked whether quantum is worth a budget line, and anyone who wants a gentle, accurate primer on NISQ limits before reading vendor roadmaps. Researchers will find nothing new in the physics.

## Related Conf42 talks

- Peter den Haan on [the state of play in quantum annealing](https://www.conf42.com/Quantum_Computing_2023_Peter_den_Haan_annealing_state_of_play), the optimisation route Pippa Spencer-Williams mentions.
- Abhigyan Mishra on [algorithms for quantum benefit in the NISQ era](https://www.conf42.com/Quantum_Computing_2023_Abhigyan_Mishra_algorithms_quantum_benefit_nisq_era).
- Robert Slade on [the security implications of quantum computing](https://www.conf42.com/Quantum_Computing_2022_Robert_Slade_implications_for_security) at Conf42 Quantum Computing 2022.

[Watch Daniel Goldsmith and Pippa Spencer-Williams's talk](https://www.conf42.com/Quantum_Computing_2023_Daniel_Goldsmith_Pippa_Spencer_Williams_business_benefits)

[Watch the talk on YouTube](https://youtu.be/U8IsvkPMVNg).

## Watch the talk

[Journey into Quantum: How do I get started on the journey to realise business benefits from quantum computing?](https://www.conf42.com/Quantum_Computing_2023_Daniel_Goldsmith_Pippa_Spencer_Williams_business_benefits) at Conf42 Quantum Computing 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
