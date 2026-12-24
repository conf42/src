# Quantum warfare: QKD works, quantum radar is still a prototype

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/quantum2024/quantum-warfare-what-works-today

In short: Komal Pandya (Indian Institute of Technology, Patna) at Conf42 Quantum Computing 2024 on which military quantum tech works today, from QKD to radar

Most quantum hype collapses into one question: what works now? At [Conf42 Quantum Computing 2024](https://www.conf42.com/Quantum_Computing_2024_Komal_Pandya_quantum_warfare_advancements), Komal Pandya, a doctoral researcher in computer science at the Indian Institute of Technology, Patna, answers it for defence, technology by technology, with a status line for each: quantum key distribution is commercially available, quantum clocks are lab prototypes being miniaturised, and quantum radar is still proof of concept.

It's the most thorough survey of the event, a long and structured walk through quantum computing, communication and sensing, what each would do on a battlefield and what's blocking it. If you want one talk that maps the whole field with honest maturity labels, this is it.

## Where does quantum computing help a military first?

Not on a soldier's laptop. "Due to their size and need for cryogenics, quantum computers are unlikely to be personal devices in the near future," Komal Pandya said at Conf42 Quantum Computing 2024. They run as cloud-accessed subroutines inside classical programs.

Two areas get the attention. Quantum machine learning for threat classification, big-data intelligence processing and combat simulation is still research, held back by error correction, encoding classical data into quantum states and the lack of stable quantum memory. Quantum optimisation (QAOA, QUBO on annealers, and quantum-inspired classical algorithms) is further along, with proof-of-concept results in logistics, traffic and finance, and obvious military uses in mission planning, resource allocation and supply chains. Her timeline: better error correction within five years, machines with hundreds to thousands of qubits in five to ten, and fault-tolerant systems in ten to twenty.

## Is quantum communication ready?

Partly. QKD, with the BB84 and E91 protocols, uses the no-cloning theorem so any eavesdropper disturbs the key and gets noticed. Products are on the market, and China's quantum science satellite has shown entanglement-based secure links over hundreds of kilometres.

The catch is engineering: point-to-point links, no efficient quantum repeaters yet, expensive single-photon hardware, fibre ranges of tens to hundreds of kilometres, and side-channel attacks on real implementations. Post-quantum cryptography is the parallel track. Shor's algorithm threatens RSA, Diffie-Hellman and ECC (ECC's shorter keys make it the easier target), while symmetric ciphers and hashes mostly survive with bigger keys. Her advice: prioritise PQC and build crypto-agility now.

## What can quantum sensors do?

This is the most concrete section. Chip-scale atomic clocks reach an uncertainty of 2 × 10⁻¹², quantum-logic single-ion clocks about 9 × 10⁻¹⁸, precise enough to measure height differences on Earth to a centimetre. That matters for GPS-free navigation, missile guidance and synchronising operations.

Quantum radar could spot stealth aircraft and resist jamming, but "quantum radar systems currently have limitations in range and power," as she puts it, and entanglement doesn't survive real-world noise well. Quantum imaging (ghost imaging, SPAD arrays) promises seeing around corners and in low light. Underwater, SQUID magnetometers could detect submarines from up to 6 km, against a few hundred metres for classical magnetic anomaly detectors.

## Who is spending what?

The US and China lead. US quantum investment went from $500 million in 2015 to about $2.1 billion in 2021; China's grew from $300 million to an estimated $13 billion over the same period. The quantum warfare market was valued at $134.66 million in 2022 and is forecast to reach $540.91 million by 2031, a 16.8% CAGR.

She closes on the non-technical blockers: ethics and the laws of war, a possible new arms race, standards and interoperability across nations, training military personnel, and funding sustainably.

## Who should watch

Security engineers deciding how urgent PQC is, and anyone who wants a status board for quantum tech that separates shipped from speculative. It's long and dense; keep the video's chapters handy.

## Related Conf42 talks

- Amit Modhwadia on [gravity and quantum sensors for GPS](https://www.conf42.com/Quantum_Computing_2023_Amit_Modhwadia_gravity_quantum_sensors_gps_tech).
- Husayn Gokal on [quantum cybersecurity](https://www.conf42.com/Quantum_Computing_2023_Husayn_Gokal_securing_future).
- Robert Slade on [quantum computing's implications for security](https://www.conf42.com/Quantum_Computing_2022_Robert_Slade_implications_for_security).

[Watch the talk on YouTube](https://youtu.be/fk6u-vdgiWw).

## Watch the talk

[Advancements in Quantum Warfare](https://www.conf42.com/Quantum_Computing_2024_Komal_Pandya_quantum_warfare_advancements) at Conf42 Quantum Computing 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
