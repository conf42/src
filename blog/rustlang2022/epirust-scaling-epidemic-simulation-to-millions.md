# EpiRust: shrinking a 10 GB grid on the way to 100 million agents

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/rustlang2022/epirust-scaling-epidemic-simulation-to-millions

In short: Jayanta Kshirsagar and Sapana Kale (Thoughtworks) at Conf42 Rustlang 2022 on scaling the EpiRust epidemic simulator with hash maps, Rayon and Kafka

Simulating every person in a city of 3.2 million, hour by hour for 45 days, starts with a grid that eats 5 to 10 GB of RAM. Jayanta Kshirsagar and Sapana Kale of Thoughtworks' Engineering for Research team tell the story at Conf42 Rustlang 2022 of how EpiRust, their open-source agent-based epidemic simulator, went from that grid to a hash map of a few hundred MB, then to parallel and distributed engines aimed at 100 million agents.

They keep it technical on purpose: the Covid-19 disease model is out of scope. This is a scientific computing case study.

## What is EpiRust simulating?

Agent-based modelling builds the society bottom-up. Every individual gets a home, maybe a workplace, a schedule and some characteristics; they commute, sit next to strangers on transport, meet colleagues and go home to their families, and each interaction is a chance for the disease to spread. Government interventions like lockdowns, masks and vaccination can be modelled too.

Stripped down, the engine is two loops: an outer loop over simulated hours, an inner loop asking every agent to perform its routine and updating infections, then bookkeeping and interventions at the end of each hour.

The scale grew in steps: 1,000 identical agents, then 10,000 with heterogeneity (age, essential workers), then Pune at 3.2 million, then Mumbai at 12 million with long commutes, with the 100 million agents of Maharashtra and multiple cities as the target. Kshirsagar said at Conf42 Rustlang 2022: "Scale and performance became the issue pretty quickly for us."

## Why is it so expensive?

The numbers from their slides: 45 days is 1,080 simulated hours. At 1,000 agents that is about 7 million behaviours to execute; at 1 million, about 7 billion; at 100 million, about 700 billion. The grid is also sparse, mostly empty cells, so memory matters as much as compute.

There is a subtler problem. The inner loop moves agents one after another, but real people move at the same time, so naive iteration makes the result depend on order. EpiRust uses double buffering: agents read neighbour positions from a read buffer and write their new position to a write buffer.

## How did memory drop from gigabytes to megabytes?

The first Pune implementation stored the grid as a 2D matrix, 5,660 by 5,660, which is 32,035,600 cells and 5 to 10 GB of RAM. Replacing it with a hash map from point to citizen made the number of entries equal the number of agents, kept lookups O(1), and brought memory down to a few hundred MB. They then benchmarked hashers, including hashbrown with AHash, FxHash and FNV, since the hash is never exposed outside the simulator and does not need to be cryptographic.

## How did throughput scale up and then out?

Because each agent's update reads only from the read buffer, the inner loop parallelises. Kale walks through two versions: a map-reduce that updates agents in parallel and writes them serially to avoid collisions, and Rayon parallel iterators over a DashMap, a concurrent map that handles both steps. On 5 million agents both roughly doubled the serial throughput, and on 64 cores they performed about the same.

Scaling up stops at the biggest machine you can get, and different cities can need different parameters anyway. So they split geography into engines, each with its own configuration, running in distributed mode. Commuters crossing between engines travel as messages over Kafka, and an orchestrator keeps the engines in step hour by hour, so someone leaving at hour 24 arrives on time.

The slides have the payoff: Mumbai as 24 engines of 0.5 million agents ran at a throughput of 0.57, while 100 engines of 100,000 agents (10 million in total) reached 3.03. Running 100 engines by hand is not an option, so EpiRust is containerised and runs as Kubernetes jobs packaged in a Helm chart, with Kafka in the cluster and the ELK stack, Prometheus and Grafana for logs, metrics and alerts.

## What did Rust bring?

Kale credits C-like performance with no runtime or garbage collector, memory safety without C and C++ debugging sessions, Cargo and the crate ecosystem (Rayon, Tokio), and concurrency that fails at compile time. Kale said at Conf42 Rustlang 2022: "With the fearless concurrency, we could easily go with the parallel implementation and most of the errors were coming at the compilation time."

## Who should watch

Anyone writing simulations or other compute-heavy scientific code, and Rust developers who want a real-world story of the hash map, Rayon, then distribution progression. The code is on GitHub under thoughtworks/epirust.

## Related Conf42 talks

- Felipe Zapata on [using Rust for numerical applications](https://www.conf42.com/Rustlang_2023_Felipe_Zapata_numerical_applications) at Conf42 Rustlang 2023.
- Reetha Vadakkekkara on [software performance optimisation and scaling](https://www.conf42.com/Rustlang_2024_Reetha_Vadakkekkara_software_optimization_scaling_performance) at Conf42 Rustlang 2024.
- Bogdan Sucaciu on [event-driven architectures with Apache Kafka](https://www.conf42.com/Enterprise_Software_2021_Bogdan_Sucaciu_event_driven_architectures_apache_kafka).

[Watch Jayanta Kshirsagar and Sapana Kale's talk](https://www.conf42.com/Rustlang_2022_Jayanta_Kshirsagar_Sapana_Kale_epirust_ultra_largescale_epidemic_simulator)

[Watch the talk on YouTube](https://youtu.be/LPqdiDEv6zQ).

## Watch the talk

[EpiRust - Building ultra large-scale epidemic simulator using Rust](https://www.conf42.com/Rustlang_2022_Jayanta_Kshirsagar_Sapana_Kale_epirust_ultra_largescale_epidemic_simulator) at Conf42 Rustlang 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
