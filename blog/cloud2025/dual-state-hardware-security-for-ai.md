# If the silicon is compromised, every layer above it is too

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/cloud2025/dual-state-hardware-security-for-ai

In short: FNU Parshant of Arm at Conf42 Cloud Native 2025 on dual-state hardware security for AI systems, from address-space partitioning to secure boot and enclaves.

Most AI security talks stop at the API, the model weights or the prompt. FNU Parshant, a logic design engineer at Arm with more than a decade in the field, went several floors down at Conf42 Cloud Native 2025: his talk explains dual-state hardware security models, where the chip itself splits the world into secure and non-secure states, and why that split matters more as AI pushes hardware harder.

It is a clear, well-paced explainer for software people who rarely think about what happens below the kernel.

## Hardware is the bedrock, and it cracks quietly

Parshant's core argument is that AI is not just another application. High-speed accelerators, bigger data pipelines and complex algorithms all widen the attack surface, and hardware flaws are much harder to detect and fix than software ones. Once the hardware is compromised, the OS, the applications and the models on top are all exposed.

His cautionary tale is Spectre and Meltdown: speculative execution was a performance feature until it became a data leak. As AI workloads demand ever more from CPUs and GPUs, he warns, performance features can open security gaps in the same way.

## A vault behind several locked doors

The foundation is address-space partitioning. Memory is divided into secure and non-secure regions; cryptographic operations, key storage and critical code run only in the protected zone, while ordinary applications run in lower-privileged areas. Memory management units and security controllers act as the locked doors in his analogy of a vault inside an office building.

On top of that come boundary markers and isolated enclaves, with Arm TrustZone and Intel SGX as the examples he names. Critical operations, encryption keys and sensitive model parameters live in the enclave, so they stay protected even if the main operating environment falls. Least privilege, enforced in silicon.

## Trust starts at power-on and gets rechecked

Secure boot builds the chain of trust. Firmware anchored in hardware checks the signature of the bootloader before running it, the bootloader verifies the kernel the same way, and a broken link stops everything after it. That shuts out rootkits that try to load before the OS and hide from security tools.

Boot is not the end of it. Parshant describes continuous runtime integrity checks on memory access, execution flow and stack behaviour, increasingly driven by machine learning. AI workloads help here because training, inference and preprocessing are predictable, so a model can learn what normal looks like for each and flag, say, a privilege change without authorisation or a burst of reads in a secure region. Periodic self-tests then recompute hashes and re-verify signatures on systems that may run for weeks without a reboot.

## The threats beyond the chip

Put together, these pieces form the dual-state model, which he credits with three benefits: protecting AI models as intellectual property, keeping sensitive data compliant with regimes like GDPR and HIPAA, and containing breaches so critical operations keep running.

He is careful to call it not a catch-all, and spends the closing on what it does not cover: supply chain risk from counterfeit chips and tampered firmware (answered by secure device identifiers, tamper-evident packaging and attestation), quantum-resistant encryption for hardware meant to last a decade, new attack vectors in neuromorphic chips, and constrained edge AI devices.

## Who should watch

Platform and security engineers deploying AI on shared or edge hardware, and anyone who has nodded at the words "confidential computing" without being sure what the chip actually does. Hardware security specialists will find it introductory.

## Related Conf42 talks

- [Srinivas Vallabhaneni on scaling secure enclaves and confidential computing in Go](https://www.conf42.com/Golang_2025_Srinivas_Vallabhaneni_enclaves_security_confidential) is the software side of enclaves.
- [Swapnil Shinde on blockchain for secure, immutable firmware updates](https://www.conf42.com/Internet_of_Things_IoT_2023_Swapnil_Shinde_blockchain_immutable_firmware) tackles the firmware supply chain.
- [Jena Abraham on machine learning in hardware verification](https://www.conf42.com/Machine_Learning_2025_Jena_Abraham_hardware_verification_innovations) looks at catching chip problems before they ship.

[Watch Parshant's talk](https://www.conf42.com/Cloud_Native_2025_FNU_Parshant_securing_hardware)

[Watch the talk on YouTube](https://youtu.be/Kb77GEqw_6A).

## Watch the talk

[Securing Tomorrow’s Hardware: Dual-State Models in the AI Era](https://www.conf42.com/Cloud_Native_2025_FNU_Parshant_securing_hardware) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
