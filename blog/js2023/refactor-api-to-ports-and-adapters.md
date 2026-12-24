# Untangling a messy Next.js API with four boring patterns

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/refactor-api-to-ports-and-adapters

In short: Gil Zilberfeld (TestinGil) at Conf42 JavaScript 2023 on refactoring a tangled API into validators, repositories, adapters and factories to make it testable

The API that's impossible to test usually isn't wrong, just knotted: validation in the route, database calls in the domain object, a Kafka producer opened inside a method called `inviteParticipants`. At Conf42 JavaScript 2023, Gil Zilberfeld, CEO and CTO of TestinGil and author of Everyday Unit Testing, took exactly that kind of TypeScript endpoint and refactored it step by step into ports and adapters, without changing what it does, until each piece could be tested on its own.

It is a live-coding talk built around one endpoint, and the patterns are old friends.

## What's the goal of refactoring here?

His goal is the same in every codebase: code that works, over and over again, through every new feature and bug fix. That needs two properties. Easy to change, which means cohesion (code dealing with the same thing lives together) and separation of concerns (code dealing with different things doesn't). And easy to test, which means fewer dependencies and loosely coupled interfaces and events. The more setup a test needs, the more likely nobody writes it.

## The mess

The demo is a meeting scheduler: a Next.js app router API with a single `POST /meetings/schedule` taking emails, a date and time, a topic and a room. Mongoose talks to MongoDB, KafkaJS sends invitations. The route parses and validates the request, the calendar creates a meeting, the meeting saves itself through Mongoose, then opens a Kafka producer, changes each invitee's status and sends the messages.

The function returns nothing useful, so to check whether a meeting was scheduled you have to query the database or call another API. Every test means starting the server, the database and Kafka: a full end-to-end test for every scenario.

## Step by step, without changing behaviour

Each step just moves code; the functionality stays identical.

1. **Organise.** Split enums and interfaces from objects.
2. **Draw the domain boundary.** Borrowing from domain-driven design, entities (calendar, meeting, invitee) go inside; Mongoose schemas and the Kafka message shape move to a data file on the boundary. The code is still coupled to the database, just tidier.
3. **Pull out validation.** The route held the rules for a valid meeting: it has a topic, at least one invitee and a date in the future. Moved into a `MeetingValidator` class, it has no dependencies and is fully unit-testable. He frames it as DDD's anti-corruption layer: don't let bad data create invalid entities, or your logic grows code for every invalid case.
4. **Add a repository.** A `MeetingRepository` with `addMeeting` and `updateMeeting` takes over the Mongoose calls. An ORM speaks schemas, your app speaks meetings, and "Cleaner code speaks one language," Gil Zilberfeld said at Conf42 JavaScript 2023. Swapping MongoDB for something else no longer touches the meeting.
5. **Add an adapter for Kafka.** Broker config, connection, producer and message creation move into a Kafka adapter behind an invite-sender interface. The meeting now just loops over invitees and calls the sender.
6. **Introduce factories.** The meeting still creates its own repository and adapter, which is coupling. A factories file fixes that.

## Ports and adapters in practice

Steps four to six apply Alistair Cockburn's ports and adapters idea: keep application logic in the middle and talk to the UI, databases and queues through interfaces. The HTTP API is one of those interfaces too; as long as the contract holds, either side can change. The repository is one kind of adapter.

## Three ways to write a factory

The factories file shows three variations. A calendar factory with a private instance, the classic version, useful when you want to validate creation. A meeting repository factory with a public instance, so a test can swap in a mock repository or one backed by a JSON file. ("Is it risky? Yes, but yeah, Javascript is risky," he notes.) And an invite sender factory that creates the default Kafka adapter unless something was set from the outside first.

Tests can now set the factories up before creating a meeting. He prefers this, or a service locator, over passing everything as parameters, where something at the top of the tree has to build everything for the code below.

## What did it buy?

Nothing new was written, only wrappers with good names and moved code. But now you know where the next feature goes: validation rules into the validator, a new database into repositories, RabbitMQ instead of Kafka into an adapter, and the application logic, the part that carries the value, stays untouched. The validation cases that previously needed the whole stack become unit tests, so you need one end-to-end scheduling scenario instead of ten.

His homework: learn a handful of patterns, read up on domain-driven design (bounded contexts, entities, what goes in and out), and refactor in small steps, mostly by hand, since JavaScript tooling offers less automated refactoring than some languages.

## Who should watch

Node.js and TypeScript developers whose API handlers have grown into everything-functions, and teams who only have end-to-end tests because nothing smaller is possible.

## Related Conf42 talks

- Luca Mezzalira on [hexagonal architecture for serverless](https://www.conf42.com/JavaScript_2021_Luca_Mezzalira_hexagonal_architecture_serverless) at Conf42 JavaScript 2021.
- Gil Zilberfeld on [TDD with legacy code](https://www.conf42.com/Python_2022_Gil_Zilberfeld_TDD_legacy_code) at Conf42 Python 2022.
- Chris Ng on [LinkedIn's road to zero lint failures](https://www.conf42.com/JavaScript_2023_Chris_Ng_zero_lint_failures_tackling_codequality_challenges) at the same event.

[Watch Gil Zilberfeld's talk](https://www.conf42.com/JavaScript_2023_Gil_Zilberfeld_apis_refactoring_patterns)

[Watch the talk on YouTube](https://youtu.be/p-Tsw_QhXtg).

## Watch the talk

[APIs - Refactoring to Patterns](https://www.conf42.com/JavaScript_2023_Gil_Zilberfeld_apis_refactoring_patterns) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
