# To scale quantum computers, first build a network that teleports

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/quantum2022/quantum-internet-runs-on-entanglement-swapping

In short: Sam Samuel (Mobility Business Group, Cisco) at Conf42 Quantum Computing 2022 on why scaling quantum computers needs quantum networks and repeaters

You make a bigger computer by joining computers together, and quantum computers are no exception, except that the wire has to carry entanglement. At Conf42 Quantum Computing 2022, Sam Samuel, CTO of the Mobility Business Group at Cisco, walked from qubit basics through the threat to today's ciphers to the hard part: [the quantum communication challenges](https://www.conf42.com/Quantum_Computing_2022_Sam_Samuel_communication_challenges_scaling_quantum) that stand between a lab machine and a quantum internet, which he puts roughly a decade out.

A long, deliberately general talk; networking engineers get the most from the second half.

## Where is the money going?

He starts with investment. His chart counts about $1.5B in quantum startups, split roughly $950M into hardware, $300M into software and $200M into quantum communication and internet companies.

## Neven's law and the cipher clock

Classical chips follow Moore's law, doubling per generation. Samuel contrasts it with Neven's law, named after Hartmut Neven, who noticed that the classical machines used to verify his quantum results were running out of steam far faster than expected: quantum computing power grows doubly exponentially, 2, 4, 16, 256 and onward.

Point that at factorisation and the RSA and elliptic-curve key exchanges in networks today start to look mortal, through Shor's algorithm. Symmetric ciphers are hit by Grover's algorithm instead, which is far less effective against longer keys. No doom, though: NIST's post-quantum competitions aim to keep defenders ahead. The real risk he flags is harvest-now, decrypt-later, where traffic is siphoned off and stored until a bad actor has a quantum computer to spend on it.

## Why connect quantum computers at all?

Partly for raw scale, and partly because current machines are specialists: some are good at annealing and optimisation, others at factoring, rarely both.

"there's no such thing as a general quantum computer," Sam Samuel said at Conf42 Quantum Computing 2022.

So programs get split and routed to the right machine, which is a networking problem.

## Teleportation, then entanglement swapping

The core of the talk is a careful, slide-by-slide build of the mechanics. The no-cloning theorem means an unknown quantum state cannot be copied, which is great for eavesdropping resistance and terrible for the usual store-and-forward networking. Instead you distribute a maximally entangled Bell pair to both ends of a link, perform a Bell state measurement between the qubit you want to send and your half of the pair, send two classical bits to the far end, and apply a local operation there. The state shows up at the far end without ever crossing the link, and since the classical bits travel no faster than light, relativity survives.

To go further, you chain segments. With pairs A, B and C, an entanglement-swapping measurement joins A to B, a second joins the result to C, and you have end-to-end entanglement. Swapping also doubles as routing: with quantum memories and a high enough entanglement distribution rate, you can steer entanglement to any source and sink you choose. The catch, from the paper by Sourabh Kumar, Nikolai Lauk and Christoph Simon that got Samuel interested in the field, is that entanglement generated at a given rate only propagates so far, so long links need quantum repeaters to regenerate it.

## What breaks first: qubits or the network?

Both, in different ways. On the qubit side: errors programming initial states, decoherence from coupling with the environment, lifetimes measured in microseconds to milliseconds, gate operation errors, and photons absorbed by the fibre. Fidelity, a number between 0 and 1, tracks how healthy an entangled pair still is.

On the network side: pairs need high fidelity and purity before they set off; quantum error correction helps against decoherence, noise and loss but needs even more qubits; and synchronisation has to be far tighter than anything in today's networks, because a qubit's shelf life starts the moment it is entangled and every operation has to finish before it expires.

## How far away is the quantum internet?

He leans on the 2016 work by Muralidharan and colleagues, which sorts repeaters into first, second and third generations depending on how error correction is applied to loss and operational error. Today, by his account, the field is still scratching around at first-generation repeaters.

"I think we are talking maybe ten years or so before we start to get to a reliable network at reasonable entanglement rates that can start to teleport at reasonable rates," he said, and then a few more years before a full quantum internet.

His closing sketch is a virtualised quantum data centre: a programmer writes an ordinary program, a compiler splits it into classical and quantum parts, and a manager places them. That leaves four open problems: compiling for mixed classical and quantum execution, networking quantum computers within a data centre, extending the rate and range of quantum links cost-effectively, and virtualising quantum data centre resources.

## Who should watch

Network engineers and architects who want the teleportation and repeater story explained by someone from a networking company, and security people curious about the harvest-now risk.

## Related Conf42 talks

- Robert Slade on [quantum computing's implications for security](https://www.conf42.com/Quantum_Computing_2022_Robert_Slade_implications_for_security) at the same event.
- Rich Niemiec (Viscosity North America) on [entanglement and a quantum computing future](https://www.conf42.com/Quantum_Computing_2024_Rich_Niemiec_quantum_entanglement_future) at Conf42 Quantum Computing 2024.
- Chaitanya Kadiyala and Sadha Chilukoori on [quantum computing and network management with AI](https://www.conf42.com/Quantum_Computing_2024_Chaitanya_Kadiyala_Sadha_Chilukoori_quantum_network_management) at Conf42 Quantum Computing 2024.

[Watch the talk on YouTube](https://youtu.be/lgUv1CYVT6M).

## Watch the talk

[Quantum communication challenges in scaling quantum computers](https://www.conf42.com/Quantum_Computing_2022_Sam_Samuel_communication_challenges_scaling_quantum) at Conf42 Quantum Computing 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
