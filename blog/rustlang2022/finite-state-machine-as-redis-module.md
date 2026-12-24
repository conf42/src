# A finite state machine inside Redis, live-coded in Rust

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/rustlang2022/finite-state-machine-as-redis-module

In short: Brian Sam-Bodden (Redis) at Conf42 Rustlang 2022 on writing a Redis module in Rust with a custom data type, commands and hash event hooks

Redis lets you add your own data types and commands, and you no longer need C to do it. Brian Sam-Bodden, Developer Advocate at Redis, spends his Conf42 Rustlang 2022 session live-coding a Redis module in Rust from cargo new to a working finite state machine that manages the state field of ordinary Redis hashes.

It is a demo talk: one terminal, one editor, the whole module built step by step.

## Why would you write a Redis module in Rust?

Redis is a key-value database whose values can be strings, hashes, lists, sets, sorted sets, streams, geospatial indexes, HyperLogLogs and more. The modules API extends that with new data types and commands; Redis itself ships modules such as RedisJSON, RediSearch, RedisGraph, RedisTimeSeries, RedisAI, RedisGears and RedisBloom.

Until recently that API was for C programmers only. Redis has been building a Rust bridge for it, published as the redis-module crate, and the reason is safety. Sam-Bodden said at Conf42 Rustlang 2022: "Redis modules run in the same memory space as Redis." A leak or a bad pointer in your module is a problem for the whole server, so memory safety is a requirement, not a nicety.

## What gets built?

A toy job state machine with three states (sleeping, running, cleaning) and three events (run, clean, sleep). The definition is JSON: a name, the key prefix of the hashes it governs, the field that stores the state, the states and the events with their from and to states. The module exposes four commands:

- **FSM.CREATE** parses the JSON with serde and stores it as a custom Redis data type.
- **FSM.INFO** reads it back and serialises it to JSON.
- **FSM.ALLOWED** checks whether an event can apply to a given hash in its current state.
- **FSM.TRIGGER** applies the event and writes the new state into the hash.

Plus one implicit behaviour: when a new hash with a matching prefix is written, the module sets its state field to the initial state, which is the first state in the definition.

## The details you only learn by doing it

Before the module, he gives a quick Redis CLI tour on Redis 7.0.4: strings, colon-separated key namespaces, the NX and XX flags on SET, and hashes. Sam-Bodden said at Conf42 Rustlang 2022: "Hashes are kind of the workhorse of Redis." They are what most clients map objects to, which is why the state machine targets them.

The build itself is full of small, useful facts:

- The crate type must be cdylib so Redis can load it with the loadmodule flag; MODULE LIST confirms it is in.
- A custom data type name must be exactly nine characters, and types carry a version number so you can handle older encodings later.
- Each command is registered in the redis_module macro with its name, backing function, a write or readonly flag, and the first key, last key and key step. FSM.ALLOWED takes three arguments but only two of them are keys.
- Keys are opened through the context, writable for create and read-only for info, and he uses the guard crate to avoid nested lets around Redis results.
- The prefix-to-machine lookup lives in a plain Redis hash the module writes on create, so an incoming hash event can find its state machine with one HGET. Watching the server log, you see the module receive events for that mapping hash too, which is ignored because its prefix matches no machine.

The finale runs the whole loop: create the machine, write a job hash, see it start in sleeping, ask whether sleep is allowed (no) and run is allowed (yes), trigger run, and read the hash back in running.

## Who should watch

Rust developers who use Redis and have wondered what server-side logic would look like if it lived next to the data. It is an intro to the modules API by example, not a production guide; the state machine is deliberately a toy and the source is on his GitHub.

## Related Conf42 talks

- Abhishek Gupta on [Go and Redis](https://www.conf42.com/Golang_2023_Abhishek_Gupta_go_redis_better_together) at Conf42 Golang 2023.
- Karthik Reddy Beereddy on [self-healing streaming with Redis](https://www.conf42.com/Kube_Native_2025_Karthik_Reddy_Beereddy_streaming_redis_selfhealing) at Conf42 Kube Native 2025.
- Dmitry Kudryavtsev on [extending Node.js with Rust native modules](https://www.conf42.com/Rustlang_2022_Dmitry_Kudryavtsev_supercharge_nodejs), the same idea for a different host.

[Watch Brian Sam-Bodden's talk](https://www.conf42.com/Rustlang_2022_Brian_SamBodden_extending_redis)

[Watch the talk on YouTube](https://youtu.be/tAvLKsnNJVg).

## Watch the talk

[Extending Redis with Rust](https://www.conf42.com/Rustlang_2022_Brian_SamBodden_extending_redis) at Conf42 Rustlang 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
