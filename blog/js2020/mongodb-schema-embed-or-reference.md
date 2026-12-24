# MongoDB schema design is one question, embed or reference

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/js2020/mongodb-schema-embed-or-reference

In short: Joe Karlsson (MongoDB) at Conf42 JavaScript 2020 on designing MongoDB schemas around queries, from one-to-one up to one-to-squillions

The most common reason a MongoDB database is slow, according to the person people email when theirs is slow: it was designed like a SQL database. At Conf42 JavaScript 2020, [Joe Karlsson](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_mongodb_schema_design), Developer Advocate at MongoDB, gave an introductory talk on schema design that boils the whole discipline down to one decision made again and again, embed the data or reference it, plus a handful of personal rules for making it.

It's the follow-up to his SQL-to-NoSQL introduction at the same event, and like that one it's an intro from a MongoDB advocate, with his own opinions flagged as his.

## How is this different from relational design?

In a relational database you design the schema independently of the queries. The question is what data you have, and the answer is a prescribed process: normalise, usually to third normal form, split into tables, link with foreign keys.

MongoDB has no equivalent. "There's no process and there's no pre prescribed algorithm for how to split up that data," Joe Karlsson said at Conf42 JavaScript 2020. The question becomes how the application will use the data. You design for query performance, for how the data is stored, and for not burning money on hardware.

## Embedding versus referencing

**Embedding** puts related data inside the document: arrays, nested objects, whatever shape fits. One query gets everything, no joins (which he describes as expensive, blocking, in-memory work), and updates to a single document are atomic. The costs: big documents mean shipping data you may not need over the wire every time, and a hard limit of 16 MB per document. If you're getting close to that, he calls it a code smell.

**Referencing** stores an object ID pointing to another document, like a foreign key, and joins at query time with lookups. Documents stay small and you avoid duplication, and you don't fetch rarely used data on every read. The cost is the lookups themselves.

He adds a note for SQL veterans: duplicated data is not an anti-pattern in either world. Relational teams denormalise for speed all the time.

## Five relationship shapes

- **One-to-one**: key-value pairs in the document.
- **One-to-few**: an embedded array, such as a user's handful of addresses. Nobody has 16 MB of addresses.
- **One-to-many**: a product with thousands of parts (a bicycle, a car, a tractor, an Xbox). The product holds an array of part IDs; the parts live in their own documents, since an e-commerce page reads the product far more often than its parts list.
- **One-to-squillions**: logs from a server farm. Even an array of IDs on the host would grow without limit, so flip it: each log document stores its host's ID. He admits squillions is a made-up word.
- **Many-to-many**: a kanban-style to-do app where users have many tasks and tasks have many owners. Each side keeps an array of references to the other.

## His rules of thumb

He's just said there are no rules, and he acknowledges the irony, but he has some:

1. Favour embedding unless you can articulate a reason not to.
2. Needing to access an object on its own is a compelling reason not to embed it.
3. Avoid joins and lookups where you can, but they're not an anti-pattern. If a reference gives a better schema, use it.
4. Arrays must not grow without bound. "Note your array should not grow without bound," he said in the recap, calling unbounded arrays a huge code smell.
5. Above all, the model depends on your application's needs. What works for someone else's project may not work for yours.

## Who should watch

Developers moving from relational databases to MongoDB, and anyone who has inherited a MongoDB schema with a normalised table hiding inside it. It covers the basics clearly; for depth he points to MongoDB University's M320 data modelling course. Expect a pitch for MongoDB along the way, since that's who he works for.

## Related Conf42 talks

- Joe Karlsson's [gentle introduction from SQL to NoSQL](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_sql_nosql), the companion talk at the same event.
- Joe Karlsson on [an IoT kitty litter box](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_internet_of_toilets_iot_kitty_litter_box), which stores its time-series data as one document per day.
- Adam Furmanek on [database guardrails](https://www.conf42.com/JavaScript_2023_Adam_Furmanek_database_guardrails).

[Watch Joe Karlsson's talk](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_mongodb_schema_design)

[Watch the talk on YouTube](https://youtu.be/tYNaXn2wJJo).

## Watch the talk

[MongoDB Schema Design: Best Practices](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_mongodb_schema_design) at Conf42 JavaScript 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
