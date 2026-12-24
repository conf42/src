# A reactive app with a JDBC call at the bottom is a blocking app

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/enterprise2021/r2dbc-reactive-all-the-way-down

In short: Rob Hedgpeth (MariaDB) at Conf42 Enterprise Software 2021 on R2DBC, the spec that makes relational database access non-blocking with back pressure

You can wire up a beautifully reactive service with Project Reactor or RxJava, and the moment it calls a JDBC driver the whole thing waits on a socket like it's 1997. That is the argument Rob Hedgpeth, Director of Developer Relations at MariaDB, makes at Conf42 Enterprise Software 2021: reactive only pays off top to bottom, and R2DBC (Reactive Relational Database Connectivity) is the spec that finally takes the database layer along for the ride.

It's a well-paced intro. The first half rebuilds reactive programming from the ground up, the second half walks through the R2DBC service provider interface and a Spring Data R2DBC demo against MariaDB in Docker.

## Why is adding more threads not good enough?

Rob starts with the familiar picture: a server thread sends a query and then sits there. Request two arrives, so you spin up thread two, then thread three, and by request 100 you are paying for all that thread context in memory, and throughput drops with it. The reactive version throws the work over the fence to the database and moves on to the next request, handling the result when it shows up.

He is careful to frame this as efficiency, not raw speed: you are not necessarily chasing performance, you are trying to get more out of the hardware you already have.

## Back pressure is the subscriber holding the hose

The core idea he builds up to is back pressure. A publisher streaming data at a subscriber will eventually bury it, and the backlog grows. With non-blocking back pressure, the subscriber tells the publisher how much it can handle, and the publisher sends that much when it's ready.

Rather than every shop inventing its own version, engineers from Netflix, Pivotal and Lightbend wrote the Reactive Streams specification in 2013: a small set of interfaces (publisher, subscriber, subscription) with request and cancel on one side and next, error and complete on the other. Libraries like RxJava and Project Reactor implement it.

The catch is the bottom of the stack. "if one part of an application or a solution is blocked, then if you think about it, it's all really blocked," Rob Hedgpeth said at Conf42 Enterprise Software 2021. JDBC dates from 1997 and is blocking by design, so a reactive app built on it isn't reactive at all.

## What R2DBC actually specifies

R2DBC is, like Reactive Streams, a specification rather than a library, and Rob lists its design goals: open, fully non-blocking, built directly on Reactive Streams, and small. That last one is a lesson learned from JDBC, which he calls opinionated: drivers end up writing their own parameter binding and URL parsing. In R2DBC the SPI parses the connection URL for every driver, and its interfaces come in two levels of compliance, fully and partially supported, so vendors have room for database-specific features.

The interfaces will look familiar: ConnectionFactory, Connection, Statement, Result, Row. The difference is that create, begin transaction, commit, close and execute all return a Publisher you subscribe to instead of a value you wait for. Drivers exist for MariaDB, MySQL, PostgreSQL, Microsoft SQL Server, H2 and Cloud Spanner, among others, and higher-level clients such as Spring Data R2DBC sit on top.

## The demo, including the bit that didn't work

The Spring Data R2DBC demo is a single-file app talking to a MariaDB container: a Lombok-annotated Task class mapped to a task table, a repository built on ReactiveCrudRepository, and save and list methods returning Mono and Flux. "Flux returns zero to many objects, mono returns zero to one," as Rob put it.

The live save fell over on stage, so he switched to a pre-built copy of the app, which is the most honest moment of any demo. That copy shows the part worth seeing: a custom subscriber that requests two tasks at a time and only asks for more once both have arrived. With five rows in the table, it gets two, two, then one, and completes. Back pressure, in about a dozen lines.

He closes by noting R2DBC had joined the Reactive Foundation and was heading for its 1.0 release in 2021, and mentions his book, R2DBC Revealed.

## Who should watch

Java developers already sold on Reactor or RxJava who still have a blocking JDBC call somewhere in the request path. If you know Reactive Streams cold, skip to the SPI walkthrough in the second half.

## Related Conf42 talks

- Nicolas Frankel on [moving from imperative to reactive](https://www.conf42.com/Enterprise_Software_2021_Nicolas_Frankel_imperative_reactive), from the same event.
- Alejandro Duarte on [MariaDB as a fork of MySQL](https://www.conf42.com/DevOps_2024_Alejandro_Duarte_mariadb_fork_mysql) at Conf42 DevOps 2024.
- Ranjan Mohan and Silvia Siu Luo on [JVM performance issues](https://www.conf42.com/Enterprise_Software_2021_Ranjan_Mohan_Silvia_Siu_Luo_jvm_perfomance_issues).

[Watch Rob Hedgpeth's talk](https://www.conf42.com/Enterprise_Software_2021_Rob_Hedgpeth_relational_databases_r2dbc)

[Watch the talk on YouTube](https://youtu.be/MF7UItjxDWA).

## Watch the talk

[Getting Reactive with Relational Databases and R2DBC](https://www.conf42.com/Enterprise_Software_2021_Rob_Hedgpeth_relational_databases_r2dbc) at Conf42 Enterprise Software 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
