# RSA is safe from today's 433 qubits - your stored traffic is not

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/quantum2023/rsa-shor-qubit-math-store-now-decrypt-later

In short: Husayn Gokal (CodersHQ) at Conf42 Quantum Computing 2023 on how Shor's algorithm threatens RSA, why it can't yet, and NIST's post-quantum replacements

Breaking RSA with Shor's algorithm is a numbers game, and in 2023 the numbers did not add up. At Conf42 Quantum Computing 2023, Husayn Gokal, an ambassador at the UAE's CodersHQ who also leads the QWorld chapter QuAE, puts the figures side by side: around 20 million qubits to crack RSA in hours, about 9.2 years with 2,000 qubits, and IBM's biggest machine at the time had 433 noisy ones. The catch is store now, decrypt later, which is why the NIST post-quantum algorithms matter today and not in ten years.

It is a short introductory talk, a good first explanation of the threat for developers who have never looked at it. Specialists will want to fact-check a couple of the simplifications, noted below.

## Which encryption is actually at risk?

The classical public key trio, each with its home turf:

- **RSA** (Rivest-Shamir-Adleman): web browsers, email, VPNs.
- **Diffie-Hellman**: key exchange in TLS, SSH and IPsec.
- **ECC** (elliptic curve cryptography): Bitcoin, Ethereum and the rest of the crypto-asset world.

All three rest on maths problems, factoring and discrete logarithms, that classical computers cannot solve in reasonable time at real key sizes. Gokal makes the point visually: factoring 15 by brute force is trivial, and then he puts an RSA-sized modulus with its two factors on screen, each factor a wall of digits.

## How does Shor's algorithm change the maths?

His explanation is that a quantum computer can test all the candidate factors at once rather than one at a time, with the toy factoring of 15 needing about eight qubits. Take that as the popular shorthand. Shor's algorithm actually turns factoring into period finding and extracts the period with a quantum Fourier transform; superposition alone does not let you read out every answer at once. The conclusion is the same either way: a big enough, good enough quantum computer factors RSA moduli in polynomial time.

## How many qubits does it take?

This is the useful part of the talk. Classically, the search is basically infinite. With about 20 million qubits, he cites an estimate of around 9 hours to break RSA. With a more realistic 2,000 qubits, about 9.2 years. "So basically infinity, but it still takes 9.2 years with 2000 qubits," Husayn Gokal said at Conf42 Quantum Computing 2023, and by then most stolen secrets would be worthless.

Then reality: the largest IBM machine had 433 qubits, and they are error-prone. Noise limits scaling, error correction and mitigation are not good enough yet and can stretch computation time a lot, and the hardware lives in dilution refrigerators to keep environmental noise out. "It's a very difficult task to actually remove or prevent errors in a quantum computer," he said.

## So why worry now?

Store now, decrypt later (SNDL). Encrypted traffic is easy to capture by sniffing a network, and an attacker who cannot read it today can simply keep it: card data, transactions, anything long-lived, waiting for the day the qubits and the error correction exist. The data you encrypt in 2023 has to stay secret for as long as it is valuable, not just until the next hardware announcement.

## What replaces RSA?

NIST ran a global competition to pick classical algorithms that resist quantum attack, and he walks through the winners:

- **CRYSTALS**: covers key encapsulation (Kyber) and digital signatures (Dilithium), with several implementations, and his personal favourite.
- **Falcon**: compact digital signatures, so less storage and faster sending and verifying.
- **SPHINCS+**: hash-based digital signatures, a different mathematical foundation from the lattice-based schemes.

He also gives QuAE a closing plug: the group runs hackathons with CodersHQ, Qiskit-basics meetups, and once demoed NYU Abu Dhabi's two-qubit NMR quantum computer, a SpinQ machine, live on Zoom.

## Who should watch

Developers and students who want the quantum threat to cryptography explained in one short sitting, with real numbers attached. If you are already planning a migration, go to the inventory-and-crypto-agility advice in the related talks.

## Related Conf42 talks

- Roberto Magnani on [ethics for quantum computing and AI](https://www.conf42.com/Quantum_Computing_2023_Roberto_Magnani_ethics_artificial_intelligence), including the migration steps to quantum-safe standards.
- Robert Slade on [the security implications of quantum computing](https://www.conf42.com/Quantum_Computing_2022_Robert_Slade_implications_for_security) at Conf42 Quantum Computing 2022.
- Mathilde Raynal on [quantum-resistant native Go programs](https://www.conf42.com/Golang_2021_Mathilde_Raynal_quantumresistant_native_go_programs) at Conf42 Golang 2021.

[Watch Husayn Gokal's talk](https://www.conf42.com/Quantum_Computing_2023_Husayn_Gokal_securing_future)

[Watch the talk on YouTube](https://youtu.be/e2ZfDrlZahc).

## Watch the talk

[Quantum Cybersecurity: Securing the Future in the Age of Quantum Computing](https://www.conf42.com/Quantum_Computing_2023_Husayn_Gokal_securing_future) at Conf42 Quantum Computing 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
