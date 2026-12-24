# Quantum computing in one sitting, from Shor to a three-qubit Qiskit circuit

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/quantum2023/quantum-computing-survey-shor-grover-qiskit

In short: Emmanuel Samir Harris at Conf42 Quantum Computing 2023 on quantum basics, key algorithms, hardware, error correction and a first Qiskit circuit

If you want the whole field mapped on one page before diving into any part of it, Emmanuel Samir Harris's talk at Conf42 Quantum Computing 2023 is that page. The freelance software developer runs from qubits and a short history through Shor's and Grover's algorithms, hardware types, the Qiskit and Cirq frameworks and error correction, to a small Qiskit circuit and the challenges still blocking large machines. The takeaway is a sober one for a talk whose title promises to unleash quantum power: the applications are real candidates, but scale and noise decide when any of them pay off.

Be clear about the scope: this is a survey for newcomers, closer to a well-organised lecture than a field report. There are no benchmarks, and the success stories stay at the level of an unnamed leading airline.

## What do you need to know first?

A qubit, unlike a bit, can sit in a superposition of zero and one, which lets a quantum computer work on many possible inputs at once for certain problems. Qubits can be built from trapped ions, superconducting circuits or single photons, and all of them are fragile: noise and error make it hard to hold a quantum state for long, which is why so much research goes into error correction and qubit quality.

The history segment runs from Richard Feynman's early-1980s proposal to simulate quantum systems with quantum hardware, through Peter Shor's 1994 factoring algorithm and Grover's search, to the first NMR and ion-trap experiments in the 1990s and IBM's 5-qubit and 16-qubit machines in 2016 and 2017.

## Which algorithms matter, and why?

Two do most of the work in the talk:

- **Shor's algorithm** factors large integers efficiently, and since much of today's encryption rests on factoring being hard for classical computers, it would render many current schemes insecure.
- **Grover's algorithm** searches an unsorted list of N items in roughly the square root of N steps instead of N. Harris first calls this an exponential speed-up, then states it correctly later in the talk as a quadratic one, which is the version to remember.

Around them he lists the usual application areas: quantum simulation for drug discovery (with the caveat that modelling large biological systems precisely is still hard), route and supply-chain optimisation, quantum annealing for logistics and finance, fluid dynamics for aerospace, robotic control, quantum machine learning, and cryptography in both directions, breaking current schemes and building quantum key distribution and quantum-resistant encryption.

## What does the hardware and software stack look like?

On hardware he contrasts superconducting qubits, popular because they scale but troubled by stability and noise, with trapped ions, which hold coherence longer. Topological qubits and photonic machines are the bets further out.

On software, Qiskit from IBM Quantum gives a high-level, accessible environment for building circuits and running them on simulators or real hardware; Cirq from Google offers lower-level, gate-by-gate control. Both come with active communities, tutorials and hackathons.

## How does error correction help?

Qubits are disturbed by their environment, by hardware imperfections and by the fragility of the states themselves, and errors get more likely as machines grow. Quantum error correction codes add redundancy so errors can be detected and corrected without directly measuring the fragile state. The best known is the surface code, built on a two-dimensional grid of qubits; colour codes and other topological codes are also being explored. Fault tolerance, he argues, is the milestone that turns quantum computing from experiment into infrastructure.

## What does the demo show?

A Jupyter notebook with Qiskit: a three-qubit, three-bit `QuantumCircuit`, an X gate on qubit 1, Hadamards on all three, a CNOT from qubit 0 to 1, and measurement of everything, printed as an ASCII diagram. It is adapted from the Qiskit circuit-visualisation docs, and it is a sensible first step. "When building a quantum circuit, it is often helpful to draw the circuit," Emmanuel Samir Harris said at Conf42 Quantum Computing 2023, and calling `print` or `draw()` on the circuit is how you do it.

## What still stands in the way?

Scaling up qubit counts, improving qubit stability and coherence times through materials science and engineering, and building the software tools that make all of it usable. His answer is collaboration across academia, industry and government, and across physics, computer science, mathematics and engineering.

## Who should watch

Developers and students who want a structured overview before picking a direction, or a refresher on the vocabulary before reading papers. If you already write Qiskit, the more specialised talks below will serve you better.

## Related Conf42 talks

- Abhigyan Mishra on [algorithms for quantum benefit in the NISQ era](https://www.conf42.com/Quantum_Computing_2023_Abhigyan_Mishra_algorithms_quantum_benefit_nisq_era).
- Karthiganesh Durai on [quantum machine learning as the next big thing](https://www.conf42.com/Quantum_Computing_2023_Karthiganesh_Durai_qml_next_big_thing).
- Myron Giannakis on [using Qiskit to create games](https://www.conf42.com/Quantum_Computing_2023_Myron_Giannakis_qiskit_to_create_games).

[Watch Emmanuel Samir Harris's talk](https://www.conf42.com/Quantum_Computing_2023_Emmanuel_Samir_Harris_unleashing_power_theory_practical_applications)

[Watch the talk on YouTube](https://youtu.be/tW4EX987tlM).

## Watch the talk

[Unleashing the Power of Quantum Computing: From Theory to Practical Applications](https://www.conf42.com/Quantum_Computing_2023_Emmanuel_Samir_Harris_unleashing_power_theory_practical_applications) at Conf42 Quantum Computing 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
