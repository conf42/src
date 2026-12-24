# Uranium draws quantum circuits and simulates 27 qubits in a browser tab

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/quantum2022/uranium-visual-quantum-circuit-editor

In short: Radu Marginean at Conf42 Quantum Computing 2022 on Uranium, an open-source visual circuit editor with a Rust simulator running in the browser

Most quantum algorithms are easier to understand as a picture than as a list of gate calls. At Conf42 Quantum Computing 2022, software developer Radu Marginean showed [Uranium](https://www.conf42.com/Quantum_Computing_2022_Radu_Marginean_uranium_visual_platform), an open-source, free platform that pairs a drag-and-drop circuit editor with a simulator written in Rust and compiled to WebAssembly: up to 27 qubits in the browser, 32 offline, and export to Qiskit and OpenQASM when you want to leave.

It is a short talk, half motivation and half guided tour of the editor. If you have ever built a Grover circuit gate by gate in code and lost track of which qubit was which, it is aimed squarely at you.

## Why draw circuits at all?

Marginean opens with two textbook circuits and makes the case that their structure is visual. Grover search on five qubits is a layer of Hadamard gates that puts the register into superposition, then an oracle that flips the phase of the state you are looking for, then the diffusion operator that inverts the amplitudes around their mean, repeated a few times so the marked state grows more likely with each round. Quantum phase estimation follows the same opening move: Hadamards on the control register, controlled-U operations on a target prepared in an eigenstate of U, phase kickback writing the phase bit by bit into the controls, and an inverse quantum Fourier transform before measurement.

Both algorithms also show up as building blocks inside bigger ones. That reuse is the core of his argument: if circuits are built out of smaller circuits with recognisable shapes, the tool should let you see and compose those shapes. In his view existing editors are rather limited here.

"Uranium is a platform that intends to fill this unoccupied space," Radu Marginean said at Conf42 Quantum Computing 2022.

## What the editor actually does

The demo covers the productivity features that separate a real editor from a toy:

- Drag a gate in once, then duplicate it, generate an array of copies, or select a region to copy, paste or erase.
- Save small circuits in a project and reuse them as gates inside a larger circuit from the same project.
- Generate circuits programmatically from a small Python API and import them into a project.
- Add any number of controls to a gate, in the Z basis and also in the X or Y basis, and group gates into an aggregate gate that shares one set of controls (his example is a Steane error-correction code).

The gate catalogue is long and goes past the usual suspects: square roots of the Pauli gates, the two extra Hadamard variants that rotate around the diagonals of the YZ and XY planes, iSWAP and parametric swaps, Ising gates native to trapped-ion hardware, the cross-resonance gate native to superconducting devices, plus Givens and Magic gates for chemistry-flavoured work.

## Measurement gates select a subspace, they don't sample

One design choice is worth knowing before you click around. Uranium displays probability distributions rather than sampled shots. With no measure gates, you see results over the full Hilbert space of the circuit; adding measure gates narrows the output to the subspace they cover. The editor also lets you switch between big-endian ordering, which most textbooks use, and little-endian ordering, which many hardware platforms use. Anyone who has stared at a reversed bitstring from a real device will appreciate that toggle.

## How fast is a browser simulator?

Faster than you would guess. The Rust simulator runs as WebAssembly, and Marginean's figure is a 20-qubit circuit with 300 gates simulated in under a second. He put it more simply: it "runs very fast in your browser, surprisingly fast."

For anything beyond that, Uranium can send a circuit to IBM Quantum devices straight from a project, using your own account. On his basic account he only saw real devices up to seven qubits, but IBM's cloud simulators, including a tensor-network simulator for up to 100 qubits, are also on the list. The roadmap he sketched: editing circuits with hundreds or thousands of qubits, and running semi-classical algorithms such as VQE and QAOA on the simulator.

## Who should watch

Students and developers learning quantum algorithms who want to see what a circuit does without writing a notebook first, and anyone teaching the subject. If you already live in Qiskit, the export path means you can sketch in Uranium and keep your existing workflow.

## Related Conf42 talks

- Vincent van Wingerden (Classiq) on [high-level programming for quantum circuits](https://www.conf42.com/Quantum_Computing_2024_Vincent_van_Wingerden_programming_quantum_circuits) at Conf42 Quantum Computing 2024.
- Myron Giannakis on [using Qiskit to create quantum games](https://www.conf42.com/Quantum_Computing_2023_Myron_Giannakis_qiskit_to_create_games) at Conf42 Quantum Computing 2023.
- Pranav Srikanth (QuGain Quantum Technologies) on [the elusive phase operator](https://www.conf42.com/Quantum_Computing_2024_Pranav_Srikanth_quantum_phase_operator) at Conf42 Quantum Computing 2024.

[Watch the talk on YouTube](https://youtu.be/MJFy3gucdIs).

## Watch the talk

[Uranium - a visual quantum computing platform](https://www.conf42.com/Quantum_Computing_2022_Radu_Marginean_uranium_visual_platform) at Conf42 Quantum Computing 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
