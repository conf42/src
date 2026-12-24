# Teaching BB84 by making students race to decrypt a message

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/quantum2023/bb84-qiskit-decryption-race-game

In short: Myron Giannakis (IEEE Branch of University of Patras) at Conf42 Quantum Computing 2023 on a Qiskit game that teaches BB84 quantum key distribution

The fastest way to make students learn a cryptographic protocol is to hide a secret message behind it and promise bragging rights. At Conf42 Quantum Computing 2023, Myron Giannakis, computer engineering student and coordinator of the quantum computing students' group at the IEEE Branch of University of Patras, shows how he built exactly that: a Qiskit implementation of the BB84 quantum key distribution protocol, turned into a race to decrypt his message.

The talk has two halves: the theory of BB84, then the code and how it became a game. It is a student project explained by its author, and that is its charm.

## BB84 in one paragraph

BB84 comes from Charles Bennett and Gilles Brassard's 1984 paper and was the first quantum cryptography protocol. Two parties share a secret key over two channels: a quantum one and an authenticated classical one. Security rests on the no-cloning theorem: you cannot copy a quantum state, so an eavesdropper only gains information by disturbing the signal, and that disturbance gets noticed.

The mechanics, as Myron walks through them: Alice picks a random bit string and, for each bit, randomly applies a Hadamard or the identity gate. Bob randomly applies a Hadamard or not before measuring. Where their gate choices match, Bob gets Alice's bit; where they differ, he gets a coin flip. They then compare gate choices (never the bits) over the classical channel and keep only the matching positions. On average, half the qubits make it into the key.

## What changes when the payload is a whole message?

His variant departs from BB84 in two ways. First, Alice sends characters, not bits: each character becomes a 7-qubit circuit holding its ASCII code, and every gate applied to a circuit is applied to all seven qubits. Second, instead of distributing a key, the protocol transmits the entire message. Since about half the characters arrive intact each round, the program keeps resending the ones that failed, which by his reckoning takes on the order of log x rounds for a message of length x.

The code is small and readable:

- a `CryptoCircuit` class that extends Qiskit's `QuantumCircuit`, with methods to initialise a state, add (or not) a Hadamard, get measurements and visualise the Bloch vectors;
- a `BB84` class with static methods for the sender, the receiver and the classical channel, each given only the information it would really have; the classical channel returns the indices of correctly transmitted characters, never the characters;
- a `main` loop that repeats the transmission until the whole message is through.

A nice touch: he uses the simulator's ability to peek at states without collapsing them, something no real quantum machine allows, to make the game easier to build and more instructive to play.

## How did it become a game?

He ran only the sender, saved the circuits to a quantum_channel file and the gates to a classical_channel file, and handed them out with a Jupyter notebook. Players got the circuit class and an empty receiver and classical-channel method to write themselves, plus their own main function. "This whole thing was done in the form of a competitive game where winner would be the first person to manage to decrypt my initial message," Myron Giannakis said at Conf42 Quantum Computing 2023.

That is a good design for a teaching exercise: you cannot win without understanding which half of the information the classical channel is allowed to carry.

## Who should watch

Anyone running a university club, a meetup or an internal guild and looking for a hands-on first quantum exercise that is not another Bell state. The code lives in the team's [Quantum Cryptography Game repository](https://github.com/IEEE-SB-UPatras-Quantum-Computing/Quantum-Cryptography-Game) on GitHub. If you already teach QKD, the 7-qubit-per-character twist is worth stealing.

## Related Conf42 talks

- Husayn Gokal on [securing the future](https://www.conf42.com/Quantum_Computing_2023_Husayn_Gokal_securing_future) at the same event.
- Robert Slade on quantum computing's [implications for security](https://www.conf42.com/Quantum_Computing_2022_Robert_Slade_implications_for_security) at Conf42 Quantum Computing 2022.
- Vincent van Wingerden on [programming quantum circuits](https://www.conf42.com/Quantum_Computing_2024_Vincent_van_Wingerden_programming_quantum_circuits) at Conf42 Quantum Computing 2024.

[Watch Myron Giannakis's talk](https://www.conf42.com/Quantum_Computing_2023_Myron_Giannakis_qiskit_to_create_games)

[Watch the talk on YouTube](https://youtu.be/dy_y89Zflmk).

## Watch the talk

[Using Qiskit to create Quantum Games](https://www.conf42.com/Quantum_Computing_2023_Myron_Giannakis_qiskit_to_create_games) at Conf42 Quantum Computing 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
