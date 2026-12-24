# Could quantum processing pull more out of LIGO's laser light?

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/quantum2023/quantum-computing-gravitational-wave-detectors

In short: Archit Srivastava (Hewlett Packard Enterprise, AiQyaM) at Conf42 Quantum Computing 2023 on using quantum signal processing in gravitational wave detection

Most quantum use-case talks stop at portfolios and delivery routes. Archit Srivastava went somewhere stranger at Conf42 Quantum Computing 2023: gravitational wave observatories, where quantum noise is one of the main enemies, and where he proposes adding quantum processing before and after the measurement to separate signal from noise. A full stack data engineer at Hewlett Packard Enterprise and founder of the quantum hardware community AiQyaM, he is upfront that this is a research direction, not a result.

The title, In Ignotis, means into the unknown, and the talk is honest about how much of it is unknown. Treat it as a well-illustrated introduction to how detectors like LIGO work plus a sketch of where quantum computing might plug in.

## Why put quantum and astrophysics in the same talk?

Because they sit at opposite ends of physics. Astrophysics deals with black holes and relativity on cosmic scales; quantum physics with the very small. Quantum gravity is the hypothetical theory joining them, with the graviton as its predicted particle, and Srivastava's longer-term hope is that better detection tools could one day help test it experimentally.

He also does a quick tour of today's quantum computers for context: the gold "chandelier" of a dilution refrigerator with the chip near absolute zero at the bottom, cloud access from IBM, Google, Microsoft and Amazon through SDKs such as Qiskit, PennyLane and Braket, and architectures from superconducting and trapped ions to photonics and D-Wave's annealers.

## How does a gravitational wave detector actually work?

Gravitational waves are ripples in spacetime predicted by Einstein's general relativity, sent out strongest when massive bodies such as two black holes or neutron stars spiral into each other and merge. Everything that moves makes them; it is only a question of mass. "Even if I am moving my hand, it is creating gravitational wave ripples in the spacetime fabric," Archit Srivastava said at Conf42 Quantum Computing 2023, but a hand is nowhere near massive enough to be noticed.

The detectors are laser interferometers. A beam splitter sends light down two long vacuum arms, mirrors bounce it back, and when a wave passes, the mirrors shift by a minuscule amount and the light intensity at the detector changes. LIGO's first two sites, Livingston and Hanford, have kilometres-long arms; Virgo in Europe, the underground KAGRA in Japan, the 600-metre experimental GEO 600 in Germany and the planned LIGO-India site in Maharashtra join them. The space-based LISA is meant to escape the arm-length limits of building on Earth. Multiple sites matter because only a signal common to all of them counts as a wave, not a passing car.

## Where does quantum noise come in?

The list of noise sources is long: seismic, gravity gradient, suspension, mirror coating Brownian noise, thermal effects from lasers heating mirrors that weigh tons. One of the biggest contributors is quantum shot noise, caused by quantum vacuum fluctuations, since the instrument is counting photons. Detectors already fight it with squeezed states of light, which raise the signal-to-noise ratio and help pick out faint wave signatures, and machine learning is already used to identify the waves of interest among the noise.

## What is the proposal?

Two places to add quantum processing around the photodetector measurement:

- **Quantum signal pre-processing**: process the light before measurement to extract quantum information potentially hidden in the wave, using Hilbert space for a wider spectrum of data. He cites the GEO 600 team's work as the inspiration.
- **Quantum signal post-processing**: today's post-processing is classical, including its machine learning steps. A quantum equivalent, with quantum machine learning in place of classical models, might speed up processing and improve signal isolation, so errors are separated more efficiently.

The foundation he points to is the 16-metre frequency-dependent squeezing experiment for the A+ upgrade of Advanced LIGO, together with GEO 600's efforts. His picture is a modular setup: optical or software stages, each targeting a particular quantum algorithm or optical technique, that could be swapped in after a wave is isolated.

## What does it add up to?

His conclusions are carefully hedged: these methods might help explore quantum gravity, might lead to a hypothesis for experimentally proving gravitons, and may improve gravitational wave detection along the way. He also makes the spin-off argument familiar from CERN and LIGO: the engineering built for fundamental physics tends to end up in medicine and elsewhere.

## Who should watch

Physics-curious engineers who want a clear explanation of interferometric detection, and quantum people looking for a less crowded application area to read about. Anyone wanting a worked quantum algorithm or measured speed-up will not find one here.

## Related Conf42 talks

- Amit Modhwadia on [gravity, quantum sensors and the future of GPS](https://www.conf42.com/Quantum_Computing_2023_Amit_Modhwadia_gravity_quantum_sensors_gps_tech).
- Karthiganesh Durai on [quantum machine learning as the next big thing](https://www.conf42.com/Quantum_Computing_2023_Karthiganesh_Durai_qml_next_big_thing), the post-processing ingredient here.
- Archit Srivastava returned with [a tour of the quantum hardware ecosystem](https://www.conf42.com/Quantum_Computing_2024_Archit_Srivastava_principium_hardware_ecosystem) at Conf42 Quantum Computing 2024.

[Watch Archit Srivastava's talk](https://www.conf42.com/Quantum_Computing_2023_Archit_Srivastava_in_Ignotis_introduction_astrophysics)

[Watch the talk on YouTube](https://youtu.be/Sp2FZ5s6Qhc).

## Watch the talk

[In Ignotis : An introduction to Quantum Computing & Astrophysics](https://www.conf42.com/Quantum_Computing_2023_Archit_Srivastava_in_Ignotis_introduction_astrophysics) at Conf42 Quantum Computing 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
