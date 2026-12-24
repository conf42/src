# The best SDK is the one you stop owning

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/python2024/best-sdk-is-the-one-you-dont-own

In short: Adam Furmanek (Metis) at Conf42 Python 2024 on three SDK rewrites and why handing instrumentation to OpenTelemetry beat per-stack libraries

Every SDK starts as a small library and ends as a support contract with every ORM release on the planet. At Conf42 Python 2024, Adam Furmanek, Head of Engineering at Metis, walked through three generations of the Metis SDK and the lesson they paid for: the less code you own, the less breaks on you. His summary, as Adam Furmanek said at Conf42 Python 2024: "the best thingy is the thingy that you don't own."

## What the SDK had to do

Metis does database observability aimed at developers, before production. The pitch: your query was fast locally because the table had 100 rows, but it scans the whole table, and in production that hurts. To say that, Metis needs three things per request: which REST endpoint was called, which SQL ran while handling it (with parameters), and the execution plan, which it fetches itself with `EXPLAIN`. Alert the developer before commit, or at the latest in CI/CD.

The tenets for the SDK were strict: easy to use, a one-time integration for the whole team, ideally no code changes, and ideally zero dependencies.

## Version one: an SDK per tech stack

Python with FastAPI and SQLAlchemy is one stack. JavaScript with the pg driver and Sequelize is another. Java with JDBC, Spring and Hibernate is a third. The first approach shipped a library for each, hooking into the web framework and the ORM, enabled with `pip install` plus one line at the entry point.

Users liked it. Maintaining it was another story. Flask instead of FastAPI is a new stack. A different SQLAlchemy version is a new stack. A different driver under SQLAlchemy is a new stack. Almost nothing beyond the code that sends data to Metis could be reused, even JSON encoding differed between libraries and Python versions, and some ORMs ran the REST handler and the query on different threads with no shared identifier to correlate them.

## Version two: read it from the database

The second design stamped each SQL query with the trace id in a comment, and a Metis collector container read the database logs, matched the stamps and pulled the plans. Less ORM integration, new problems:

- The database had to be reconfigured to log execution plans for every query, which is hard on ephemeral databases spun up with Testcontainers and often needs a restart.
- All those logs cost money to store and process.
- Some ORMs refuse comments, comments can break monitoring integrations, and one ORM call can fan out into several SQL statements of which only one gets stamped.

## Version three: move the ownership

The current approach drops the SDK. Applications use OpenTelemetry auto-instrumentation, switched on from outside the process with environment variables, and send traces to a local Metis collector, which extracts the SQL, runs `EXPLAIN` and forwards the result. No application code changes in Python, JavaScript, Java or .NET (C++ and Go still need manual setup), no database changes, and when a new ORM version breaks its instrumentation, fixing it is the ORM authors' job. Metis maintains only the collector.

It is not perfect: not every library supports auto-instrumentation, some emit `$1` placeholders instead of parameter values, so Metis has to parse logs to rebuild the query, and correlating REST with SQL is still not always possible.

## The cross-language lessons

The second half is advice for anyone shipping one SDK in several languages:

- **Keep the feature set primitive.** Generics, macros, prototypes versus classes and `eval` do not port. Uniform functionality and one set of docs mean giving up language-specific tricks.
- **Prefer gRPC over hand-rolled JSON** when every target language has it: one schema definition, generated code, fewer encoding surprises. Prefer open standards over a proprietary protocol you will own forever, even if you have to squeeze your structures into them.
- **Treat all the SDKs as one SDK.** One shared test set across languages, every change tested in every language, a bug found in Python hunted in the JavaScript and Java versions too, isolated environments with Docker, Testcontainers or Nix, a monorepo with tooling such as Lerna, and explicit, minimal dependencies.
- **Appoint a language champion.** Nobody knows every ecosystem, so each language gets one person who tracks ORM, driver and build-system changes and reports in weekly meetings.

## Who should watch

Anyone maintaining a client library in more than one language, or about to start one. The Python content is the context, not the subject; the lessons apply to any SDK team. It is a case study told from experience, without code on screen.

## Related Conf42 talks

- Adam Furmanek on [database guardrails](https://www.conf42.com/JavaScript_2023_Adam_Furmanek_database_guardrails) at Conf42 JavaScript 2023.
- Bruno Ferreira on [the OpenTelemetry Collector](https://www.conf42.com/DevOps_2024_Bruno_Ferreira_observability_opentelemetry_collector) at Conf42 DevOps 2024.
- DeveloperSteve Coochin on [building, deploying and observing SDKs](https://www.conf42.com/DevOps_2023_DeveloperSteve_Coochin_building__deploying_observing_sdks_aas) at Conf42 DevOps 2023.

[Watch Adam Furmanek's talk](https://www.conf42.com/Python_2024_Adam_Furmanek_lessons_learned_maintaining_sdk_in_python)

[Watch the talk on YouTube](https://youtu.be/PLgKAeRkawI).

## Watch the talk

[Lessons Learned From Maintaining SDK in Python for Three Years](https://www.conf42.com/Python_2024_Adam_Furmanek_lessons_learned_maintaining_sdk_in_python) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
