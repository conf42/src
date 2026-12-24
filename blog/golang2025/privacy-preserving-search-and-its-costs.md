# Privacy-preserving search works, but it isn't free

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/privacy-preserving-search-and-its-costs

In short: Siddharth Pratap Singh of Dell Technologies at Conf42 Golang 2025 on PIR, homomorphic encryption, federated learning and the latency they cost search.

Imagine checking a book out of a library without the library learning which book you took. That's private information retrieval, and at [Conf42 Golang 2025](https://www.conf42.com/golang2025), [Siddharth Pratap Singh](https://www.conf42.com/Golang_2025_Siddharth_Pratap_Singh_search_privacy_performance) of Dell Technologies used it to open a tour of privacy-preserving search: the cryptography that makes it possible, the machine learning techniques that keep training data private, and an honest look at what it does to relevance and latency.

It's a conceptual overview rather than a Go or code session, and a well-paced one. Its best quality is that it doesn't pretend privacy comes at no cost.

## Privacy by design, not by patch

Singh traces search from simple keyword matching to today's systems that analyse behaviour and predict intent. More personalisation means more data collected, and GDPR and CCPA pushed engineers to rethink the design. His three principles: privacy by design (built into every layer up front, no bandaid fixes), data minimisation (collect only what the function needs) and encryption at rest, in transit and during processing.

## The cryptographic toolkit

The technical core is a short catalogue:

- **Private information retrieval (PIR)**: fetch data from a server without revealing the query, built on lattice-based cryptography and homomorphic encryption.
- **Secure multi-party computation**: several parties compute a result together without sharing raw inputs. His image is solving a puzzle while keeping your pieces hidden.
- **Query obfuscation**: randomising searches so the pattern reveals less.
- **Distributed trust**: no single party or node holds the keys to everything.

## Keeping the ML pipeline private

For machine learning he covers federated learning (hospitals can train a diagnostic model together without sharing patient records), differential privacy (calibrated noise so no individual stands out), homomorphic encryption (math on a locked safe without opening it) and secure enclaves (hardware-isolated environments for sensitive operations). Together they cover training through deployment.

## The trade-offs

This is the section to watch. Singh was frank that stronger protections cost performance. Search relevance drops as privacy measures tighten; his metaphor is a librarian who whispers answers and sometimes gets them wrong. Query latency rises because every request passes through more systems, and computational costs climb. The mitigations he described are real-time accuracy monitoring, automated resource allocation and adaptive tuning: maximise privacy without turning search into a snail.

## Healthcare, law and finance

His use cases are the high-stakes ones. In healthcare, granular permissions let authorised clinicians retrieve the records they need in an emergency, with audit trails logging every access under HIPAA and GDPR. Legal discovery platforms search mountains of confidential documents during investigations. Financial systems let customers query portfolios and tax history over encrypted data. He reported high success rates across these sectors and suggested a rollout path: modular architecture, incremental upgrades around legacy systems, monitoring and incident response drills, and performance tuning.

## Who should watch

Engineers building search or retrieval over sensitive data (health records, legal documents, financial history) who need a vocabulary for the options and an honest sense of their cost. Cryptographers will find it introductory; that's the point.

## Related Conf42 talks

- [Confidential computing with Go](https://www.conf42.com/Golang_2021_Moritz_Eckert_confidential_computing_Intel_SGX_security_cloud_native) by Moritz Eckert at Conf42 Golang 2021, the secure enclave idea in practice.
- [The Privacy Predicament: Averting the Perils of Data-Hungry Language Models](https://www.conf42.com/Machine_Learning_2024_Pratik_Thantharate_privacy_predicament_datahungry) by Pratik Thantharate at Conf42 Machine Learning 2024.
- [Lyra: Disrupting the full-text search industry with JavaScript](https://www.conf42.com/JavaScript_2022_Michele_Riva_lyra_disrupting_fulltext_search_industry) by Michele Riva at Conf42 JavaScript 2022, for the search engine side.

[Watch Siddharth Pratap Singh's talk](https://www.conf42.com/Golang_2025_Siddharth_Pratap_Singh_search_privacy_performance) or the [YouTube recording](https://youtu.be/NVavxUL1zXo).

## Watch the talk

[Privacy-Preserving Search: Innovations, Applications, and Performance Benchmarks](https://www.conf42.com/Golang_2025_Siddharth_Pratap_Singh_search_privacy_performance) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
