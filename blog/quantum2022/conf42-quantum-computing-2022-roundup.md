# Conf42 Quantum Computing 2022: circuits, networks and the bill for security

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/quantum2022/conf42-quantum-computing-2022-roundup

In short: The Conf42 Quantum Computing 2022 roundup - three talks on a Rust-powered visual circuit editor, quantum networking at Cisco and what qubits mean for security.

[Conf42 Quantum Computing 2022](https://www.conf42.com/quantum2022) went out on June 30, 2022 with three talks, and it is a compact evening that covers the stack from the bottom up: how you build a circuit, how you connect quantum machines to each other, and what the whole thing does to the security people who will inherit it. None of the speakers sold a quantum future around the corner. All three were careful about what works today, what is a research problem and what is marketing.

The talks are on the [event page](https://www.conf42.com/quantum2022) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrABCnQvr28Waaz9obEmkZxi). Three talks, one sitting, no excuses.

## What does a circuit editor look like when it's built for people?

[Radu Marginean](https://www.conf42.com/Quantum_Computing_2022_Radu_Marginean_uranium_visual_platform), a software developer, presented Uranium, an open source, free visual platform for building quantum circuits. His starting point is that most circuits of the NISQ era can be understood visually, as gates placed on wires, and that circuits written for one algorithm keep getting reused inside bigger ones. Uranium pairs a drag-and-drop editor with a simulator, and it handles the details that trip up newcomers: what a measure gate does to the displayed probability distribution, and the big-endian versus little-endian qubit ordering that textbooks and hardware vendors disagree on. It supports both.

The numbers are the nerdy highlight. The simulator is written in Rust and compiled to WebAssembly, simulates circuits of up to 27 qubits in the browser and up to 32 offline, and runs a 20-qubit circuit with 300 gates in under a second. Circuits export to other platforms, so you can send them to IBM Quantum hardware or its larger simulators. The roadmap mentioned editing circuits of hundreds or thousands of qubits and running semi-classical algorithms such as VQE through the simulator. Rust fans who only watch Conf42 Rustlang should take note.

## Can you network quantum computers?

[Sam Samuel](https://www.conf42.com/Quantum_Computing_2022_Sam_Samuel_communication_challenges_scaling_quantum), CTO of the Mobility Business Group at Cisco, took the problem one level up. Scaling quantum computers will mean connecting them, and he walked from qubit basics to the networking problems that appear once you try. He opened with the money: investment in quantum technologies had passed a billion dollars on a chart he admitted was two years old, spread across quantum computing, quantum software and quantum communication.

The core of the talk is how you move entanglement around a network. Entanglement swapping lets two nodes that never touched share an entangled pair, hop by hop, through measurements and local operations at each intermediate node. The challenges are the familiar ones in a new costume: decoherence as qubits interact with their environment, loss along the link, and quantum error correction that protects you but needs many more qubits than you have. On the cryptography side, he separated Shor's algorithm, which threatens public-key schemes, from Grover's algorithm, which is less effective against longer symmetric keys, and pointed to the NIST competitions for post-quantum cryptography as the reason we are slightly ahead of the curve.

## What does quantum computing do to security?

[Robert Slade](https://www.conf42.com/Quantum_Computing_2022_Robert_Slade_implications_for_security), a malware researcher and long-time security author, closed the evening as the sceptic in the room. He started by untangling two things people mix up. "Quantum cryptography is not cryptography. It is basically just key exchange," Robert Slade said at Conf42 Quantum Computing 2022. Quantum decryption is the scary one, and his view was that the parallel brute force everyone fears is limited to Shor's algorithm and similar mod-function attacks, which today mainly puts RSA at risk.

He was also honest that the benefits are real. Optimisation problems of the travelling salesman kind (he used the 28,000 cities and towns of Norway as the example) map well onto quantum machines, and risk management is exactly that sort of problem: feed in every risk and let the machine find the most cost-effective arrangement of controls. Then came the bill. "In terms of security architecture, the news here is probably all bad," Robert Slade said at Conf42 Quantum Computing 2022: new architectures, more complexity and new vulnerabilities for the people who will have to secure them.

## Who should watch?

Developers curious about quantum but allergic to linear algebra lectures should start with the Uranium demo, which makes circuits tangible in a browser tab. Network and infrastructure engineers get the most from the Cisco talk, which explains why a quantum internet is a hardware and physics problem before it is a protocol one. Security teams should watch Slade for a calm, jargon-light map of what to worry about and what to ignore.

## Thanks to the partners

The event ran with media partners [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/), [bpb online](https://bpbonline.com/), [Infosec Conferences](https://infosec-conferences.com), [80 Level](https://80.lv), [Dev It Jobs](https://devitjobs.uk/), [Forte Group](https://fortegrp.com/), [Media 7](https://media7.com/) and [AWS](https://aws.amazon.com/).

The series came back as [Conf42 Quantum Computing 2023](https://www.conf42.com/quantum2023) and has run every year since, with more qubits on every slide.
