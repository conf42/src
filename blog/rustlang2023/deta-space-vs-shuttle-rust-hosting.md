# Deta.Space or Shuttle.rs? Pick by storage, limits and who owns the app

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/rustlang2023/deta-space-vs-shuttle-rust-hosting

In short: Peter Kehl at Conf42 Rustlang 2023 on choosing between Deta.Space and Shuttle.rs for Rust web apps, by storage, memory limits, privacy and sharing

Two platforms that both run Rust web apps can still be wrong for each other's users. At Conf42 Rustlang 2023, [Peter Kehl](https://www.conf42.com/Rustlang_2023_Peter_Kehl_detaspace_shuttlers), a Rust software developer, compares Deta.Space and Shuttle.rs feature by feature, and his conclusion is that the choice comes down to storage, memory and threads, mixing in non-Rust components, and who is meant to own each running copy of the app.

He likes both. "Spoiler alert. I love them both," Peter Kehl said at Conf42 Rustlang 2023. He built four small apps to find out, two per platform, across three web frameworks (Axum, Actix Web and Warp): system info pages, an HTTP header dump and a small WebDAV file share. His slides note they were updated in mid-August 2023, and he warns that both platforms are works in progress, so treat the numbers below as a snapshot from then.

## What the code looks like on each

On Deta.Space you write a Spacefile, a short YAML file, read the `PORT` environment variable and serve. No platform crates are needed, so your code stays portable. Rust support was new at the time, and builds against the default glibc target sometimes failed, so his advice was to build for the MUSL target, which is statically linked and doesn't use glibc.

Shuttle.rs goes the other way. There's no mandatory config file (a `Shuttle.toml` only holds an optional app name). Integration happens through Shuttle's own crates, such as `shuttle-axum` or `shuttle-actix-web` plus `shuttle-runtime`, and a `#[shuttle_runtime::main]` attribute on the function that serves your app. The default path is well documented and works out of the box. The catch is anything non-default, such as custom headers or MIME types: the framework tutorials won't tell you how to wire it through Shuttle's types.

## What they share

Both deploy to Linux containers you can develop for locally on Linux, macOS or Windows. Neither gives you sudo or Docker-level customisation, and "Neither of the platforms shows IP addresses coming from the client." So rate limiting or geo-IP logic needs a proxy that injects the client IP in a header, such as Cloudflare. Both have helpful Discord communities.

## Where Deta.Space wins

- **Private apps.** An app can be visible only to its owner, and you can deploy unpublished test versions of a public one.
- **Mesh design.** An app can have up to five micros (computes), each with its own limits and language, some of them private. That makes it easy to put an access-control proxy in front of a third-party app.
- **Personal copies.** Users can clone a published app into their own isolated instance without developer skills, and a marketplace lists shared apps.
- **Scheduled actions** with one-minute granularity, and no restrictions on Rust version or channel.

The trade-offs: storage is only Deta's own NoSQL Deta.Base and file storage Deta.Store APIs, which tie your code to the platform, there's no Postgres or MySQL without a connection pool manager, and no background tasks, Discord bots or WebSockets.

## Where Shuttle.rs wins

- **Rust first.** It's Rust only, with tutorials on middleware, security and cryptography.
- **Long-running work.** Background tasks, Discord bots and WebSockets are fine.
- **Richer storage.** Postgres (shared or dedicated), MySQL and MariaDB as dedicated instances, Turso via a dedicated crate, MongoDB, and the Shuttle Persist key-value store.

The trade-offs: crates and the Rust version are pinned (1.70 at the time), and the procedural macros pull in roughly 300 to 600 dependencies, so the first local build is slow. There's no `/tmp`, only `/dev/shm`. Sharing an app means publishing the source for others to deploy themselves. On pricing he only notes that the planned limits weren't enforced yet.

## The numbers that might decide it

From his comparison tables: Deta.Space allowed 250 MB of RAM per micro per execution and a 20-second timeout, against usually up to 6 GB per container on Shuttle. Shuttle allowed 4 threads per project versus 1,024 per micro on Deta.Space. Deta.Space capped HTTP payloads at 5.5 MB. Shuttle's free tier had 10 GB of storage.

## Who should watch

Rust developers picking a place to host a side project or small service, and anyone who wants a model for comparing platforms by design rather than by marketing page. Expect a careful feature comparison, not a demo.

## Related Conf42 talks

- Roman Boiko on [Rust for serverless workloads](https://www.conf42.com/Rustlang_2023_Roman_Boiko_serverless_workloads), also at Conf42 Rustlang 2023.
- Luciano Mammino on [writing Lambdas in Rust](https://www.conf42.com/Cloud_Native_2023_Luciano_Mammino_lambdas_rust) at Conf42 Cloud Native 2023.
- Luca Bianchi on [blazing fast serverless](https://www.conf42.com/Rustlang_2022_Luca_Bianchi_blazing_fast_serverless) at Conf42 Rustlang 2022.

[Watch Peter Kehl's talk](https://www.conf42.com/Rustlang_2023_Peter_Kehl_detaspace_shuttlers)

[Watch the talk on YouTube](https://youtu.be/2CCPeb71KUY).

## Watch the talk

[Deta.Space and Shuttle.rs](https://www.conf42.com/Rustlang_2023_Peter_Kehl_detaspace_shuttlers) at Conf42 Rustlang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
