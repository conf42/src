# Quantum computing will touch every security domain, not just RSA

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/quantum2022/quantum-security-is-more-than-breaking-rsa

In short: Robert Slade at Conf42 Quantum Computing 2022 on why quantum decryption is far off while quantum's effect on every security domain arrives sooner

Ask most people what quantum computing means for security and you get one answer: it breaks encryption. At Conf42 Quantum Computing 2022, malware researcher Robert Slade argued that [universal quantum decryption](https://www.conf42.com/Quantum_Computing_2022_Robert_Slade_implications_for_security) is a long way off, and that the more interesting story is the dozen other places quantum machines will show up first: risk management, intrusion detection, biometrics, disaster response, forensics, and the brand new attack surface of the machines themselves.

Slade, a CISSP, structures the talk by security domain, and he says up front that it grew out of a set of blog posts he wrote years earlier. Expect a brisk tour with opinions, not maths.

## Quantum cryptography is not what you think

His first job is to separate two things that keep getting conflated. Quantum cryptography is real, but it is the BB84 key-exchange protocol: elegant, able to detect eavesdropping, used by a handful of Swiss banks and sold commercially.

"Quantum cryptography is not cryptography. It is basically just key exchange," Robert Slade said at Conf42 Quantum Computing 2022.

It also needs dedicated single-mode fibre, which prompts his best line of the night: "if you've got dedicated, single mode fiber optic cable, why do you need cryptography, for crying out loud?" And as always in crypto, the implementation is what gets attacked, and quantum key distribution has collected plenty of implementation attacks.

Quantum decryption, on the other hand, is hypothesised. The brute-force, drop-the-key-out-in-one-step attack is limited to Shor's algorithm and similar approaches, which today means RSA is the exposed one. By the time a machine is big enough, he expects quantum-resistant algorithms to be in place.

## What can quantum machines actually do?

He is blunt about the hardware. The gate-based machines of the day were barely past 100 qubits, test beds rather than workhorses. D-Wave's Orion line is an adiabatic machine that looks for the lowest-energy state, more an analogue quantum coprocessor than a full quantum computer, in the same family as the spaghetti sorter and the slide rule: special-purpose and very effective at that purpose.

From that he pulls three general capabilities that drive the rest of the talk: least-path problems (the travelling salesman; he cites a Norway tour of roughly 28,000 towns that took classical machines about a decade), simulation (climate and weather models, recalculated cell by cell), and pattern matching, where people are good and computers have been bad.

## Domain by domain

Mapped onto security, the list is long:

- **Risk management**: instead of shuffling budget between controls in a giant spreadsheet, hand the whole model to a least-energy solver and get the optimal allocation in one shot.
- **Access control**: better biometric matching, fewer false positives and negatives, plus information-flow and covert-channel analysis.
- **Intrusion, malware and botnets**: pattern matching for detection, malware family attribution, and command-and-control and ownership analysis for fast-flux botnets. Spam filtering, already straining Bayesian analysis, gets a new tool too.
- **Business continuity**: impact analysis, testing plans by simulation, and real-time re-routing of disaster resources when the hurricane lands 20 miles from where it was forecast.
- **Cryptography**: quantum devices as sources of genuinely random, even tunably random, numbers, and simulation to find implementation flaws.
- **Law and investigation**: new forensic tools, and a new problem explaining their output to a court.

## The bad news is architecture

"In terms of security architecture, the news here is probably all bad," he said. New architectures bring new vulnerabilities, noise, and hybrid quantum-classical systems that are harder to troubleshoot. Physical security gets strange: by his figures room temperature is 100 times hotter than interstellar space, and interstellar space is 1,000 times hotter than the core of a running Orion device. Lose power or cooling and you lose the computation outright. For the foreseeable future these will be remote, time-shared machines, so the data flying between classical and quantum halves needs protecting and authenticating.

He also raises a testing problem that has only grown since: how do you check the output of a system built to give answers you could not compute classically? His tentative answer is to cross-check, the way D-Wave votes across repeated runs, by running a neural network and a quantum assessment side by side and seeing whether they agree.

## Who should watch

Security managers and CISSPs who want a structured map of where quantum lands in their domains, and anyone who needs a calm counterweight to quantum-apocalypse headlines. If you want post-quantum migration steps, pair it with a more hands-on talk.

## Related Conf42 talks

- Sam Samuel (Cisco) on [quantum communication challenges in scaling quantum computers](https://www.conf42.com/Quantum_Computing_2022_Sam_Samuel_communication_challenges_scaling_quantum) at the same event.
- Husayn Gokal on [quantum cybersecurity and securing the future](https://www.conf42.com/Quantum_Computing_2023_Husayn_Gokal_securing_future) at Conf42 Quantum Computing 2023.
- Mathilde Raynal (Kudelski Security) on [quantum-resistant native Go programs](https://www.conf42.com/Golang_2021_Mathilde_Raynal_quantumresistant_native_go_programs) at Conf42 Golang 2021.

[Watch the talk on YouTube](https://youtu.be/G6zlcandHM8).

## Watch the talk

[Quantum Computing: Implications for Security](https://www.conf42.com/Quantum_Computing_2022_Robert_Slade_implications_for_security) at Conf42 Quantum Computing 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
