# Quantum theory still has no clean phase operator, and Dirac knew it in 1927

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/quantum2024/dirac-phase-operator-century-old-puzzle

In short: Pranav Srikanth (QuGain Quantum Technologies) at Conf42 Quantum Computing 2024 on why nobody has defined a proper quantum phase operator since Dirac

Position and momentum get tidy operators in quantum mechanics. Phase, the thing every oscillator and every light wave obviously has, still does not. At Conf42 Quantum Computing 2024, Pranav Srikanth, co-founder of QuGain Quantum Technologies, walks through almost a century of attempts to define a phase operator for the quantum harmonic oscillator, starting with Paul Dirac in 1927, and shows that each fix trades one problem for another.

It is a short, maths-forward history talk: a good fit if you remember your bra-kets and want to know why this corner of the theory is still open.

## Why does phase need its own operator?

The quantum harmonic oscillator is the standard model of a particle oscillating around an equilibrium point, and it doubles as the model for a mode of the electromagnetic field. Classically, phase is just where you are in the cycle. In quantum theory an observable needs an operator, and that is where it breaks. Srikanth is clear that this matters beyond the blackboard. "Understanding the phase operator is not just an academic exercise," Pranav Srikanth said at Conf42 Quantum Computing 2024: quantum optics and quantum information both depend on precise phase.

## What went wrong with Dirac's version?

Dirac's 1927 idea was the natural one: split the annihilation operator into a phase part and an amplitude part, writing it as e^(iφ) times the square root of the number operator. The trouble is that the exponential piece is not unitary, so it does not preserve the inner product of the Hilbert space, a basic requirement. Its expectation values were also ambiguous, which makes the result hard to read physically.

## A run of near misses

The rest of the talk is a tour of the repairs, each a step forward with a catch:

- **Louisell, 1963.** Work with cosine and sine phase operators and their commutation relations with the number operator instead. That gets you unitarity, but still no Hermitian phase operator, and Hermitian is what guarantees real eigenvalues you can measure.
- **Susskind and Glogower, 1964.** Decompose the annihilation operator differently, using a one-sided unitary shift operator, to define cosine and sine operators. Clever, but those operators do not commute, so they are not a complete set of phase variables.
- **Carruthers and Nieto.** They studied the Susskind-Glogower operators further and found continuous eigenvalue spectra on the interval from -1 to 1. Their commutator turns out to be proportional to the vacuum projector, the zero-photon state, so the non-commutation never goes away.
- **Pegg and Barnett.** Define the phase operator on a finite-dimensional subspace of the Hilbert space and the maths becomes consistent. It gets awkward again as the dimension goes to infinity, which is the full space you wanted in the first place.

Srikanth points out that the Pegg-Barnett exponential looks a lot like Dirac's original, adding "just see how the world is very cyclic in nature." Sixty years of work, and the formula comes back round to where it started.

## What would a good phase operator need?

He ends the history with a checklist. A valid phase operator should be Hermitian, so its eigenvalues correspond to measurements. The classical identity should hold, cos² φ + sin² φ equal to the identity. And it should evolve in time the way phase should, starting value plus the oscillator frequency times elapsed time. Nothing so far ticks all three without caveats. Recent models address Hermiticity and time dependence, and the open questions now sit in extending these ideas to more complex quantum systems.

## Who should watch

Physics students, quantum optics people and quantum software engineers who like knowing where the foundations are still soft. It moves fast through the operators and skips the derivations, so treat it as a map of the literature rather than a lecture course.

## Related Conf42 talks

- Abhigyan Mishra on [quantum-inspired algorithms for the NISQ era](https://www.conf42.com/Quantum_Computing_2023_Abhigyan_Mishra_algorithms_quantum_benefit_nisq_era) at Conf42 Quantum Computing 2023.
- Vincent van Wingerden on [high-level programming for quantum circuits](https://www.conf42.com/Quantum_Computing_2024_Vincent_van_Wingerden_programming_quantum_circuits), the same event.
- Sarah Choudhary on [quantum algorithms in action](https://www.conf42.com/Quantum_Computing_2025_Sarah_Choudhary_quantum_algorithms_problem).

[Watch Pranav Srikanth's talk](https://www.conf42.com/Quantum_Computing_2024_Pranav_Srikanth_quantum_phase_operator)

[Watch the talk on YouTube](https://youtu.be/x2s0THeqm38).

## Watch the talk

[The Elusive Phase Operator: Unraveling Quantum Mysteries](https://www.conf42.com/Quantum_Computing_2024_Pranav_Srikanth_quantum_phase_operator) at Conf42 Quantum Computing 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
