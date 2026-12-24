# Quantum-inspired algorithms trade some speed-up for scale you can use today

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/quantum2023/quantum-inspired-algorithms-scale-on-classical-hardware

In short: Abhigyan Mishra (BosonQ Psi) at Conf42 Quantum Computing 2023 on why NISQ limits push quantum-inspired optimisation onto classical hardware

If today's quantum hardware cannot hold your problem, borrow the physics and run it on the GPUs you already have. That is the pitch Abhigyan Mishra, Qiskit Advocate at BosonQ Psi (BQP), makes at Conf42 Quantum Computing 2023: quantum-inspired algorithms give up part of the theoretical speed-up in exchange for scalability, and for expensive industrial optimisation problems that trade is often worth taking.

He spends the first half on why the NISQ era hurts, and the second on what quantum-inspired actually means. It is a teaching talk with a practitioner's bias toward optimisation.

## Why can't we just run it on a quantum computer?

His tour of NISQ (noisy intermediate-scale quantum) limits is the clearest part:

- **Scale.** Around 120 usable qubits is, by his estimate, roughly the upper limit right now, and not every physical qubit is usable: some go to error correction, ancillas and support qubits.
- **Noise.** Qubits decohere and lose their state, and every gate adds error on top of the last one's. That caps circuit depth, and more qubits usually means deeper circuits.
- **Error correction.** Today's codes are not good enough, and the better the fidelity you want, the more qubits they eat.
- **Calibration and variability.** A qubit is a concept; the physical particles playing the role never behave perfectly identically.
- **Connectivity.** If two qubits are not neighbours on the chip, you route through SWAP gates, each built from three CNOTs. In his worked example, one logical two-qubit operation across the chip costs 48 physical gates.

## So what is quantum-inspired, then?

Classical algorithms that simulate selected quantum-mechanical principles to get a performance benefit. The two he leans on are superposition and tunnelling. Superposition gets simulated by keeping amplitude-like parameters (the alpha and beta of a qubit state) for each candidate and nudging them toward better solutions, so one step effectively explores several candidates. Tunnelling is borrowed for annealing: instead of climbing the hill out of a local minimum, the search is allowed to go through it. Entanglement, he says, is close to impossible to simulate classically, so quantum-inspired methods don't rely on it.

The trade-off, in his words: "On a real quantum hardware. We expect huge performance bonus, but scalability is an issue." Quantum-inspired flips it: smaller gains, real scale.

He also files QAOA, VQE and quantum neural networks under the quantum-inspired umbrella and calls them "quantum ready", meaning the same algorithm can move to real hardware once it exists. That is a looser use of the term than many would choose, but the point stands: design for both.

## Where does it pay off?

His speciality is quantum-inspired optimisation, split into evolutionary methods (quantum-inspired genetic algorithms, particle swarm, wolf optimisation) and annealing. The argument is about cost per evaluation. Gradient methods get stuck in local minima on non-convex functions; genetic algorithms escape them but burn compute evaluating whole populations. Simulated superposition lets a smaller population cover more ground, so the search converges in fewer generations.

The use cases he has worked on are airfoil and topology optimisation, where each fitness evaluation is a heavy simulation. "And the function which I'm trying to optimize is so computationally expensive that even if I'm able to reduce it by ten generations, the convergence rate, that means a lot," Abhigyan Mishra said at Conf42 Quantum Computing 2023.

He closes on why he likes the field: "So quantum inspired is sort of like one of my favorite things, because I get to enjoy quantum computing, and yet I don't have to worry too much about scalability."

## Who should watch

Engineers with nasty combinatorial or simulation-driven optimisation problems who keep being told to wait for fault-tolerant hardware. Also anyone who wants a patient, from-the-basics explanation of why NISQ machines struggle. If you want benchmarks, pair it with Peter den Haan's talk below; this one is conceptual.

## Related Conf42 talks

- Peter den Haan's [benchmark of quantum and quantum-inspired annealers](https://www.conf42.com/Quantum_Computing_2023_Peter_den_Haan_annealing_state_of_play), at the same event.
- His BosonQ Psi colleague Karthiganesh Durai on [quantum machine learning](https://www.conf42.com/Quantum_Computing_2023_Karthiganesh_Durai_qml_next_big_thing).
- Sarah Choudhary on [matching quantum algorithms to problems](https://www.conf42.com/Quantum_Computing_2025_Sarah_Choudhary_quantum_algorithms_problem) at Conf42 Quantum Computing 2025.

[Watch Abhigyan Mishra's talk](https://www.conf42.com/Quantum_Computing_2023_Abhigyan_Mishra_algorithms_quantum_benefit_nisq_era)

[Watch the talk on YouTube](https://youtu.be/RSI2-OQncKg).

## Watch the talk

[Quantum inspired Algorithms - As a means of getting Quantum benefit in the NISQ era of quantum computing](https://www.conf42.com/Quantum_Computing_2023_Abhigyan_Mishra_algorithms_quantum_benefit_nisq_era) at Conf42 Quantum Computing 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
