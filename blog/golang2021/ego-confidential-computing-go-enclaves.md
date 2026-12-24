# Put a Go service in an SGX enclave with one extra command

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/ego-confidential-computing-go-enclaves

In short: Moritz Eckert (Edgeless Systems) at Conf42 Golang 2021 on confidential computing in Go with EGo, covering enclaves, remote attestation and sealing

The cloud is other people's computers, and confidential computing is how you stop those people from reading your data while it is being processed. At [Conf42 Golang 2021](https://www.conf42.com/Golang_2021_Moritz_Eckert_confidential_computing_Intel_SGX_security_cloud_native), Moritz Eckert of Edgeless Systems showed how EGo, their open source modified Go compiler, turns an ordinary Go HTTP service into an Intel SGX enclave: build with ego-go, add an ego sign step, then ego run. He then added remote attestation over TLS and encrypted state on disk, each in a few lines.

Edgeless Systems is a startup from Bochum, Germany, founded in 2019 with about ten engineers, building open source confidential computing tools.

## What problem does confidential computing solve?

Your workload in the cloud shares hardware, hypervisors and operating systems with people you have never met, and with other customers' code separated only by ordinary isolation. For individuals that means breach risk. For companies it also means lost value: regulated data that can't move to the cloud, or data two firms could analyse together if neither had to trust the other.

The hardware answer is the enclave, which he defines by four properties:

- **Isolation** from everything else on the machine.
- **Runtime memory encryption**, so even direct memory access sees no plaintext.
- **Sealing**, persisting state encrypted so only the enclave can read it back.
- **Remote attestation**, proving to an outside party which code and data are running.

Examples from the talk include Germany's electronic health records and e-prescriptions, Signal's private contact discovery, and wallets on commodity cloud CPUs instead of special hardware. The bold forecast he quotes, from a cloud security manager, is that the cloud will be fully confidential in five years.

## Why Go, and what EGo changes

Confidential computing is a cloud technology, and cloud native means microservices. "Most software there is written in Go," Moritz Eckert said at Conf42 Golang 2021. When Edgeless started there was no Go support for enclaves, so they built it: a modified compiler, SGX-specific tooling, and libraries for code inside and outside the enclave. Install from the snap store or a Debian package, and Microsoft's Azure confidential computing docs point to it too.

## Demo one: a key-value store, now in an enclave

The demo app is a small HTTP secret store backed by a Go map and saved to a file. Normally you build with go build. For the enclave you build with ego-go build, then run ego sign, which produces a signing key pair and an enclave.json configuration with SGX parameters, then start it with ego run. The client works unchanged. The docs at ego.dev explain every configuration field, and the same flow works for bigger apps; their usual showcase is HashiCorp Vault.

## Demo two: how does the client know it's the real service?

An enclave in the cloud is useless if a malicious copy can sit in its place and collect secrets. In remote attestation the service produces a signed identity report, a quote in SGX terms, and the client checks it before sending anything. EGo hides this in TLS. On the server, one call creates a TLS config that embeds the quote in the certificate, and ListenAndServe becomes ListenAndServeTLS. OpenSSL shows the quote as a binary extension in the certificate. On the client, a matching call creates a TLS config with a verify function that checks the security version, product ID and signer ID, the last from ego signerid. Set a secret, and the verified connection carries it end to end.

## Demo three: sealing state to disk

The demo still wrote its map to disk in plaintext. EGo's crypto package offers sealing tied either to the product key, meaning any instance of this service, or to a unique key for one specific instance. He seals with the product key before writing and unseals on load. One gotcha he points out: EGo doesn't mount the host file system by default, so nothing leaks by accident, and the file lands in memory until you declare a mount point in enclave.json. After a restart the encrypted state loads back correctly.

## From one enclave to a cluster

Scaling to four pods means the instances must attest each other and sync state, and outside clients should still see one service. That is MarbleRun, which he calls the control plane for confidential computing. It works with Kubernetes and existing service meshes and extends confidentiality, integrity and verifiability to the whole deployment.

## Who should watch

Go developers handling sensitive data in the cloud, and platform engineers wondering what SGX looks like in practice. The demos are short and real; you need no hardware security background to follow them.

## Related Conf42 talks

- Mathilde Raynal on [post-quantum cryptography in native Go](https://www.conf42.com/Golang_2021_Mathilde_Raynal_quantumresistant_native_go_programs), from the same event.
- Srinivas Vallabhaneni on [enclaves and confidential security](https://www.conf42.com/Golang_2025_Srinivas_Vallabhaneni_enclaves_security_confidential) at Conf42 Golang 2025.
- Aditi Mallesh on [identity security for microservices](https://www.conf42.com/Golang_2025_Aditi_Mallesh_identity_security_microservices) at Conf42 Golang 2025.

[Watch the talk on YouTube](https://youtu.be/hCVLZ8-7_Yg).

## Watch the talk

[Confidential computing with Go](https://www.conf42.com/Golang_2021_Moritz_Eckert_confidential_computing_Intel_SGX_security_cloud_native) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
