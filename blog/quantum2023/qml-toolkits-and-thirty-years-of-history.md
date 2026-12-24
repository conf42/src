# Quantum machine learning is older than you think, and has five SDKs

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/quantum2023/qml-toolkits-and-thirty-years-of-history

In short: Karthiganesh Durai (BosonQ Psi) at Conf42 Quantum Computing 2023 on QML techniques, the Qiskit, PennyLane and TensorFlow Quantum stack, and its history since 1995

Quantum machine learning did not start with the generative AI boom. At Conf42 Quantum Computing 2023, Karthiganesh Durai, Chief Quantum Architect at BosonQ Psi (BQP), gives a compact tour of QML: what it is good for, which techniques exist, which SDKs you can install today, and a timeline that starts in 1995.

It is a short survey talk, closer to a well-organised map than a tutorial. No code, but plenty of names worth searching for afterwards.

## What is QML, in one breath?

His definition: a research area that explores the interplay of ideas from quantum computing and machine learning. Machine learning revolves around algorithms, model complexity and computational complexity; quantum computers bring parallel processing, and superposition and entanglement are what the industry is using to build more efficient ML algorithms. His headline claim is that QML is becoming a base building block for many scientific solutions built on quantum computing.

The application list is broad: classifying nanoparticles at the subatomic scale (where, as he points out, the data is already quantum information rather than classical data), molecular modelling for drug discovery, weather forecasting, recommendation, space exploration and even large language systems.

## Is half of this just old names with a quantum prefix?

Karthiganesh gets there first. "it is very fancy to prefix the word quantum in front of any technique or any tool," Karthiganesh Durai said at Conf42 Quantum Computing 2023. Support vector machines become quantum SVMs, neural networks become quantum neural networks.

But he argues QML has its own approaches too. His list: quantum binary classifiers, the Grover search algorithm (which he calls fundamental to most QML solutions), quantum-enhanced reinforcement learning, quantum sampling, quantum neural networks, quantum convolutional and dissipative quantum neural networks, hidden quantum Markov models, explainable QML, quantum transfer learning, quantum GANs and fuzzy cognitive maps.

## What can you actually pip install?

This is the most practical stretch of the talk:

- **IBM Qiskit** has machine learning libraries for quantum SVMs, nearest neighbours and neural networks, plus helpers such as the ZZ feature map for encoding classical data, which make it easy to build quantum counterparts of classical models.
- **Xanadu PennyLane** is a Python package that connects to various quantum computers and has the most QML-specific functionality of the bunch.
- **TensorFlow Quantum** from Google, the natural pick if your classical ML already lives in TensorFlow.
- **D-Wave** has its own machine learning libraries, and **PyQuil** from Rigetti rounds out the list.

He also mentions Q# and Amazon Braket, and lands on the safe summary: "So almost all quantum computing platforms have their QML capabilities." He even asks viewers to tell him about the frameworks he missed, which is a refreshingly honest thing to say in a field that ships a new library every week.

## A timeline that predates most of your dependencies

The history section is the part most people will not know. Theoretical work goes back to 1995, with Kak's biologically inspired work. In 2009 D-Wave demonstrated detecting cars in digital images. In 2013 Google and NASA started the Quantum Artificial Intelligence Lab. 2014 brought an all-optical linear classifier, a perceptron that could learn a classification boundary, and quantum genetic algorithms for matching and optimising a dual-motor electric vehicle powertrain. Between 2015 and 2018 came generative models trained for handwritten image generation and traffic flow optimisation on a quantum annealer; 2019 to 2021 brought an experimental demonstration of a quantum speed-up in reinforcement learning time, the quantum neuron and the TensorFlow Quantum release.

The growth curve is the punchline: by his count, QML has been publishing around 1,200 papers a year over the last four years.

## Who should watch

Data scientists and ML engineers who keep hearing about QML and want the vocabulary and the toolchain in one sitting. If you already train variational circuits in PennyLane, you will know most of it; the timeline is still a nice thing to have in your back pocket.

## Related Conf42 talks

- His BosonQ Psi colleague Abhigyan Mishra on [quantum-inspired algorithms in the NISQ era](https://www.conf42.com/Quantum_Computing_2023_Abhigyan_Mishra_algorithms_quantum_benefit_nisq_era), at the same event.
- Vincent van Wingerden on [programming quantum circuits](https://www.conf42.com/Quantum_Computing_2024_Vincent_van_Wingerden_programming_quantum_circuits) at Conf42 Quantum Computing 2024.
- Anushree Nagvekar on [quantum edge AI](https://www.conf42.com/Quantum_Computing_2025_Anushree_Nagvekar_quantum_edge_ai) at Conf42 Quantum Computing 2025.

[Watch Karthiganesh Durai's talk](https://www.conf42.com/Quantum_Computing_2023_Karthiganesh_Durai_qml_next_big_thing)

[Watch the talk on YouTube](https://youtu.be/HqDYZ-66p7I).

## Watch the talk

[QML - The next big thing](https://www.conf42.com/Quantum_Computing_2023_Karthiganesh_Durai_qml_next_big_thing) at Conf42 Quantum Computing 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
