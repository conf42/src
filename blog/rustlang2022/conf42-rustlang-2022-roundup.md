# Conf42 Rustlang 2022: Rust where the milliseconds and bytes are counted

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/rustlang2022/conf42-rustlang-2022-roundup

In short: The Conf42 Rustlang 2022 roundup - eight talks on Rust in Lambda, Node.js, Redis, blockchains, video rendering, epidemic simulation and an overengineered blog.

[Conf42 Rustlang 2022](https://www.conf42.com/rustlang2022) went out on September 1, 2022 with eight talks, and almost none of them were about Rust for its own sake. They were about a place where something else was too slow, too big or too fragile, and Rust was the tool that fixed it: a Lambda cold start, a Node.js hot path, a smart contract that has to fit in under a kilobyte, a simulation of a city of 12 million people. Speakers came from AWS, Redis, Thoughtworks, Tailscale, Forter, Neosperience, Elrond and Lightsource.

All eight are on the [event page](https://www.conf42.com/rustlang2022) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrAYBF_TzQT7_3rXOI0gggNr).

## How do you write Rust your team can read?

[Tim McNamara](https://www.conf42.com/Rustlang_2022_Tim_McNamara_maximum_benefit_zerocost_abstractions) of AWS set the tone with the least flashy and most useful talk of the day: how to get the most from zero-cost abstractions without making the code a puzzle. "Programming is a team sport, and writing software is easier than reading software," Tim McNamara said at Conf42 Rustlang 2022. His advice follows from that line: stick to the conventions of the ecosystem, implement the standard traits wherever you can, and let Clippy and rustfmt (wired into a pre-commit hook if you like pain prevention) hold the team to it.

## Is Rust worth it on the serverless and Node.js hot path?

Two talks brought numbers. [Luca Bianchi](https://www.conf42.com/Rustlang_2022_Luca_Bianchi_blazing_fast_serverless), CTO of Neosperience and an AWS Hero, built Rust functions on AWS Lambda with the SAM tooling and compared them with Node.js. In the worst case Rust was about twice as fast; in the best case more than 1000% faster, four milliseconds against 60, and Node.js cold starts in his measurements could approach a full second. Since cold starts depend so much on the language runtime, that's the difference between a function you notice and one you don't.

[Dmitry Kudryavtsev](https://www.conf42.com/Rustlang_2022_Dmitry_Kudryavtsev_supercharge_nodejs) of Forter showed the two ways to bring Rust into a Node.js service: Neon, the glue layer for native modules, and WebAssembly compiled from Rust. In his benchmark native Rust came out around 60% faster than the JavaScript solution, with the WebAssembly build slower than native but still ahead of plain JavaScript. His closing advice was the sensible one: always run your own benchmarks against real cases.

## Rust inside someone else's runtime

[Brian Sam-Bodden](https://www.conf42.com/Rustlang_2022_Brian_SamBodden_extending_redis), developer advocate at Redis, toured Redis data types and then extended the database itself. Using the Rust crate that wraps the Redis modules API, he live-built Redis FSM, a finite state machine module that stores its definition as a custom binary type and guards state transitions on Redis hashes through new commands.

[Andrei Marinica](https://www.conf42.com/Rustlang_2022_Andrei_Marinica_blockchain_environment) of Elrond went further down. Elrond compiles smart contracts to WebAssembly and runs them on Wasmer inside its Arwen VM, where bytecode size is the constraint that rules everything; some of their contracts are 800 to 900 bytes. The trick is to keep big-number arithmetic and crypto in the VM and have the contract pass integer handles around. "The smart contract is like the recipe," Andrei Marinica said at Conf42 Rustlang 2022; the VM does the cooking. The rest of the talk covered the trait-based framework and metaprogramming that make those contracts testable, modular and able to call each other.

## Can Rust simulate a city?

[Jayanta Kshirsagar](https://www.conf42.com/Rustlang_2022_Jayanta_Kshirsagar_Sapana_Kale_epirust_ultra_largescale_epidemic_simulator) and Sapana Kale of Thoughtworks presented EpiRust, an open source, agent-based epidemic simulator in which every virtual citizen commutes, works and goes home, and every interaction can spread disease. The talk is purely technical: how the number of agent behaviours explodes with population, why they represented the grid as a hash map, and how distribution paid off for Mumbai's 12 million people: going from 24 engines of half a million citizens each to 100 smaller engines gave six times the throughput. The next target was 100 million agents, enough to model the whole state of Maharashtra.

## Video frames and a blog that isn't static

[Dmitriy Kovalenko](https://www.conf42.com/Rustlang_2022_Dmitriy_Kovalenko_programmatic_videos) of Lightsource argued that Rust is the right language for video because video is mostly a memory problem. His pipeline describes a video as SVG frames, renders them with a GPU renderer written from scratch, and sends them to an encoder through libav, the library at the heart of FFmpeg, with a WebAssembly bridge driving a browser editor at 60 FPS.

[Xe Iaso](https://www.conf42.com/Rustlang_2022_Xe_Iaso_blog_hilariously_overengineered) of Tailscale closed with the most entertaining title of the event. The blog compiles its HTML templates into Rust code, keeps everything in RAM, renders any feed format from memory and farms out state to a separate service, so it can move between servers freely. Visitors keep mistaking it for a static site, which is the point: dynamic web apps can be very fast when built to purpose. Nix fans get a bonus, since the same blog is a popular resource for learning Nix and NixOS.

## Thanks to the partners

The event ran with media partners [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/), [bpb online](https://bpbonline.com/), [Infosec Conferences](https://infosec-conferences.com), [80 Level](https://80.lv), [Dev It Jobs](https://devitjobs.uk/), [Forte Group](https://fortegrp.com/) and [AWS](https://aws.amazon.com/).

The series returned as [Conf42 Rustlang 2023](https://www.conf42.com/rustlang2023) and has run every year since. The borrow checker has not softened.
