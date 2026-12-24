# Ent is an ORM for Go that thinks in graphs, and it starts in four commands

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/ent-orm-for-go-quick-start

In short: Dmitry Vinnik (Facebook) at Conf42 Golang 2021 on Ent, the open source ORM for Go, from go get to your first generated schema and query

If your Go service talks to a database and you are still hand-writing the glue between structs and tables, Ent wants a word. At Conf42 Golang 2021, Dmitry Vinnik, Developer Advocate on the open source team at Facebook, gave a short, fast introduction to [Ent](https://www.conf42.com/Golang_2021_Dmitry_Vinnik_ent_making_data_easy), the entity framework Facebook open sourced for Go: a graph-flavoured ORM where you describe a schema in Go and let code generation write the rest.

It is a quick-start talk, under ten minutes, and honest about it. Expect the shape of the workflow and the reasons to try it, not migrations at scale or benchmark tables.

## Why bother with an ORM at all?

Dmitry starts from the textbook definition (he credits Wikipedia, with a straight face, as the best online source ever): object relational mapping is a technique for converting data between incompatible type systems using object-oriented languages. His plain version is a `User` entity in code with an id, a first name and a last name, a `users` table with the same columns, and the ORM sitting between them so you never write the transaction or constraint plumbing by hand.

The argument for caring is that almost everything is data. He points at a Google Cloud integration diagram, an AWS startup use case and Scribe, Facebook's own log processor, as examples of systems that are mostly pipes for data. If data is the important part, the tool that maps it is important too.

Dmitry Vinnik said at Conf42 Golang 2021: "Everything is about data, big or small. Most applications are data driven."

## What does the first ten minutes with Ent look like?

The workflow he demonstrates is short enough to memorise:

- `go get` the Ent CLI.
- Initialise a project (his was called `entgotalk`), which gives you a module file.
- Initialise an entity, here `User`, which generates a schema file with placeholder fields.
- Add the fields you want (age, name) and run Ent's generate step.

Generation writes all the supporting code, and at that point the project is already usable. Creating a user means opening a client (he connects to SQLite) and chaining setters for the attributes before saving. Reading one back is a generated query function plus a where clause, which he compares to writing the query against the database directly, except it lives in typed Go code.

That is roughly where the demo stops, by design. For the rest he sends you to the Ent documentation at entgo.io, which he rates highly: step-by-step tutorials (a to-do app, querying and mutating data), GraphQL and Relay integration, schema and migration docs, graph traversal, and a testing section he was glad to see on the main page. Dmitry Vinnik said at Conf42 Golang 2021: "No production code should be left untested, I believe."

## The community pitch

The last stretch is about joining rather than consuming: Ent's newsletter, blog, Twitter account and Slack. His call to action has three steps, experiment with the tools, join the Ent community, contribute back, and he spells out the open source ladder from user to contributor to maintainer.

## Who should watch

Go developers who have not picked a data layer yet, or who have only seen ORMs in Java or Python and want to see how Go's code generation culture changes the shape of one. If you already run Ent in production, you will not learn much new here; the talk is a doorway, not a manual.

## Related Conf42 talks

- Joe Karlsson on [data-intensive applications in Go](https://www.conf42.com/Golang_2022_Joe_Karlsson_dataintensive_applications) at Conf42 Golang 2022.
- Ilia Sergunin on [transaction management with the repository pattern](https://www.conf42.com/Golang_2023_Ilia_Sergunin_transaction_management_repository_pattern) at Conf42 Golang 2023.
- Jesus Espino on [struct embedding, instrumentation and code generation](https://www.conf42.com/Golang_2021_Jesus_Espino_struct_embedding_instrumentation_code_generation) at Conf42 Golang 2021.

[Watch Dmitry Vinnik's talk](https://www.conf42.com/Golang_2021_Dmitry_Vinnik_ent_making_data_easy)

[Watch the talk on YouTube](https://youtu.be/dOE_UEwzgMw).

## Watch the talk

[Ent: Making Data Easy in Go](https://www.conf42.com/Golang_2021_Dmitry_Vinnik_ent_making_data_easy) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
