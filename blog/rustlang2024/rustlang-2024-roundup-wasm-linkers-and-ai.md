# Conf42 Rustlang 2024: WebAssembly, linkers and Rust under AI workloads

Conf42 Blog, 2024-08-23. https://www.conf42.com/blog/rustlang2024/rustlang-2024-roundup-wasm-linkers-and-ai

In short: The Conf42 Rustlang 2024 roundup: 16 talks on Rust with WebAssembly, what rustc hands the linker, Rust in data and AI systems, edge security and the web.

[Conf42 Rustlang 2024](https://www.conf42.com/rustlang2024) went out on August 22 with 16 talks, and it was a broader church than the name suggests. Some sessions stayed close to the compiler, with symbols, static libraries and the WebAssembly boundary. Others asked what the borrow checker buys you once the code is feeding a data warehouse, a generative model or a device at the edge. A few wandered well past Rust altogether, into BI data layers, enterprise AI and SME security. If you came for ownership and lifetimes you got them, along with a decent tour of where Rust developers end up working.

## What happens between rustc and a running binary?

The most low-level talk of the day came from [Shriram Balaji](https://www.conf42.com/Rustlang_2024_Shriram_Balaji_unlinked_rustc_symbols) of Microsoft, who took the linker seriously for once. His session walks through how rustc hands work to the linker on Unix-like systems, how symbol resolution and the ELF format fit together, the quirks of manually linking static libraries, what link-time optimisation changes, and how linkers compare. Peeking into .o files is the kind of thing most of us only do when a build has already gone wrong, and this is a calmer way to learn it.

## WebAssembly as the other way to ship Rust

WebAssembly carried a good share of the programme. [Deepu K Sasidharan](https://www.conf42.com/Rustlang_2024_Deepu_K_Sasidharan_kubernetes_containerless_webassembly) of Auth0 pitched WebAssembly and Rust as an alternative to containers on Kubernetes, starting from what WebAssembly is and getting to tools such as Krustlet and WasmEdge. [Andrey Makarov](https://www.conf42.com/Rustlang_2024_Andrey_Makarov_wasm_assembly_code_web) of Islamic Coin came at it from the browser side, with examples of Rust and JavaScript talking through WASM, and the pros, cons and pitfalls as a Rust developer sees them.

## Rust where data and AI run

Several speakers argued that Rust's guarantees matter most in systems that move a lot of data. [Vishnu Chilukoori](https://www.conf42.com/Rustlang_2024_Vishnu_Chilukoori_Srikanth_Gangarapu_empowering_fearless_programming) of Amazon and Srikanth Gangarapu of AT&T mapped ownership, borrowing, lifetimes, pattern matching and traits onto data engineering, with zero-cost abstractions and concurrency support doing the heavy lifting for pipelines. [Karan Khanna](https://www.conf42.com/Rustlang_2024_Karan_Khanna_genai_scalable_systems_ai) of Coupang made the case for Rust's safety and performance in scalable generative AI systems.

[Raj Kollimarla](https://www.conf42.com/Rustlang_2024_Raj_Kollimarla_generative_secure_creation_ai) of Block looked at the uglier side of generative AI: deepfakes, protecting creative content and building detection with Rust tooling. [Metin Sarikaya](https://www.conf42.com/Rustlang_2024_Metin_Sarikaya_common_business_layer_importance) of Akbank went one layer below the models, arguing that a structured star schema and well-built data marts decide whether BI dashboards and AI projects get anything useful to work with. [Vinay Puri](https://www.conf42.com/Rustlang_2024_Vinay_Puri_ai_enhancements_productivity_enterprise) of Amazon covered AI-driven productivity in enterprise engineering, with case studies.

## Performance, resilience and the edge

The reliability talks were language-agnostic, and that's no bad thing for a Rust audience that likes to know why systems fall over. [Suraj Modi](https://www.conf42.com/Rustlang_2024_Suraj_Modi_system_resilience_backoff_computing) of Uber explained exponential backoff in distributed systems and where it pays off in cloud platforms, microservices and databases. Every retry loop without it is a small denial-of-service attack you wrote yourself. [Reetha Vadakkekkara](https://www.conf42.com/Rustlang_2024_Reetha_Vadakkekkara_software_optimization_scaling_performance) of Tata Consultancy Services went from finding bottlenecks to global availability, disaster recovery and cost.

[Venukumar Chirlawar](https://www.conf42.com/Rustlang_2024_Venukumar_Chirlawar_edge_computing_security) of Amazon took Rust's memory safety and concurrency model to edge computing, where devices need efficiency and resistance to vulnerabilities at once. [Nkorom Ezekiel](https://www.conf42.com/Rustlang_2024_Nkorom_Ezekiel_cyber_awareness_small_enterprises) of USCO stepped back to the people side of security: small and medium enterprises with limited budgets and expertise, and why awareness is their cheapest defence. [Abhinav Chunchu](https://www.conf42.com/Rustlang_2024_Abhinav_Chunchu_quantum_software_development_computing) of Lowes looked further out, at how qubits, superposition and hybrid quantum models might meet Rust development in cryptography and optimisation.

## Developer experience and the web

[Venkatesh Kunchenapalli](https://www.conf42.com/Rustlang_2024_Venkatesh_Kunchenapalli_platform_engineering_devops_experience) of Flexport brought platform engineering to Rust teams: automated setups and internal developer platforms, so a new project starts from a working toolchain instead of a wiki page. On the web track, [Nitish Mehrotra](https://www.conf42.com/Rustlang_2024_Nitish_Mehrotra_web_adaptive_components_design) of Meta built adaptive, responsive web components with Rust alongside HTML5 and CSS3, with performance and accessibility in mind. [Andreas Moller](https://www.conf42.com/Rustlang_2024_Andreas_Moller_web_build_design_development) of toddle asked whether a text editor is really the best tool for building visual web apps, and what changes when designers can adjust a border radius without filing a ticket for a developer.

## Thanks to the partners

The event ran with [StarterAI](https://www.starterai.dev/) as newsletter partner and [HockeyStick](https://www.hockeystick.show/) as podcast partner, alongside media partners including [CodeCrafters](https://codecrafters.io/?r=2qF), [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/), [No Fluff Jobs](https://nofluffjobs.com/?utm_source=partner_website&utm_medium=logo&utm_campaign=patronage&utm_term=&utm_content=conf42) and [80 Level](https://80.lv).

Every talk is on the [Conf42 Rustlang 2024 page](https://www.conf42.com/rustlang2024) and in the [YouTube playlist](https://www.youtube.com/playlist?list=PLIuxSyKxlQrCUI0rJOqQKvP8IO7RWPPH6). The series continued a year later with [Conf42 Rustlang 2025](https://www.conf42.com/rustlang2025), for anyone who wants to see how far the WebAssembly and AI threads went.
