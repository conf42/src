# Post-quantum crypto in Go is faster than you'd think, just bigger

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/kyber-dilithium-post-quantum-go

In short: Mathilde Raynal (Kudelski Security) at Conf42 Golang 2021 on crystals-go, a side-channel-hardened Go port of the Kyber and Dilithium schemes

Post-quantum cryptography has a reputation for being slow. At [Conf42 Golang 2021](https://www.conf42.com/Golang_2021_Mathilde_Raynal_quantumresistant_native_go_programs), Mathilde Raynal of Kudelski Security presented crystals-go, a Go port of the lattice-based Kyber and Dilithium schemes, which in her benchmarks ran faster than RSA and ECDSA from Go's crypto packages. The catch is bandwidth: keys, signatures and ciphertexts are much larger. Bolted into WireGuard, it added 0.2 ms and two extra IP packets.

The library came out of her master's thesis, a joint project between Kudelski Security and EPFL.

## Why bother before quantum computers exist?

Quantum algorithms break public-key schemes such as RSA outright. Symmetric ciphers and hash functions are weakened rather than broken and can be fixed with longer keys. Public-key cryptography is everywhere: password managers like gopass, SSH, encrypted email, VPNs, cryptocurrencies. Making RSA itself quantum-resistant by growing its keys is no answer, since that would take 1 TB keys.

The timing argument is the one engineers should take home. Research and standardisation, then deployment, then a complete transition across security infrastructure is a long road, and nobody knows when a scalable quantum computer will reach attackers. "the correct answer actually was yesterday," Mathilde Raynal said at Conf42 Golang 2021, on when to start. Her cautionary tale is Git's slow move away from SHA-1, which stayed in use long after it was known to be weak. Crypto agility, swapping primitives in running systems, is hard, and that is the reason to start early.

## Signatures and key encapsulation, the two jobs to replace

A short refresher maps out what has to be swapped. Public-key crypto does authentication through digital signature algorithms (DSA), and encryption mostly in hybrid form: public-key cryptography is too slow for bulk data, so a key encapsulation mechanism (KEM) safely moves a symmetric key, and symmetric encryption does the rest.

The CRYSTALS suite covers both. Dilithium is the signature scheme and Kyber the KEM. Both were finalists in the NIST post-quantum competition, which her abstract notes started in 2016 with 105 candidates and narrowed to 15 finalists in 2020. Kudelski picked them for their simplicity, tight security proofs and versatility. Their one real drawback is output size.

## An API that makes you pick a security level first

The port from the C reference implementation is not a line-by-line translation. The team added countermeasures against published side-channel attacks and used Go's own features for speed and reliability. Using it takes two steps. First you choose a security level, which fixes every internal parameter so you can't mix them up: NewDilithium2, 3 or 5, and NewKyber512, 768 or 1024. Then you call the core methods:

- **Dilithium**: KeyGen returns the verification and signing keys, Sign takes the secret key and message, Verify returns a boolean.
- **Kyber**: KeyGen returns a key pair, Encaps takes the public key and random coins and returns a ciphertext plus shared secret, and Decaps recovers the same shared secret from the ciphertext with the secret key.

## The numbers, at the recommended level

Her figures for the middle security level:

| Scheme | Runtime (ms) | Sizes (bytes) |
|---|---|---|
| Dilithium | KeyGen 0.4, Sign 1.8, Verify 0.5 | public key 1,952, signature 3,293 |
| Kyber | KeyGen 0.4, Encaps 0.2, Decaps 0.3 | public key 1,184, ciphertext 1,088 |

Against Go's ECDSA (for Dilithium) and RSA-OAEP (for Kyber) at equivalent classical security, crystals-go came out faster on runtime and clearly worse on bandwidth. The WireGuard experiment is the practical test, and the overhead of 0.2 ms and two IP packets is small enough to call it practical. Her closing advice reaches past this library: implementation security is the part people overlook, so pick crypto libraries that take side channels seriously.

## Who should watch

Go developers who own anything with TLS, SSH, signatures or VPN tunnels and want a clear 101 on why post-quantum migration is a today problem. You don't need lattice maths; she skips it on purpose. The code is open source at [kudelskisecurity/crystals-go](https://github.com/kudelskisecurity/crystals-go).

## Related Conf42 talks

- Moritz Eckert on [confidential computing with Go and Intel SGX](https://www.conf42.com/Golang_2021_Moritz_Eckert_confidential_computing_Intel_SGX_security_cloud_native), from the same event.
- Krishna Anumula on [encryption and data security](https://www.conf42.com/Golang_2025_Krishna_Anumula_encryption_data_security) at Conf42 Golang 2025.
- Mohammad Shahbaz Alam on [API authorization](https://www.conf42.com/Golang_2021_Mohammad_Shahbaz_Alam_API_authorization), also at Conf42 Golang 2021.

[Watch the talk on YouTube](https://youtu.be/UvnBJr4-xX4).

## Watch the talk

[Quantum-Resistant Native Go Programs: Taking the (Quantum) Leap](https://www.conf42.com/Golang_2021_Mathilde_Raynal_quantumresistant_native_go_programs) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
