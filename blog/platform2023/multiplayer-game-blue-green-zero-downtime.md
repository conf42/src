# Blue-green deploys for a mobile game stuck in app store review

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/platform2023/multiplayer-game-blue-green-zero-downtime

In short: Dmitrii Ivashchenko (MY.GAMES) at Conf42 Platform Engineering 2023 on CI/CD, a Vert.x game backend and zero-downtime alpha/beta server switches

When the client update you need takes days to clear app store review, the server has to carry the fix. At Conf42 Platform Engineering 2023, Dmitrii Ivashchenko, Lead Unity Developer at MY.GAMES, walks through the three pillars behind a high-load mobile multiplayer game: CI/CD for a large team, a backend built to scale out, and a blue-green deployment scheme where QA flips servers from a game tool.

It is a practitioner's tour of a real stack, with the trade-offs left in.

## How do you keep a big game team shipping?

The CI/CD principles are on one slide: containers for reproducible CI and staging, an emulator farm for testing, test and production servers deployable at the click of a button, as many checks as possible at the merge request stage, and infrastructure as code throughout.

They run both TeamCity (configuration in Kotlin DSL) and GitLab CI (YAML, handy for checks after a push). Autobuilds on the develop and stable branches validate and build server configs, build the server and clients for PC, Android and iOS, launch a server and upload clients to App Center, so a fresh client-server pair with the latest changes appears every one or two hours. On-demand servers give each TeamCity user an isolated, named VM for experiments, deleted automatically twice a week, on Thursday and Saturday nights.

Quality gates sit on both sides of the push. A Unity validation system checks assets and configs for problems such as broken links, with critical validators enforced in builds and merge request pipelines. Client git hooks (installed and auto-updated by a small binary) check commit messages and files; server hooks protect branches, require a rebase before push, validate branch names and enforce commit message formats with regular expressions.

## What runs behind the game?

The backend is Eclipse Vert.x for messaging and clustered runtime storage, Hazelcast as the in-memory data grid underneath it, Apache Kafka as the log broker, PostgreSQL for persistent data and Ansible for configuration. An account server handles authentication and knows every game server. Each game server is a cluster of nodes whose components (front-end TCP gateway, dispatcher, scheduler, DB operation executor, resource system, log system, game mechanics) talk over a common event bus. Gametool ETL moves logs from Kafka into its own database; Gametool Web is the admin console. Services cover PvP, leaderboards, friends, replays, mail, chat, matchmaking, clans and push notifications, with Photon Cloud for real-time multiplayer.

Dmitrii is candid about Vert.x. It supports many languages on a reactor pattern, but code gets complicated when your language isn't fully supported. Quasar was the alternative, but it wasn't actively maintained when they started in 2017. Testing surfaced a lock queuing issue in Vert.x that they reported and the developers fixed. Prometheus and Grafana helped tune the configuration. The current hardware comfortably supports 150,000 concurrent users. When CPU runs out, add servers; PostgreSQL is the likely first bottleneck, eased by deferred synchronisation through Hazelcast.

## Why go blue-green?

Two reasons. Downtime is expensive, as Dmitrii said at Conf42 Platform Engineering 2023: "Even a minute of downtime can have significant financial implications for us". And store review means several server versions must run at once.

The mechanics use a client, two servers named alpha and beta, and the account server, which only stores each server's address and status. Alpha is live, beta stopped. To switch, beta goes live, alpha is marked stopped and broadcasts a reconnect, and clients ask the account server again and land on beta. Players shouldn't notice.

Two refinements followed. A staging status lets QA test the new server first; ordinary players can reach it only by naming it in their login request. And a client mid-battle can ignore the reconnect and finish on the old server.

## How do versions fit in?

They refused to maintain both forward and backward protocol compatibility. The rule: "Client of version X will only connect to server of the same version X". Server changes within a version are fine if the protocol doesn't change. For a 2.0 release, beta goes live after QA as a soft update for a slice of players; fixes go out by moving players with the same blue-green process to a third server, gamma; 1.0 players stay on alpha until a hard update blocks old clients and prompts an upgrade.

The account server keeps its state in its own database, so its instances are stateless, and QA specialists run the whole process from the game tool. The bonus Dmitrii highlights: sometimes a small change to server responses can persuade a buggy client to behave, buying time until the store approves the fix.

## Who should watch

Game backend engineers, and anyone shipping to clients they don't control, such as mobile apps, TVs or embedded devices. The version-pinning rule alone is worth the half hour.

## Related Conf42 talks

- Egor Kolovertnykh on [an in-house real-time telemetry platform for games](https://www.conf42.com/Platform_Engineering_2026_Egor_Kolovertnykh_telemetry_game_conversion) at Conf42 Platform Engineering 2026.
- Alexandr Kolobov on [high-load systems in social network development](https://www.conf42.com/Platform_Engineering_2024_Alexandr_Kolobov_highload_systems_development) at Conf42 Platform Engineering 2024.
- Oresztesz Margaritisz on [aspects of microservice interactions](https://www.conf42.com/Platform_Engineering_2023_Oresztesz_Margaritisz_aspects_of_microservice_interactions) at the same event.

[Watch Dmitrii Ivashchenko's talk](https://www.conf42.com/Platform_Engineering_2023_Dmitrii_Ivashchenko_building_a_scalable_ecosystem_for_highloaded_multiplay)

[Watch the talk on YouTube](https://youtu.be/GHmDqJxT03k).

## Watch the talk

[Building a scalable ecosystem for high-loaded multiplayer game](https://www.conf42.com/Platform_Engineering_2023_Dmitrii_Ivashchenko_building_a_scalable_ecosystem_for_highloaded_multiplay) at Conf42 Platform Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
