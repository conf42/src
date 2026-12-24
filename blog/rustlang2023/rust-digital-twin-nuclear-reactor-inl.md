# Rust got into a nuclear lab through the data pipeline, not the reactor

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/rustlang2023/rust-digital-twin-nuclear-reactor-inl

In short: John Darrington (Idaho National Laboratory) at Conf42 Rustlang 2023 on getting Rust into a risk-averse nuclear lab and a reactor digital twin in under 6 months

The nuclear industry is about as hostile to new programming languages as an industry can be, and Rust got in anyway. At Conf42 Rustlang 2023, [John Darrington](https://www.conf42.com/Rustlang_2023_John_Darrington_nuclear_rust), Lead Digital Systems Architect at Idaho National Laboratory (INL), tells how his digital engineering department introduced Rust, starting with a data loader, and ended up shipping a working digital twin of the AGN-201 research reactor in less than six months.

## Why is change so slow in nuclear?

He opens with Fukushima Daiichi in 2011: a 15-metre tsunami cut the power supply to three reactors, all three cores largely melted within three days, and cold shutdown took until December. His point is that every industry has accidents and the good ones learn from them, and software, which runs through all the other industries, should too.

Then he describes the culture he works in: risk averse, slow to change, run by committees, with fixed ways of doing things and ancient protocols. The same microcontroller has been used for 20 years and nothing has happened, so it must be safe. His reply is the best line of the talk: "if something's worked for 20 years, that doesn't necessarily mean it's better. It just means it's worked for 20 years," John Darrington said at Conf42 Rustlang 2023.

## The case for a new language, as written in 2022

He shows his original 2022 pitch slides unedited, which is a nice touch. The department ran a lot of Node.js and Python. Node is single-threaded, good for async I/O but wrong for heavy computation. Python needs a runtime that doesn't fit microcontrollers or lightweight data acquisition systems, and it is permissive enough that code from data scientists, who mainly want something that works, easily ships with bugs. C++ tooling was hard to learn. And because the goal was a digital twin that could eventually feed back into and control a physical reactor, the language had to be safe and performant.

The memory safety numbers did the rest. Citing Okta: roughly 70% of CVEs at Microsoft are memory safety issues, two-thirds of Linux kernel vulnerabilities, 70% of Chrome security bugs, and more than 80% of exploited zero-days found in the wild. That was the stick. Getting rid of a whole class of bugs was the carrot.

## What they built first

Rust arrived three months after those discussions, in DeepLynx, INL's open source, ontology-driven data lake, which was originally pure Node.js. The first piece was a fast PostgreSQL loader for tabular and time series data into a TimescaleDB-backed cluster, patterned after TimescaleDB's own concurrent loader and shipped as a native Node module, so no separate service. Since then Rust has picked up the new time series and tabular data model with Delta Lake integration, a RedisGraph fast loader, and an experiment with llama-rs for LLM integration.

Two more tools: Serval, a WebSocket multiplayer game server for AR/VR digital twin sessions and the DeepLynx 3D viewer, and the DeepLynx Loader, a Python and C# module, written in Rust, that caches data from the lake into DuckDB, so data scientists can query with SQL without hammering the lake. It now sits in many of INL's ML and AI pipelines.

## The reactor

The AGN-201 is a five-watt research reactor at Idaho State University in Pocatello. INL built its digital twin around DeepLynx and a lot of Rust. A Rust file watcher and data acquisition tool ran on a very small machine next to the reactor and pushed readings to the data lake. Jupyter notebooks, run through Papermill, did anomaly detection on the data via the DeepLynx Loader. The same loader, as a C# module, fed an AR view on a Microsoft HoloLens. Regulations stopped them short of closing the feedback loop into the reactor, but he says they got everything up to that point.

The results he claims: launched in under six months, though DeepLynx already existed, with speed and accuracy of data maintained and no code written five times in five languages. He's honest that this excludes ramp-up time, and his experience is that "people pick up rust fairly quickly when they are motivated and they have a problem to solve."

## Lessons for anyone selling Rust internally

Find what drives the people making the big decisions and use it. Have a game plan with room to experiment. Prototype early and often, and give people real problems rather than expecting them to learn Rust over a weekend. He doesn't hide the rough spots either: async, some libraries, the trait system and proc macros.

## Who should watch

Engineers trying to bring Rust into conservative, regulated organisations, and data teams wondering where Rust fits next to Python and Node.

## Related Conf42 talks

- Jayanta Kshirsagar and Sapana Kale on [EpiRust, an ultra-large-scale epidemic simulator](https://www.conf42.com/Rustlang_2022_Jayanta_Kshirsagar_Sapana_Kale_epirust_ultra_largescale_epidemic_simulator) at Conf42 Rustlang 2022.
- Yashwanth Singh M on [secure boot in Rust](https://www.conf42.com/Rustlang_2023_Yashwanth_Singh_M_sbb_secure_building_blocks), also at Conf42 Rustlang 2023.
- Moshe Zadka on [PyO3 and Rust](https://www.conf42.com/Python_2023_Moshe_Zadka_pyo3_rust) at Conf42 Python 2023.

[Watch John Darrington's talk](https://www.conf42.com/Rustlang_2023_John_Darrington_nuclear_rust)

[Watch the talk on YouTube](https://youtu.be/LekPIu5h3QM).

## Watch the talk

[Nuclear Rust](https://www.conf42.com/Rustlang_2023_John_Darrington_nuclear_rust) at Conf42 Rustlang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
