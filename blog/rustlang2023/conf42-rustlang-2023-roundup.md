# Conf42 Rustlang 2023: from bootloaders to nuclear labs, and lots of tests

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/rustlang2023/conf42-rustlang-2023-roundup

In short: Conf42 Rustlang 2023 roundup - 14 talks on learning Rust, Rust in embedded and serverless, vector databases, numerics and a test-first mindset

[Conf42 Rustlang 2023](https://www.conf42.com/rustlang2023) went out on August 24, 2023 with 14 talks, and the most striking thing about the lineup was where Rust had already turned up: a Bosch bootloader, a vector database rewritten from C++, an AWS Lambda bill, and the data pipeline of a nuclear research lab. The other half of the day was about getting there, with talks on learning the language, testing it properly and picking somewhere to host it.

Every talk is on the [event page](https://www.conf42.com/rustlang2023) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrAK-qfMuIkOnIAqOu3Snij7).

## How do you actually learn Rust?

The getting-started track had a clear opinion: build small things. [Jim Lynch](https://www.conf42.com/Rustlang_2023_Jim_Lynch_building_cli_tools) argued that twenty small, test-driven CLI exercises teach more than one big project, working up from argument parsing to a travelling salesman solver, each exercise with an imaginary real-world reason to exist.

[David Oyinbo](https://www.conf42.com/Rustlang_2023_David_Oyinbo_building_safe_fast_software_future) of HeySummit went the other way and started from the problem: a memory leak, then why manual frees and garbage collectors both have costs, then ownership and borrowing as the third option. If the borrow checker has ever felt arbitrary, this is the talk that explains what it is protecting you from.

[Ovidiu Ionescu](https://www.conf42.com/Rustlang_2023_Ovidiu_Ionescu_java_programmers_personal_perspective) of Ahold brought the question every enterprise Java shop eventually asks: Rust is sold as a C++ replacement, but does it stand a chance against Java for business code?

## Rust where safety is not optional

Two talks came from industries where a crash is more than a bad afternoon. [Yashwanth Singh M](https://www.conf42.com/Rustlang_2023_Yashwanth_Singh_M_sbb_secure_building_blocks) of Bosch Global Software Technologies presented rustBoot and Secure Building Blocks. The case for Rust in automotive and IoT security is that memory corruption bugs become impossible short of a compiler or hardware fault, and that a bootloader should do very little: check the signature on the firmware image, update safely, get out of the way.

[John Darrington](https://www.conf42.com/Rustlang_2023_John_Darrington_nuclear_rust) of Idaho National Laboratory told the story of getting Rust into one of the most risk-averse places there is. The way in was not the reactor but the data pipeline, and the result was a reactor digital twin built in under six months. Getting data scientists to try a new language through committees is its own engineering problem, and he treated it like one.

## Speed you can measure and bill

[Lei Xu](https://www.conf42.com/Rustlang_2023_Lei_Xu_lancedb_oss_serverless_vector_db) of LanceDB explained why the team rewrote its C++ core in Rust in under a month and came out faster, with hand-tuned SIMD k-means, stable Rust only, and a vector index designed to live on S3 rather than on a server you manage.

[Roman Boiko](https://www.conf42.com/Rustlang_2023_Roman_Boiko_serverless_workloads) of AWS made the economic argument. Lambda charges for memory multiplied by milliseconds, so a language that uses less of both pays off directly. He suggested rewriting only the hot functions, showed cargo lambda, and built a Lambda extension in Rust.

[Felipe Zapata](https://www.conf42.com/Rustlang_2023_Felipe_Zapata_numerical_applications) of Altas Technologies gave the counterweight for numerical code: Rust is fast by default, so write a correct, readable MVP first, then profile and benchmark with criterion, check properties with proptest, and ship to Python with Maturin.

## Rust as a tool for building tools

A good part of the day was people bending the language to their own workflows. [Michael Birch](https://www.conf42.com/Rustlang_2023_Michael_Birch_smart_contracts_indexers_crosscompilation) of Aurora Labs showed how traits, generics and conditional compilation let one codebase be both a Wasm smart contract and the indexer that reads its data off the chain, which beats waiting on slow network calls to the blockchain.

[John Rexes Murro](https://www.conf42.com/Rustlang_2023_John_Rexes_Murro_code_prototyping_xml) of Amdocs built rustxmlproto, a tool inspired by Protocol Buffers that generates Rust structs, enums and traits from XML definitions, getters and setters included. [Atmaram Naik](https://www.conf42.com/Rustlang_2023_Atmaram_Naik_journey_programming_tester) of Sedin Technologies described himself as a lazy tester who wanted to automate the boring parts, prototyped in Java, and ended up writing Journey, a scripting language for test data, mock servers and load tests, in Rust.

[Peter Kehl](https://www.conf42.com/Rustlang_2023_Peter_Kehl_detaspace_shuttlers) compared two young hosting platforms for Rust web apps, Deta.Space and Shuttle.rs, by storage, memory limits, privacy and sharing. His verdict favoured Shuttle's attribute macros for ergonomics, with the caveat that both were moving fast.

## Correctness is a habit, not a crate

The lessons-learned track kept returning to tests. [Joe Skeen](https://www.conf42.com/Rustlang_2023_Joe_Skeen_love_unit_testing) of World-Class Engineers, after nearly 30 years of writing code, built his talk around a privacy doorknob: describe the use cases as sentences, and the tests write themselves into nested Rust test modules and macros.

[Prabhat](https://www.conf42.com/Rustlang_2023_Prabhat_handling_floating_point_challenges) closed with the oldest trap in computing. Floating point lies in at least eight ways, from rounding and cancellation to equality checks, and the Patriot missile failure in the Gulf War is the reminder that it matters. Rust does not make the maths exact, but its types and crates make the mistakes harder to write.

## Sponsors and what came next

Thanks to [unpack.tech](https://www.unpack.tech/), the newsletter partner, and the media partners including [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/) and [CodeCrafters](https://codecrafters.io/?r=2qF).

The series returned as [Conf42 Rustlang 2024](https://www.conf42.com/rustlang2024) on August 22, 2024. Somewhere in between, a few more C++ codebases presumably got rewritten in under a month.
