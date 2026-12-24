# Do quantum ethics now, before quantum repeats machine learning's mistakes

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/quantum2023/quantum-ethics-before-move-fast-break-things

In short: Roberto Magnani (AEIT Milan and EuropIA) at Conf42 Quantum Computing 2023 on the security, fairness, privacy and energy ethics of quantum computing

Machine learning was wired into business processes long before most organisations understood how much damage it could do. Roberto Magnani's argument at Conf42 Quantum Computing 2023 is that quantum computing is the chance to do it the other way round: work out the ethics while the machines are still small. An advisor at AEIT (the Italian association for electronics, electrotechnics, informatics and telecommunications) and a member of EuropIA, he covers four areas, safety, security, privacy and fairness, then adds energy, regulation and a concrete role for organisations: the digital ethics officer.

It is a policy and governance talk, dense with references, and the cryptography section is the most practical part for engineers.

## What does quantum break first?

Public key cryptography. RSA, elliptic curves and discrete-log schemes get their strength from problems that Shor's algorithm solves quickly on a big enough quantum computer, so asymmetric crypto needs new maths. Symmetric crypto is hit by Grover's algorithm, but key and digest size decide the damage: AES with 256-bit keys is considered quantum safe. He maps the exposure to real systems: banking leans on symmetric crypto for core applications, connected cars on asymmetric crypto for vehicle-to-everything messages and firmware integrity, and blockchains on both public keys and hash functions, which means redesigning them around post-quantum cryptosystems.

The numbers he cites: breaking today's 80-bit-security systems classically costs somewhere between tens of thousands and hundreds of millions of dollars, and 112-bit systems should stay safe against classical attack for 30-40 years. On the quantum side, researchers estimate 160-bit elliptic curves fall to a 1,000-qubit machine and 1024-bit RSA to roughly 2,000 qubits.

## What should a security team do about it?

Follow the standards work and start the inventory. He walks through NIST's first four quantum-resistant algorithms: CRYSTALS-Kyber for general encryption, chosen for small keys and speed; CRYSTALS-Dilithium as the primary signature algorithm, FALCON where smaller signatures are needed, and SPHINCS+ as a backup because it is hash-based rather than lattice-based like the other three. At the time of the talk NIST was asking experts to explore them but not to bake them into systems before the standard was final.

The migration steps, borrowed from IBM's introduction to quantum safe: discover and classify your data, build a crypto inventory (protocols, algorithms, key lengths, providers), then embrace crypto agility, running classical and quantum-safe algorithms side by side through what will be a multi-year transition. He also notes the physics route, quantum key distribution over fibre with photon polarisation, where any eavesdropper disturbs the key and gives themselves away.

## Where are the less obvious ethical risks?

- **Access.** Few people or small companies will ever own a quantum computer, so who gets the knowledge and the cycles matters. The slides add the geopolitical angle: a quantum arms race with national programmes spending billions, and the militarisation risk that comes with it.
- **Bias and fairness.** Quantum machine learning inherits classical ML's bias problems (sample, labelling and historical bias) and is being aimed at the same high-stakes decisions: credit, hiring, sentencing. He points to research on formally verifying the fairness of quantum decision models, built on tensor networks in Google's TensorFlow Quantum and tested on income prediction and credit scoring. His mitigations are diverse teams, internal ethical guidelines, representative data, bias detection and external audits.
- **Privacy and explainability.** Faster processing of huge data volumes is an incentive to harvest even more of it. And the black-box problem gets worse. "With quantum computers, explainability is more of a physics problems than a programming problem," Roberto Magnani said at Conf42 Quantum Computing 2023.
- **Energy.** Cryogenic cooling is power-hungry, manufacturing has a raw-materials footprint, and quantum machines are nowhere near classical efficiency. He asks for efficiency research, renewable power, lifecycle assessments, recycling and policy standards.

## Which rules already apply?

The EU AI Act targets AI, but he expects it to shape quantum applications too, especially its banned uses: real-time remote biometric identification in public spaces, biometric categorisation by sensitive traits, predictive policing, emotion recognition at work, school, borders and in law enforcement, and indiscriminate scraping of biometric data. He also cites the Rome Call for AI Ethics, signed in 2020 by the Pontifical Academy for Life, IBM, Microsoft, FAO and the Italian innovation ministry, with its six principles: transparency, inclusion, accountability, impartiality, reliability, and security and privacy.

## What should an organisation actually change?

Appoint someone, or a team, to own it: a digital ethics officer, an idea from a January 2023 workshop in Dublin. The role needs deep knowledge of the company's digital processes, identifies the ethical exposure of projects, leads governance, advises across the organisation (not just developers), and builds evaluation and control tools. Above that, enterprises should agree in advance on the trigger events, a technical breakthrough or a competitor's move, that would make them act or invest more.

## Who should watch

Security architects starting a post-quantum migration plan, engineering leaders building governance for AI and quantum work, and anyone who thinks ethics can wait until the hardware is ready.

## Related Conf42 talks

- Husayn Gokal on [quantum cybersecurity and securing the future](https://www.conf42.com/Quantum_Computing_2023_Husayn_Gokal_securing_future).
- Mathilde Raynal on [quantum-resistant native Go programs](https://www.conf42.com/Golang_2021_Mathilde_Raynal_quantumresistant_native_go_programs) at Conf42 Golang 2021.
- Venus Garg on [ethical AI and trust](https://www.conf42.com/Kube_Native_2025_Venus_Garg_ethical_ai_trust) at Conf42 Kube Native 2025.

[Watch Roberto Magnani's talk](https://www.conf42.com/Quantum_Computing_2023_Roberto_Magnani_ethics_artificial_intelligence)

[Watch the talk on YouTube](https://youtu.be/wKJv3TEljZ0).

## Watch the talk

[Ethics for Quantum Computing and Artificial Intelligence](https://www.conf42.com/Quantum_Computing_2023_Roberto_Magnani_ethics_artificial_intelligence) at Conf42 Quantum Computing 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
