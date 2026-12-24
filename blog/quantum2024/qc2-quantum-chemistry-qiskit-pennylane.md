# qc2 glues classic quantum chemistry codes to Qiskit and PennyLane

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/quantum2024/qc2-quantum-chemistry-qiskit-pennylane

In short: Carlos Murilo Romero Rocha (Netherlands eScience Center) at Conf42 Quantum Computing 2024 on qc2, open-source glue for VQE chemistry on quantum SDKs

Every variational quantum chemistry run starts with a classical one: before a quantum circuit can estimate a molecule's energy, a traditional chemistry code has to supply the reference state, the integrals and the orbitals. At Conf42 Quantum Computing 2024, Carlos Murilo Romero Rocha, research software engineer at the Netherlands eScience Center, presents qc2, an open-source Python package that does that handover for you, feeding classical chemistry output into Qiskit Nature and PennyLane, and shows a full VQE calculation on water in a few lines.

## Where does qc2 come from?

The Netherlands eScience Center builds open-source research software with Dutch researchers and runs training from basic Python to CUDA. qc2 is the result of one of its projects, QC for QC, a collaboration that includes SURF. The goal, in the project's own words, is to make traditional computational chemistry codes interoperable with quantum computing frameworks, so chemists can run their calculations on quantum computers without writing the plumbing.

## Why is chemistry a natural quantum workload?

Rocha's framing is the clearest short version of the argument you'll hear. Atoms and molecules have discrete energy levels, which are the spectrum of the molecular Hamiltonian, so finding them means solving the Schrödinger equation as an eigenvalue problem. The catch, as Carlos Murilo Romero Rocha said at Conf42 Quantum Computing 2024: "this equation can only be solved exactly for one electron systems", hydrogen and not much else.

Everything else is approximation. The usual route is the variational principle: write the unknown wave function as a combination of known basis functions and tune the coefficients to minimise the ground-state energy. On a classical computer that becomes diagonalising very large matrices, and the most accurate method, full configuration interaction, scales exponentially with the number of electrons and orbitals. That is the bottleneck quantum hardware is supposed to relieve, and qc2 targets small molecules, where the most accurate methods can still be tested.

## How does VQE fit in?

In today's noisy intermediate-scale quantum era, the workhorse is the variational quantum eigensolver, a hybrid algorithm. Prepare qubits in a reference state, apply a parameterised circuit (the ansatz), measure the energy of the molecular Hamiltonian, and let a classical optimiser pick new parameters until the energy converges.

The algorithm needs five ingredients: a reference state, a variational form, initial parameters, a qubit Hamiltonian and an optimiser. The first and fourth only come from a classical chemistry code, as the Hartree-Fock wave function, the one- and two-electron integrals and the molecular orbital coefficients. Chemists traditionally choose physically motivated ansätze from coupled-cluster theory.

## What does a qc2 run look like?

qc2 follows four design rules: reuse existing open-source chemistry tools and standard data schemas, integrate with Qiskit and PennyLane, stay modular with a built-in algorithms package, and keep the interface simple. Under the hood it uses custom calculators for the Atomic Simulation Environment (ASE), which drive your chemistry program behind the scenes and write its results to formatted data files. qc2 reads those to build the reference circuit and the qubit Hamiltonian, then hands them to algorithm classes that run on Qiskit Nature or PennyLane.

The water example has three steps after the imports:

1. Create a qc2 data object with the molecule and an output file name. That file stores the results and can restart a later calculation.
2. Attach and run a qc2 ASE calculator for your chemistry code; the demo uses PySCF.
3. Instantiate the algorithm class and run it.

"Very simple and very straightforward," as Rocha put it. The modularity shows in the second example: orbital-optimised VQE (oo-VQE), which relaxes the molecular orbitals along with the circuit parameters, uses the same input with a different algorithm class. In his benchmark on water at its equilibrium geometry, oo-VQE converges below plain VQE, as expected, and lands almost exactly on the energy from a traditional quantum chemistry reference method.

## Who should watch

Computational chemists curious about quantum hardware, and quantum developers who need real chemistry inputs without becoming chemists. The code lives at [github.com/qc2nl/qc2](https://github.com/qc2nl/qc2), and the team welcomes contributions, from new ideas to forks.

## Related Conf42 talks

- Vincent van Wingerden on [high-level programming for quantum circuits](https://www.conf42.com/Quantum_Computing_2024_Vincent_van_Wingerden_programming_quantum_circuits), also at Conf42 Quantum Computing 2024.
- Amit Taneja on [quantum computing for drug discovery](https://www.conf42.com/Quantum_Computing_2024_Amit_Taneja_quantum_advances_pharma).
- Abhigyan Mishra on [getting quantum benefit in the NISQ era](https://www.conf42.com/Quantum_Computing_2023_Abhigyan_Mishra_algorithms_quantum_benefit_nisq_era).

[Watch Carlos Murilo Romero Rocha's talk](https://www.conf42.com/Quantum_Computing_2024_Carlos_Murilo_Romero_Rocha_quantum_chemistry_software)

[Watch the talk on YouTube](https://youtu.be/UODQCrXN2qE).

## Watch the talk

[Introducing QC2: A Modular Open-Source Software for Quantum Chemistry with Quantum Computers](https://www.conf42.com/Quantum_Computing_2024_Carlos_Murilo_Romero_Rocha_quantum_chemistry_software) at Conf42 Quantum Computing 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
