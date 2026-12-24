# Quantum software is still in its transistor era

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/rustlang2024/quantum-software-is-still-in-its-transistor-era

In short: Abhinav Chunchu (Lowes Inc) at Conf42 Rustlang 2024 on what qubits, Shor and Grover mean for software engineers, and why testing gets harder

Quantum computers will not run your browser, and they will not replace your servers. They are for a narrow set of problems classical machines cannot touch, and software engineers will need new habits to program them. That is the argument Abhinav Chunchu, a Senior Software Engineer at Lowes Inc, makes at Conf42 Rustlang 2024, in a tour from qubits to error correction aimed at developers rather than physicists.

A note on scope: despite the Rust-flavoured title, this is a quantum computing primer for software engineers. Rust barely features. The talk is about what changes in algorithm design, languages, testing and security when the hardware stops being a stream of zeros and ones.

## What is different about a qubit?

Abhinav's baseline is simple. A classical bit is zero or one. A qubit can sit in a superposition of both until you measure it, and entanglement ties qubits together so one's state is correlated with another's. His example of scale: a 50-qubit machine can represent 2 to the power of 50 states, around 1.13 times ten to the fifteenth. He is careful about the other half too, saying quantum computers are not for browsing or streaming. They exist to calculate certain problems classical computers cannot.

## Two algorithms every engineer should know by name

He spends most time on Shor's and Grover's algorithms.

- **Shor's algorithm (1994)** factors large integers in polynomial time, which threatens RSA. Abhinav's headline comparison: a 2048-bit RSA key takes about 300 trillion years classically, and a fault-tolerant quantum computer could in theory do it in 10 seconds.
- **Grover's algorithm (1996)** gives a quadratic speed-up on unstructured search. In a database of one million unsorted entries, he says a classical machine checks about 500,000 on average and Grover needs about 1,000 quantum operations. It does not break cryptography outright, it lowers the effective security level.

Then comes the reality check he does not hide. Breaking a 2048-bit key with Shor, he says, needs on the order of twenty million qubits, "far beyond the current capabilities". His market slide puts today's machines at an estimated 800 qubits, with IBM leading, and IBM's Eagle processor at about 127. On the defensive side, he notes NIST is evaluating post-quantum candidates and names CRYSTALS-Kyber and CRYSTALS-Dilithium as selected.

## Hybrid is the near-term programming model

For developers, the practical bit is the hybrid model. Near-term devices are noisy intermediate-scale quantum machines (NISQ), so a classical computer runs the workflow and hands the quantum processor a specific piece. He cites a hybrid algorithm that simulated a chemical reaction with up to 20 qubits, and names Qiskit, Q# and Cirq as the frameworks that let you write quantum programs without deep physics. Treat the individual results he lists as his sources' claims; the talk ends with a reference slide.

## Testing gets weird

The most developer-relevant section is on debugging and verification. Abhinav said at Conf42 Rustlang 2024: "debugging in quantum state is very, very difficult and almost near to impossible." The state collapses on measurement, and traditional testing assumes you can inspect what you are testing. He points to quantum tomography and randomized benchmarking as emerging verification techniques.

Error correction is the other wall. Noise and decoherence mean the surface code needs about 1,000 physical qubits per logical qubit, by his figure, and superconducting qubits hold coherence for around a hundred microseconds.

## The honest conclusion

Abhinav closes with caution: "we are still in the early stage of quantum computing era". Physicists, he says, would put us at the transistor stage, and getting from there to a usable computer will take a long time. That is also his pitch to developers: there is a large opportunity for people who learn the tools early.

## Who should watch

Watch if you want a vocabulary-level briefing on quantum for your next post-quantum cryptography conversation, or a tour of what the software stack looks like. Skip it if you want hands-on code or anything Rust-specific. [Watch Abhinav Chunchu's talk](https://www.conf42.com/Rustlang_2024_Abhinav_Chunchu_quantum_software_development_computing) on the Conf42 page.

## Related Conf42 talks

- [Rust in Edge Computing: Enhancing Performance and Security](https://www.conf42.com/Rustlang_2024_Venukumar_Chirlawar_edge_computing_security) by Venukumar Chirlawar (Amazon), on memory safety and resistance to vulnerabilities.
- [Cybersecurity Awareness for Small and Medium Enterprises (SMEs)](https://www.conf42.com/Rustlang_2024_Nkorom_Ezekiel_cyber_awareness_small_enterprises) by Nkorom Ezekiel (USCO), a people-side counterpart to the cryptography story.

[Watch the talk on YouTube](https://youtu.be/LClZOMWb5-E).

## Watch the talk

[Quantum Leap: Revolutionizing Rust Software Development with Quantum Computing](https://www.conf42.com/Rustlang_2024_Abhinav_Chunchu_quantum_software_development_computing) at Conf42 Rustlang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
