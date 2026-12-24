# From SQL to MongoDB, 73 lines of code become 30

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/js2020/sql-to-nosql-mongodb-intro

In short: Joe Karlsson (MongoDB) at Conf42 JavaScript 2020 on mapping SQL concepts to MongoDB documents and four reasons to pick a document database

You can't make light go faster, but you can make your database stop doing joins. At Conf42 JavaScript 2020, [Joe Karlsson](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_sql_nosql), Developer Advocate at MongoDB, gave a short, friendly introduction to document databases for developers who grew up on SQL: how the vocabulary maps, which myths to drop, and four reasons to consider MongoDB. The headline number: a fetch-and-update of a user profile took 30 lines of code with MongoDB and 73 with SQL.

It's a vendor talk and he says so, with the usual disclaimer that controversial opinions are his, not his employer's. It's also a genuine 101, pitched at new developers.

## Why care about the database at all?

His framing: the two main bottlenecks of a web app are network speed and database execution speed. The first is capped by the speed of light (you can only move servers closer). The second you can actually work on.

## What is a document, in SQL terms?

A MongoDB document is a JSON-like structure stored as BSON, the binary form. It looks like the object, dictionary or hash map you already use, and unlike JSON it keeps real types: strings, integers, arrays, nested objects, and GeoJSON for latitude and longitude.

He models the same user in a normalised SQL schema next to it: a users table, a professions table linked by a foreign key, a cars table with more columns. Then the translation table:

- A document maps to a row, or to several rows joined by foreign keys.
- A field maps to a column.
- A collection maps to a table.
- A database is a database.
- Embedding related data in a document is MongoDB's answer to a join.

And the obligatory joke: "a DBA walks into a NoSQL bar, but immediately leaves because he couldn't find a table," Joe Karlsson said at Conf42 JavaScript 2020.

## Three things people get wrong about MongoDB

It isn't schemaless. It has a flexible schema, and you can enforce schema validation at the database level as strictly or loosely as you want. It supports indexes, with the same B-tree structure relational databases use. And it supports multi-document ACID transactions: a chain of updates, deletes and queries can roll back together if one fails.

## The four reasons

**Program faster.** Documents map directly to objects in most languages. In SQL, results come back as rows and columns that have to be mapped into objects (the object-relational impedance mismatch), the professions need a second query, and updates have to be translated back into each table. His count for the same profile-page CRUD: 30 lines with MongoDB, 73 with SQL.

**Pivot easier.** Flexible schemas make change cheap. His example: he added a new sensor to a home IoT device and started writing its readings into his time-series data straight away, without migrating the old records, because his charts only showed a week of history anyway.

**Query faster.** Joins pull data from several tables into memory and query it there, which he calls blocking and slow at scale. If everything you need lives in one document, it's one read.

**Scale cheaper.** A SQL server that runs out of space usually means a bigger machine, a migration and possible downtime, with costs that climb steeply as hardware gets bigger. MongoDB scales horizontally by sharding: add a server and data starts flowing to it, with strategies such as placing data close to users by geography. His caveat for anyone shopping around: "A lot of document databases do not horizontally scale."

## Where to go next

He points at MongoDB University, its free courses (he recommends starting with the introductory one), and the MongoDB community forums, and tells people to swap the database in a side project and learn by breaking it. He'd hoped to cover the four biggest mistakes SQL developers make with NoSQL, but ran out of time.

## Who should watch

Developers with SQL experience evaluating MongoDB, and juniors who've only heard NoSQL as a buzzword. If you already run MongoDB in production, the companion talk on schema design is the one for you. Bear in mind the comparison is presented by a MongoDB advocate; the 30-versus-73 figure is his example, not a benchmark.

## Related Conf42 talks

- Joe Karlsson on [MongoDB schema design best practices](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_mongodb_schema_design), the follow-up at the same event.
- Andrew Pruski on [SQL Server](https://www.conf42.com/Chaos_Engineering_2020_Andrew_Pruski_sql_server) under chaos engineering.
- Adam Furmanek on [database guardrails](https://www.conf42.com/JavaScript_2023_Adam_Furmanek_database_guardrails).

[Watch Joe Karlsson's talk](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_sql_nosql)

[Watch the talk on YouTube](https://youtu.be/Y9qSp8kd1u4).

## Watch the talk

[From SQL to NoSQL: A Gentle Introduction For Developers](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_sql_nosql) at Conf42 JavaScript 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
