# Stop placing quantum gates by hand; describe the function instead

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/quantum2024/stop-placing-quantum-gates-by-hand

In short: Vincent van Wingerden (Classiq) at Conf42 Quantum Computing 2024 on high-level quantum programming that synthesises hardware-aware circuits for you

Quantum programming today looks a lot like writing assembly with a pencil. At [Conf42 Quantum Computing 2024](https://www.conf42.com/Quantum_Computing_2024_Vincent_van_Wingerden_programming_quantum_circuits), Vincent van Wingerden, Director of Commercial Partnerships at Classiq, argues that gate-level design doesn't scale to the circuits people actually want to run, and shows the alternative: write what the program should do, and let a synthesis engine decide how, for the specific machine you target.

This is a vendor talk: a short pitch for the Classiq platform with a live demo. It's also a clear explanation of why quantum software needs the jump that classical software made from assembly to compilers.

## Why doesn't gate-level design scale?

If you've seen a quantum circuit diagram, you know the picture: horizontal lines for qubits, boxes for the operations applied to them. A handful of qubits and a few gates is easy. A medium circuit takes much longer and much more thought about efficient construction. The big ones, the circuits behind quantum chemistry and other interesting use cases, are where hand-placement breaks down.

And it gets worse. A circuit that runs well on one machine can run badly on another, so you end up maintaining two versions. When a bigger machine with more qubits arrives, you reprogram to use them. All of it is manual.

## What does high-level synthesis change?

You describe the functionality, not the gates. That matters because "the same functionality can be achieved in various ways on a quantum computer," Vincent van Wingerden said at Conf42 Quantum Computing 2024, and a wrong implementation choice produces a less efficient circuit. Classiq's compiler, or synthesis engine, makes that choice for you.

The detail that makes it interesting is the second input: the target hardware. The compiler optimises for that specific machine, so moving to a new architecture or a bigger chip is a configuration change. In his words, "if you want to target a new machine with a different architecture or you have more qubit available, you do not need to reprogram anything." You can then inspect the synthesised circuit in an analyser, run it on providers such as Amazon, Azure and IBM from the platform, or export it as QASM and run it anywhere.

## What does the demo show?

Grover's algorithm, the unstructured search that beats a classical scan, set up to find integer values of a, b and c that satisfy a small arithmetic equation. In the web IDE you type the expression, choose the variable types (integer or float, decimal places, signed or unsigned), and pick the optimisation goal: the shallowest circuit or the fewest qubits.

He constrains the synthesis to 25 qubits, because the simulator he wants to run on tops out there, and optimises for depth. The engine produces the full Grover circuit, from variable initialisation through the oracle and the diffuser. Execution on the simulator gives a histogram whose peaks are the valid solutions. Start to finish took him about five minutes, which is the whole argument in one number.

## Has it been used on anything bigger?

Three examples. With Rolls-Royce, an HHL-based computational fluid dynamics study, billed as the largest simulation ever run on NVIDIA's cuQuantum: 39 qubits and 10 million gates. With an Italian bank, a new way of pricing rainbow options, implemented quickly enough to test whether the method worked. With another bank, research on which QAOA parameters give the best circuit for portfolio optimisation.

For context, Classiq describes itself as a team of about 65 with $63 million in funding, serving both enterprises and academia.

## Who should watch

Quantum developers tired of hand-tuning circuits per backend, and classical engineers who want to see what a compiler-first approach to quantum looks like. It's a product talk, so weigh it the way you'd weigh any vendor demo.

## Related Conf42 talks

- Myron Giannakis on [using Qiskit to create quantum games](https://www.conf42.com/Quantum_Computing_2023_Myron_Giannakis_qiskit_to_create_games), the gate-level way.
- Abhigyan Mishra on [quantum-inspired algorithms in the NISQ era](https://www.conf42.com/Quantum_Computing_2023_Abhigyan_Mishra_algorithms_quantum_benefit_nisq_era).
- Pranav Srikanth on [the elusive phase operator](https://www.conf42.com/Quantum_Computing_2024_Pranav_Srikanth_quantum_phase_operator).

[Watch the talk on YouTube](https://youtu.be/v9g8NbC6Bbw).

## Watch the talk

[High level programming for quantum circuits](https://www.conf42.com/Quantum_Computing_2024_Vincent_van_Wingerden_programming_quantum_circuits) at Conf42 Quantum Computing 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
