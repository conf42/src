# Formal proofs, simulation and ML together for PCIe and USB4 verification

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/ml2025/ml-guided-verification-for-pcie-and-usb4

In short: Intel's Jena Abraham at Conf42 Machine Learning 2025 on hybrid hardware verification: formal methods, FPGA-accelerated simulation and ML test targeting.

Every new generation of PCIe or USB multiplies the states a verification team has to cover, and the tape-out date does not move to compensate. Jena Abraham, senior design verification engineer and technical program manager at Intel, showed at [Conf42 Machine Learning 2025](https://www.conf42.com/ml2025) how her team layers formal methods, FPGA-accelerated simulation and machine learning so the expensive testing goes where bugs actually live.

For software engineers this is a peek into a world where a missed edge case costs a re-spin of silicon. For hardware folks, it's a compact tour of where ML has earned a seat in the verification flow.

## Three walls: time, coverage, scale

Abraham names the constraints up front. Timelines shrink while protocol complexity grows, and manual test creation can't keep up. Large test suites still miss rare edge cases at protocol boundaries and during state transitions, which is exactly where field failures come from. And standards like PCIe Gen 5 and Gen 6 and USB4 bring far more states, configurations and timing requirements than their predecessors, so the number of test vectors needed grows by orders of magnitude.

## Each layer covers the others' blind spots

The approach is hybrid. Formal verification, using symbolic execution and theorem proving, explores the full state space and gives no false negatives for the bug classes it covers, which matters for spec compliance at the architecture level. But formal models abstract away electrical noise, race conditions and timing violations, so dynamic simulation runs the implementation under real traffic and varied configurations. ML sits between the two, reading verification results and coverage data and reprioritising tests, with insights flowing in both directions.

## FPGAs for raw speed

Offloading packet parsing, protocol state monitoring and real-time error detection onto FPGAs is where the headline numbers sit: Abraham reports an 85% reduction in overall verification time compared with CPU-based methods and a 12x increase in transaction throughput, thanks to the parallelism of FPGA fabric. Lower latency also means the system can react to protocol events as they happen, which helps when chasing transient faults.

## Models trained on old bugs find new ones

The ML core is supervised learning on historical verification outcomes, passing and failing, with past defects classified by experts so the labels mean something. Each protocol gets its own neural network tuned to its timing, sequencing and encoding behaviour, with hyperparameter tuning aimed at generalisation rather than memorising old failures.

The architecture she shows is specific. Inputs combine protocol parameters (encoding schemes, error-checking rules, flow control), timing and synchronisation data, state-transition vectors and historical defect patterns. Hidden layers mix temporal convolutional networks for waveform and transaction streams, bidirectional LSTMs for handshakes and error recovery that make sense read both ways, and multi-head attention to focus on state transitions. Outputs rank test vectors by confidence, map which parts of the spec are under-tested, flag violations in real time and give a probability distribution over likely defect types.

She cites 94% accuracy in predicting high-risk edge cases and 97% precision in picking high-yield test vectors, with the models retrained on every new round of verification data.

## Generated tests and smarter features

ML-driven test generation replaces some expert-written and constrained-random scenarios, aiming for more vectors with less redundancy and adjusting output as coverage gaps appear. Feature selection extracts the parameters that matter from the spec, detects correlations (a violation that only shows up under a specific timing condition), ranks parameters by their bug-finding potential and keeps refining.

## Where it goes next

Her outlook: reinforcement learning so verification strategies optimise themselves, predictive models that flag design flaws before implementation, knowledge transfer across Ethernet, PCIe and USB, and verification that shifts left to guide design from the start.

## Who should watch

Design verification engineers and EDA tool builders, plus ML engineers looking for a domain where labelled failure data is rich and precision is everything. The talk shows architectures and results, not code or tooling names, so treat the numbers as the team's reported figures.

## Related Conf42 talks

- [Advanced test harness infrastructure for validating ARM and FPGA-based systems](https://www.conf42.com/DevOps_2025_Stefan_Raus_arm_fpga_testing), Stefan Raus (Analog Devices), Conf42 DevOps 2025
- [AI-powered observability in semiconductor design](https://www.conf42.com/Observability_2025_Naveen_Desai_design_semiconductor_40), Naveen Desai (Marvell Technology), Conf42 Observability 2025
- [Stop writing tests!](https://www.conf42.com/Python_2021_Zac_HatfieldDodds_stop_writing_tests_fuzzing_propertybased_testing), Zac Hatfield-Dodds (Australian National University), Conf42 Python 2021

[Watch Jena Abraham's talk](https://www.conf42.com/Machine_Learning_2025_Jena_Abraham_hardware_verification_innovations)

[Watch the talk on YouTube](https://youtu.be/-QL5tfqi9OM).

## Watch the talk

[Machine Learning Innovations in Hardware Verification for High-Speed Protocol Testing](https://www.conf42.com/Machine_Learning_2025_Jena_Abraham_hardware_verification_innovations) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
