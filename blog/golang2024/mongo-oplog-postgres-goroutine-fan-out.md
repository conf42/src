# Worker pools made it 4x faster and wrong, fan-out made it right

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/golang2024/mongo-oplog-postgres-goroutine-fan-out

In short: Chinmay Naik (One2N) at Conf42 Golang 2024 on a Go pipeline replaying 3.6M MongoDB oplogs into PostgreSQL, from 9h20m to about 1.5 hours

The fastest version of Chinmay Naik's data pipeline was also the one that corrupted data. At Conf42 Golang 2024, the founder of One2N walks through a Go program that migrates MongoDB into PostgreSQL by replaying the oplog, and how its concurrency design evolved: sequential at 9 hours 20 minutes, worker pools at 4x faster but broken, and a fan-out by database and collection that ended up both correct and kind to Postgres.

It is one of the clearest practical concurrency talks in the Go track: real problem, real numbers, and a mistake shown on purpose.

## How do MongoDB documents become rows?

First the mapping. A student document's top-level keys become columns of a student table. A nested array of addresses becomes rows in a student_address table, and a nested phone object a row in student_phone, each linked back by a logical foreign key. One Mongo document turns into N SQL statements. Updates become UPDATE statements, or ALTER TABLE when a new key appears, since Mongo has no fixed schema and Postgres does. Deletes are deletes.

The migration had to support both a one-time bulk copy and streaming changes, because nobody stops production Mongo for a weekend. The answer for both is the oplog, the capped collection in the local database that works as Mongo's write-ahead log: every insert, update and delete, with an op code, a namespace (database plus collection) and the object.

## The sequential pipeline

The first version, a program he calls oplog-to-SQL, is three goroutines connected by channels: one reads oplogs, one converts each into SQL statements (creating schema and table only the first time a namespace appears, so it keeps a bit of state), one executes them on Postgres. On 3.6 million oplogs on his MacBook it took 9 hours 20 minutes.

## Why did the worker pool break things?

The converter was clearly doing the most work, so the obvious move was a worker pool there, then a second round of parallelism on the SQL side. Runtime dropped to about 2 hours 18 minutes, a 4x improvement. Then the catch: independent goroutines do not preserve order. An insert followed by an update of the same document can come out as update then insert, and the update fails. "So we need to always write correct program first. Then we can make it performant," Chinmay Naik said at Conf42 Golang 2024. Throwing worker pools at a problem without understanding the domain bought speed and lost data integrity.

## Fan out where order does not matter

Order only matters within a document, so the pipeline can split along namespaces. An orchestrator goroutine fans oplogs out to one channel per database. Each database goroutine fans out again per collection. Each database and collection pair gets its own converter and writer, so ordering holds where it has to and everything else runs in parallel. That version ran in 1 hour 36 minutes 30 seconds.

Then he counted. With 16 databases of 128 collections each, one writer per pair means 2,048 Postgres connections, which is a good way to meet your DBA in person. The final design fans back in on the write side: all converters for a database feed one channel and one writer, so 16 connections instead of 2,048. Runtime improved only a little, resource use improved a lot.

## What are the takeaways?

Understand the domain first. Build the working sequential version first. Find the parts that can actually run in parallel, and do not apply patterns blindly. Keep Amdahl's law in mind, and the Universal Scalability Law beyond it: past a certain point, simplicity is worth more than the next speedup.

## Who should watch?

Anyone writing Go pipelines with goroutines and channels, and especially anyone about to add a worker pool to something that processes ordered events. The problem is broken into small exercises on One2N's [playbook](https://playbook.one2n.in) if you want to build it yourself.

## Related Conf42 talks

- Jayaganesh Kalyanasundaram on [Go concurrency for beginners](https://www.conf42.com/Golang_2021_Jayaganesh_Kalyanasundaram_concurrency_for_beginners) at Conf42 Golang 2021.
- Raghav Roy on [coroutines and Go](https://www.conf42.com/Golang_2024_Raghav_Roy_coroutines), concurrency without parallelism.
- Joe Karlsson on [MongoDB schema design](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_mongodb_schema_design).

[Watch Chinmay Naik's talk](https://www.conf42.com/Golang_2024_Chinmay_Naik_concurrency_gigabyte_realworld)

[Watch the talk on YouTube](https://youtu.be/mV8LIhCz9D4).

## Watch the talk

[Go Concurrency powering a Gigabyte scale real-world data pipeline](https://www.conf42.com/Golang_2024_Chinmay_Naik_concurrency_gigabyte_realworld) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
