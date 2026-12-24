# The MySQL Shell speaks Python now, and you can teach it new tricks

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/mysql-shell-python-mode-plugins

In short: Dave Stokes (Oracle) at Conf42 Python 2021 on the MySQL Shell's Python mode, the X DevAPI document store and writing your own plugins and reports

If your mental image of the MySQL client is a monochrome prompt that only takes SQL, Dave Stokes wants a word. At Conf42 Python 2021, the MySQL Community Manager at Oracle gave a quick tour of the new MySQL Shell (mysqlsh): three modes (SQL, JavaScript and Python), a NoSQL JSON document store through the X DevAPI, and a plugin and report system you extend in a dozen lines of Python. The pitch for Python developers: your scripts, your libraries and your database live in the same prompt.

It is an introduction, and he says so up front, with a safe harbor statement about future releases.

## What's different from the old client?

Anything before MySQL 8.0 shipped a simple command-line editor. The new shell switches between modes with a command (py for Python, js for JavaScript, sql for the old-timers), and code from one mode can be called from another. Running SQL from Python mode is a method call on the session, and the output can come back as a table or, once you change the result format, as JSON.

He points out the defaults visible in the status command: connections are encrypted with AES 256, the character set is utf8mb4 (all four planes of Unicode, so yes, emojis), and compression is on. If you want to pin TLS versions, cipher suites or compression algorithms such as LZ4 and Zstandard, you can. The first time you connect, the shell offers to store your password hashed, and you can pipe a Python file straight into mysqlsh.

## Two protocols, one database

The shell offers two session types: classic on port 3306, which MySQL has used for its 25 years, and the X DevAPI on port 33060, which carries both SQL and NoSQL traffic. You can open several sessions at once, of either type, against one server or many, and use one to feed another.

The X DevAPI is the part that will surprise people who think of MySQL as strictly relational. Get a collection, find documents with a bound parameter, limit the result, all without writing SQL. He stresses that it's not an ORM but a clean-sheet protocol built on Google protobufs, with protection against most SQL injection built in. Dave Stokes said at Conf42 Python 2021, "Once again, if you don't like SQL, you do mysql without SQL."

His use case for this is refreshingly honest: the project where the boss says start coding now, we'll tell you what you're building next week. Create a collection, add a document, store data without designing relations or indexes. Each document gets an _id, which is the primary key for the InnoDB storage engine; supply your own or let the server generate it.

## Keeping JSON honest

Schemaless storage has an obvious failure mode, and he names it: JSON by default is very loosey goosey. The answer is JSON Schema validation, credited to the json-schema.org folks. You attach a schema when creating a collection, and documents that don't match are rejected. His example is a geographic coordinate with required latitude and longitude fields, type checks, and range checks of -90 to 90 and -180 to 180.

## Extending the shell in Python

This is the section Python developers came for. You can define extension objects and reports in Python or JavaScript, use them from either language, and persist them as plugins that load every time the shell starts. His example is a show_tables function that grabs the current session, tells you to connect if there isn't one, runs a query against the world database and dumps the rows; registering it on a plugin object with a name and a help string takes about a dozen lines.

Reports are registered with register_report and get the reporting facility for free: options with shortcuts (a limit flag, say), arguments, help text, and output types of list, report or print. His sessions report queries the sys schema's session view, and with the watch command it reruns every 2 seconds, like top for your database connections.

## The utilities that save a migration weekend

The shell also ships utilities. checkForServerUpgrade checks a 5.7 server before a move to 8.0, including new reserved words and character set problems. importJson loads a JSON file into a collection, importTable splits a data file and loads it with multiple threads, exportTable dumps a table fast, and there are instance, schema and table dump utilities, with a dry-run option and Oracle Cloud bucket support. For anyone still scripting mysqldump, that list alone is worth the watch.

For further reading he points to the MySQL Shell 8.0 manual and to Frédéric Descamps (lefred) and his GitHub collection of shell plugins.

## Who should watch

Python developers who touch MySQL and still alt-tab to a separate client, DBAs who write maintenance scripts, and anyone curious about MySQL as a document store. The talk is a feature tour rather than a deep technical session, and it closes with Oracle cloud credit and startup program offers plus a plug for his book on MySQL and JSON.

## Related Conf42 talks

- Alejandro Duarte on [MariaDB, the MySQL fork](https://www.conf42.com/DevOps_2024_Alejandro_Duarte_mariadb_fork_mysql) at Conf42 DevOps 2024.
- Adam Furmanek on [observability for PostgreSQL and MySQL](https://www.conf42.com/DevOps_2024_Adam_Furmanek_observability_postgresql_mysql) at Conf42 DevOps 2024.
- Ahmed Tariq on [scaling Postgres and MySQL](https://www.conf42.com/Database_DevOps_2026_Ahmed_Tariq_postgres_mysql_scaling) at Conf42 Database DevOps 2026.

[Watch Dave Stokes's talk](https://www.conf42.com/Python_2021_Dave_Stokes_MySQL_shell_sql_nosql_JSON)

[Watch the talk on YouTube](https://youtu.be/ET7aLG_Rfkw).

## Watch the talk

[Python and the New MySQL Shell](https://www.conf42.com/Python_2021_Dave_Stokes_MySQL_shell_sql_nosql_JSON) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
