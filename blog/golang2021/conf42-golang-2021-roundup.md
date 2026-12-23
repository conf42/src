# Conf42 Golang 2021 - from first program to secure enclaves

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/conf42-golang-2021-roundup

In short: Conf42 Golang 2021 roundup - the first Go edition, on learning Go, concurrency done right, Go in the cloud, post-quantum crypto and Go in unusual places

Conf42 Golang 2021 was the first Go edition of Conf42, held online on June 24, 2021, with 25 talks. The range was the point: one track started with people writing their first program in Go, another ended inside Intel SGX enclaves and post-quantum signature schemes. What tied it together was Go's habit of turning into a single static binary that goes anywhere - a terminal, a Lambda function, a Kubernetes operator, a WebRTC server.

All the talks are on the [Conf42 Golang 2021 event page](https://www.conf42.com/golang2021) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrBZ10NENgUnuPHCFKCK4Nlu).

## Can Go be your first language?

[Miriah Peterson](https://www.conf42.com/Golang_2021_Miriah_Peterson_from_zero_to_hero_learning_go) of Weave says yes, from experience: Go was her first programming language, which she admitted is unusual for a compiled language, and she built an open tutorial on GitHub for people who have never coded. [Huseyin Babal](https://www.conf42.com/Golang_2021_Huseyin_Babal_development_for_beginners) of Hazelcast covered the practical first steps - Go modules, the compiler that refuses unused variables, mocking with mockery, building artefacts for CI. [Sylvain Combraque](https://www.conf42.com/Golang_2021_Sylvain_Combraque_Souin_feedback) of Les-Tilleuls.coop learned the language by building Souin, an HTTP cache, and shared what that project taught him about GOPATH, GOOS and GOARCH.

## Goroutines are easy; concurrency isn't

[Jayaganesh Kalyanasundaram](https://www.conf42.com/Golang_2021_Jayaganesh_Kalyanasundaram_concurrency_for_beginners), an SRE at Google, gave a lightning talk on the moment the go keyword and channels clicked, swapping a slice for a channel to stream results as they're ready. [Piyush Verma](https://www.conf42.com/Golang_2021_Piyush_Verma_concurrency_primitives), CTO of last9.io, supplied the grown-up sequel: what a data race actually is, when sync.Mutex and WaitGroup help, and why the atomic package underneath them all is rarely the right tool to share data directly.

## Designing Go code that stays readable

[Jesus Espino](https://www.conf42.com/Golang_2021_Jesus_Espino_struct_embedding_instrumentation_code_generation) of Mattermost showed how the Mattermost server uses struct embedding to layer stores, and where it stopped working - then replaced hand-written OpenTracing and retry layers with generated code. [Francisco Daines](https://www.conf42.com/Golang_2021_Francisco_Daines_archgo_architecture_tooling_test_guidelines_automation) of Walmart presented Arch-Go, inspired by Java's ArchUnit, to test architecture rules in CI instead of pinning them to a wiki page nobody reads. [Ilya Kaznacheev](https://www.conf42.com/Golang_2021_Ilya_Kaznacheev_ddd_fsm_state_machine) of MTS Cloud combined domain-driven design with one finite state machine per domain to run long cloud-provisioning processes. [Dmitry Vinnik](https://www.conf42.com/Golang_2021_Dmitry_Vinnik_ent_making_data_easy) of Facebook introduced Ent, the schema-first ORM Facebook open-sourced, and [Dana Scheider](https://www.conf42.com/Golang_2021_Dana_Scheider_testing_qa_quality_process) of Envato made the case for total quality management when a team has no dedicated QA staff.

## Go in the cloud and on Kubernetes

[Vincent Lesierse](https://www.conf42.com/Golang_2021_Vincent_Lesierse_building_applications_cloud_AWS_CDK) of AWS deployed a Go URL shortener as a Lambda function with the AWS CDK, a VPC across two availability zones in one line. [Matan Cohen](https://www.conf42.com/Golang_2021_Matan_Cohen_skaffold_helm_kubernetes_local_development) of Wix showed Skaffold for continuous local development, including remote debugging across microservices in a cluster. [Mahendra Bagul](https://www.conf42.com/Golang_2021_Mahendra_Bagul_KinD_nGinx_Ingress_Controller_Secured_gRPC_server) of InfraCloud Technologies got mTLS working between a Go gRPC client and server through kind and the NGINX ingress controller. [Mofizur Rahman](https://www.conf42.com/Golang_2021_Mofizur_Rahman_cloud_cloud_native) of IBM told how a team that needed about 30 clusters per workshop ended up building a small cloud on top of IBM Cloud. [Oliver Fuerst](https://www.conf42.com/Golang_2021_Oliver_Fuerst_devops_automation) of Restorepoint described the GitLab pipelines behind 120,000 lines of their own Go and about 2.8 million from libraries, and [Lorna Mitchell](https://www.conf42.com/Golang_2021_Lorna_Mitchell_go_big_apache_kafka_open_source) of Aiven.io covered Kafka from Go: partitions, consumer groups, schemas and AsyncAPI.

## Security, from tokens to post-quantum

[Mathilde Raynal](https://www.conf42.com/Golang_2021_Mathilde_Raynal_quantumresistant_native_go_programs) of Kudelski Security presented native Go implementations of the CRYSTALS schemes, Kyber and Dilithium, because a scalable quantum computer breaks RSA and nobody knows when one arrives. [Moritz Eckert](https://www.conf42.com/Golang_2021_Moritz_Eckert_confidential_computing_Intel_SGX_security_cloud_native) of Edgeless Systems explained why they built EGo to run Go inside SGX enclaves, predicting a fully confidential cloud in about five years. [Mohammad Shahbaz Alam](https://www.conf42.com/Golang_2021_Mohammad_Shahbaz_Alam_API_authorization) of Magic secured a Go API with decentralised identity tokens, and [Gordon Rudd](https://www.conf42.com/Golang_2021_Gordon_Rudd_306090dayplan_careerdevelopment_ciso_career_mapping_ciocareermapping_cyberse) of Stone Creek Coaching stepped away from code entirely for a 30-60-90 day plan for new CISOs.

## Go in unexpected places

The most fun block. [Ishuah Kariuki](https://www.conf42.com/Golang_2021_Ishuah_Kariuki_tty_linux_terminal_emulator_basics) of Hover Developer Services built a terminal emulator from the Linux TTY subsystem and a pseudo-terminal up. [Sean Dubois](https://www.conf42.com/Golang_2021_Sean_Dubois_WebRTC_secret_power) of Apple, who works on the Pion project, argued that WebRTC in Go is a secret superpower, congestion control and head-of-line blocking included. [Marco Nicola](https://www.conf42.com/Golang_2021_Marco_Nicola_deserializing_python_objects_with_GoPickle) of EXOP wrote GoPickle to read Python pickles without running Python at all. [Luis Cardoza Bird](https://www.conf42.com/Golang_2021_Luis_Cardoza_Bird_building_blockchains) of DEVotion assembled a small blockchain from gRPC microservices, and [Preslav Rachev](https://www.conf42.com/Golang_2021_Preslav_Rachev_order_and_chaos_create_immersive_generative_art) of PSV closed the loop from Processing to generative art in Go, the balance between procedure and randomness.

## Sponsors

Thanks to gold sponsors [Mattermost](https://mattermost.com/) and [Teleport](https://goteleport.com/), and silver sponsors [Envato](https://envato.com/about/careers/), [Last9.io](https://last9.io), [Magic](https://magic.link) and [Restorepoint](https://www.restorepoint.com) - most of whom also sent a Gopher to the stage.

Go came back as [Conf42 Golang 2022](https://www.conf42.com/golang2022) and has returned every year since, still compiling to one binary.
