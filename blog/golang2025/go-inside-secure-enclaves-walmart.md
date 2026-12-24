# Put only the sensitive services in the enclave, and write them in Go

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/golang2025/go-inside-secure-enclaves-walmart

In short: Srinivas Vallabhaneni of Walmart at Conf42 Golang 2025 on confidential computing with Go, covering TEEs, attestation, sealing and enclaves in microservices.

Firewalls protect you from people outside. Confidential computing is for the day the threat is the infrastructure itself. At Conf42 Golang 2025, [Srinivas Vallabhaneni](https://www.conf42.com/Golang_2025_Srinivas_Vallabhaneni_enclaves_security_confidential), a senior software engineer at Walmart Global Tech, made the case that trusted execution environments are now practical for production, and that Go is a better fit for them than its reputation in systems programming suggests.

## Why the perimeter is not enough

Srinivas opens with the attack surface: microservices, APIs, cloud and edge have multiplied the entry points, and he cites the figure that nearly 80% of data breaches involve misuse of privileged access. If attackers are mostly misusing what is already trusted, VPNs and IAM do not save you. You need data to stay protected even when the host is compromised.

That is the job of a trusted execution environment (TEE), which he describes as a lockbox inside the CPU. Three properties make it work: isolation (even someone with root cannot read the enclave's memory), attestation (you can prove only verified code is running inside) and encryption across the data's whole life, including during execution. His summary is that this is zero trust implemented in hardware.

## The overhead argument has mostly gone away

The usual objection to enclaves was speed. Srinivas puts numbers on the change: in 2018, running code inside an enclave could cost up to 35% in performance; on modern hardware five years later he puts it at around 4%. That moves TEEs from research prototypes into the set of things you can reasonably put on a production path.

Why Go, when TEEs are usually associated with C or Rust? His reasons: a small runtime footprint suits resource-constrained enclaves, type safety and simple syntax cut down on memory corruption bugs in code that must be trustworthy, and goroutines keep parallel work lightweight. Go's structure also makes it easy to write the enclave lifecycle as a clean state machine: initialise the enclave and its keys, attest, run the sensitive logic, then seal the results so they are encrypted before they leave.

## Not everything belongs in the lockbox

The most practical idea in the talk is selective placement. In a microservice architecture, Srinivas encrypts data at ingestion, runs only the services that touch PII or other sensitive logic inside an enclave, lets supporting services do blind processing on encrypted payloads, and decrypts results only for consumers that pass attestation. You pay the enclave cost only where a breach would actually hurt.

His worked scenario is analytics on encrypted data: encrypted input from users or edge devices flows into a TEE-based analytics engine, gets decrypted and analysed inside, and leaves sealed. He pitches that zero-trust pipeline at healthcare, finance and multi-tenant SaaS.

## It fits the DevOps toolchain now

He also answers the question he says comes up most: can this go into a normal delivery pipeline? His answer is yes. Attestation checks can gate deployments, Kubernetes operators can schedule enclave workloads through extended CRDs, and HashiCorp Vault can distribute secrets to enclaves.

He is honest about what remains hard: side-channel attacks, remote attestation across large or hybrid clusters, key distribution to isolated nodes, and keeping the API between enclave and non-enclave code small enough not to leak. He closes on multi-party computation, confidential containers and zero-knowledge proofs as where the field is going.

## Who should watch

Go engineers building services that handle regulated data, and security architects weighing whether confidential computing is worth piloting. It is an overview with an architecture sketch rather than a code walkthrough, so pair it with something hands-on if you want to write your first enclave.

## Related Conf42 talks

- [Confidential computing with Go](https://www.conf42.com/Golang_2021_Moritz_Eckert_confidential_computing_Intel_SGX_security_cloud_native) by Moritz Eckert, the earlier Conf42 Golang take on Intel SGX and Go.
- [Zero Trust Security: From Perimeter Defense to Continuous Verification in the Modern Enterprise](https://www.conf42.com/Machine_Learning_2025_Vaibhav_Anil_Vora_zero_trust_security) by Vaibhav Anil Vora, for the wider zero-trust picture.

[Watch Srinivas Vallabhaneni's talk](https://www.conf42.com/Golang_2025_Srinivas_Vallabhaneni_enclaves_security_confidential).

[Watch the talk on YouTube](https://youtu.be/YPoT5t6Gr5g).

## Watch the talk

[Scaling Secure Enclaves: Confidential Computing in Go-Powered Distributed Systems](https://www.conf42.com/Golang_2025_Srinivas_Vallabhaneni_enclaves_security_confidential) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
