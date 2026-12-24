# At a billion rows, ALTER TABLE and mysqldump become your enemies

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/mysql-billions-of-rows-lessons

In short: Lukas Vileikis at Conf42 Platform Engineering 2024 on running MySQL and MariaDB with billions of rows, from bulk loads and schema changes to backups

Most MySQL advice assumes your table fits comfortably on the disk twice. At Conf42 Platform Engineering 2024, Lukas Vileikis, author of the book Hacking MySQL: Breaking, Optimizing, and Securing MySQL for Your Use Case, shares what he learned running MySQL and MariaDB with billions of records behind a data breach search engine: bulk loading beats `INSERT`, `ALTER TABLE` can eat your free space, and `mysqldump` stops being a backup strategy long before you'd like.

## Why does one query return in 0.01s and its twin time out?

He opens with two full-text searches using `MATCH ... AGAINST`, one plain and one in Boolean mode with an `@` sign. The first finishes in 0.01 seconds; the second times out. It is a bug he found while building his breach search engine and reported (MySQL bug #104263), and his best guess is the query takes a different path inside the database. The lesson for the rest of the talk: full-text indexes are prone to behaviour you wouldn't expect, so test the exact queries you plan to run.

## The basics still do most of the work

Before anything clever: configure the server in `my.cnf` with the InnoDB parameters that matter (`innodb_buffer_pool_size`, `innodb_log_file_size`, `innodb_flush_log_at_trx_commit`), and only ask for what you need, so a `LIMIT 1` query doesn't scan 20,000 books to return one.

Use InnoDB (or XtraDB on Percona Server). If someone switched a table to MyISAM, switch it back. The one thing MyISAM does better is report an exact row count, because it keeps it in metadata and InnoDB doesn't.

For schema, his rule is to keep things simple, avoid inventing things, and lean on the documentation: simple data types, indexes, normalisation, partitioning. Avoid `TEXT` where you can, remember `VARCHAR` costs its length plus one or two bytes, and use `utf8mb4_unicode_ci`, because MySQL's `utf8` only stores three bytes per character and some queries will error out. He also mentions disabling `STRICT_TRANS_TABLES` and `STRICT_ALL_TABLES` so over-long values are truncated instead of rejected, a trade-off he says doesn't fit every use case. Silently shortened data is still shortened data.

## Load data, don't insert it

For bulk loading, skip `INSERT` and use `LOAD DATA INFILE` with its options for character set, field and line terminators and escaping. Each `INSERT` goes through locking, integrity checks and preparing for the next row; loading raw data skips most of that overhead.

Partitioning (his example is `PARTITION BY RANGE COLUMNS` over three columns with nearly 30 partitions) lets queries treat the table as smaller pieces while the database still sees one table.

## ALTER TABLE copies the whole table

This is the trap that catches people with big data. `ALTER TABLE` makes a copy of the table on disk, changes the copy and swaps it in. A 200 GB table on a disk with 57 GB free simply runs out of space.

His workarounds:

- Use a column `DEFAULT` instead of a mass `UPDATE` where the value is known in advance.
- When adding a column at the end of the table, `SET SESSION alter_algorithm='INSTANT'` adds it without rewriting anything (MariaDB 10.3.2 and later).
- Instead of adding a `UNIQUE` index to deduplicate a huge column, export the data, run `sort -u` on it, and load the clean file back.
- `INSERT IGNORE` to skip errors, `DELETE ... FOR PORTION OF` to delete by time period, and `TRUNCATE` when the whole table goes.

## How do you back up a billion rows?

Not with `mysqldump`. It works, but the file gets huge and a restore can take weeks or time out. His approach is raw data: `SELECT * INTO OUTFILE` to export, `LOAD DATA INFILE` to restore, with far less overhead than a logical dump full of `CREATE TABLE` and `INSERT` statements.

And when someone fires 10 million queries at once because you forgot the rate limiter, `SHOW PROCESSLIST` gives you the IDs and `KILL` gets rid of them while you add the rate limiting.

## What tools does he actually reach for?

Mostly himself: "nobody knows your database better than you," Lukas Vileikis said at Conf42 Platform Engineering 2024. After that: `mariadb-secure-installation`, the slow query log, MySQL Enterprise Edition if you need its firewall and audit features, and clients and monitors such as DbVisualizer, Arctype, Redgate Monitor and ClusterControl.

He ends with the Schrödinger's table: lose power mid-load and you can be left with a `.frm` definition file whose data file is gone. The database sees the table but won't drop it until you put a data file back in place.

## Who should watch

DBAs and backend engineers whose MySQL or MariaDB tables have crossed into hundreds of millions of rows, and anyone about to run `ALTER TABLE` on one.

## Related Conf42 talks

- Alejandro Duarte on [MariaDB, the MySQL fork](https://www.conf42.com/DevOps_2024_Alejandro_Duarte_mariadb_fork_mysql).
- Adam Furmanek on [observability for PostgreSQL and MySQL](https://www.conf42.com/DevOps_2024_Adam_Furmanek_observability_postgresql_mysql).
- Ahmed Tariq on [scaling Postgres and MySQL](https://www.conf42.com/Database_DevOps_2026_Ahmed_Tariq_postgres_mysql_scaling).

[Watch Lukas Vileikis's talk](https://www.conf42.com/Platform_Engineering_2024_Lukas_Vileikis_mysql_records_lessons)

[Watch the talk on YouTube](https://youtu.be/BK23mqbgGG4).

## Watch the talk

[Billions of Records in MySQL: Lessons Learned](https://www.conf42.com/Platform_Engineering_2024_Lukas_Vileikis_mysql_records_lessons) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
