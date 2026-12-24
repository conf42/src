# Five problems, seven annealers, one Gurobi baseline, and a pizza parlour

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/quantum2023/annealer-benchmark-dwave-hybrid-wins-most

In short: Peter den Haan (Objectivity Ltd, part of Accenture) at Conf42 Quantum Computing 2023 benchmarks quantum and quantum-inspired annealers against Gurobi

Ask whether quantum computers are useful today and you get "now" or "in 20 years", depending on who is selling. At Conf42 Quantum Computing 2023, Peter den Haan, Quantum Computing Specialist at Objectivity Ltd (part of Accenture), answers with a benchmark: quantum and quantum-inspired annealers against five optimisation problems under fixed timeouts, with Gurobi as the classical yardstick. His bottom line: annealers already bring business value, if you pick the right problem and the right machine.

He is a physicist with a PhD in quantum electrodynamics in anti-de Sitter space and twelve years as a software developer, and the talk reads like that: rigorous, practical and allergic to hype.

## Why annealers first?

Gate-based machines sit at about 100 noisy qubits with limited circuit depth. Annealers are single-purpose optimisation hardware, simpler to scale and less bothered by noise, which is why Peter sees them as the earliest commercially useful quantum tech. You start in a superposition, slowly morph the Hamiltonian into one that encodes your problem, and the adiabatic theorem says you end near its minimum. "Slowly enough" is the catch, and he admits there is an art to it. A surprising number of problems fit, including all of Karp's 21 NP-complete problems, per Andrew Lucas's Ising formulations paper. D-Wave's hardware has 5,614 qubits.

## What got tested?

The contestants: the D-Wave hybrid cloud service, the raw D-Wave QPU, Microsoft's Quantum Inspired Optimization on Azure, 1QBit, Toshiba's SQBM+, the startup Quantagonia, and Gurobi. Fujitsu was left out for commercial reasons, not technical ones. The problems: a Sherrington-Kirkpatrick spin glass, feature selection for ML, the travelling salesman, bin packing, and a pizza parlour integer linear program (which pizzas to make from which ingredients to maximise returns).

## What did the numbers say?

- **Spin glass.** A perfect annealer case and a nightmare for Gurobi. D-Wave hybrid and Toshiba held 100% solution quality up to 10,000 variables; Microsoft QIO slipped to 97% and 91% at the largest sizes; Gurobi to 97% and 96%. The raw QPU stopped at about 100 variables.
- **Feature selection.** D-Wave hybrid stayed at 100%; Toshiba fell to 82% and 78% at 3,000 and 10,000 features; Gurobi held until 79% at 10,000.
- **Travelling salesman.** D-Wave hybrid kept 100% up to 300 cities, which is about 90,000 binary variables. Gurobi dropped to around 20% at 100 and 300 cities within the timeout. The QPU managed size three.
- **Bin packing.** The naive encoding gives a rough energy surface and almost everything struggles beyond ten items; even D-Wave hybrid slid to 93% and 88%. A two-step reformulation into graph covering is in progress.
- **Pizza parlour.** Not annealer territory, and Gurobi "blows all of them out of the water". D-Wave hybrid still hit 100% up to 100,000, falling to 68% at 300,000; the rest struggled once integers were encoded into binary.

## Why can't a 5,614-qubit QPU handle 100 variables?

Connectivity. Quantum-inspired annealers let any variable interact with any other. Real hardware connects only certain qubits, so you embed your problem by chaining several physical qubits into one logical qubit with strong couplings. A fully connected spin glass burns qubits fast. The hybrid service hides this behind classical compute, and QPU time is measured in milliseconds.

## So, are annealers useful?

Yes, with caveats. In a pilot for a manufacturing customer already running Gurobi, an annealer was very competitive because complex constraints made the problem hard to crack algorithmically. "So don't count them out, but be aware, use the right tool for the job," Peter den Haan said at Conf42 Quantum Computing 2023. His ranking: D-Wave is the only quantum show in town, mostly as a hybrid; Toshiba is the strongest after it; most business problems need classical pre-processing to fit current hardware.

And the line to send to whoever calls quantum a 2040 problem: "So don't let anyone tell you that you are working on an abstract problem that will already only carry fruit 20 years from now."

## Who should watch

Anyone deciding whether to spend real budget on quantum optimisation, and OR folks who want to see Gurobi measured fairly against the new kids. This is the most data-heavy talk of the event.

## Related Conf42 talks

- Abhigyan Mishra on [quantum-inspired algorithms in the NISQ era](https://www.conf42.com/Quantum_Computing_2023_Abhigyan_Mishra_algorithms_quantum_benefit_nisq_era), the theory behind half the contestants.
- Alberto Garcia Garcia on [building a quantum career](https://www.conf42.com/Quantum_Computing_2023_Alberto_Garcia_Garcia_start_grow_market), with Accenture's annealer demos.
- Gopinath Govindarajan on [quantum storage systems](https://www.conf42.com/Quantum_Computing_2025_Gopinath_Govindarajan_quantum_storage_systems) at Conf42 Quantum Computing 2025.

[Watch Peter den Haan's talk](https://www.conf42.com/Quantum_Computing_2023_Peter_den_Haan_annealing_state_of_play)

[Watch the talk on YouTube](https://youtu.be/XsAPQiKC_eU).

## Watch the talk

[Quantum and Quantum-Inspired Annealing: the State of Play](https://www.conf42.com/Quantum_Computing_2023_Peter_den_Haan_annealing_state_of_play) at Conf42 Quantum Computing 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
