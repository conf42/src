# Your users' browsers can run the SQL your server keeps doing

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/alasql-sql-analytics-inside-the-browser

In short: Gaurab Patra and Bhagyajit Jagdev (Techweirdo Consultancy) at Conf42 JavaScript 2022 on in-memory SQL analytics in the browser with AlaSQL

Every laptop that opens your dashboard has more compute than it needs to render a table, and most apps still ship every filter and GROUP BY back to the server. At Conf42 JavaScript 2022, Gaurab Patra, Co-Founder of Techweirdo Consultancy, and Bhagyajit Jagdev, SDE III there, make the case for pushing that work to the client with AlaSQL, an open source in-memory SQL database that runs in the browser and in Node.js.

It is a short, focused introduction. The speakers say up front that they won't compare AlaSQL with other browser SQL libraries; this is about one tool and the use cases where it fits.

## Why analyse data on the client at all?

Gaurab Patra frames it with the edge: data is increasingly produced outside the data centre, on phones, laptops, watches, consoles and home appliances, and anything that runs JavaScript can process some of it.

"It will not be cloud versus edge, it will be cloud with edge," Gaurab Patra said at Conf42 JavaScript 2022.

The other argument is about sharing analysis. When an analysis is written in JavaScript, the person you send it to isn't looking at a static chart; they are running it live, and can query the data, tweak assumptions and ask their own questions in the browser.

## What AlaSQL actually is

The library was written by Andrey Gershun, with the first commit in October 2014, originally to bring NoSQL-style capabilities to browsers when few engines offered them. Later milestones added foreign keys and unique, not-null and check constraints, and TypeScript syntax support in version 0.4.0.

The feature list that matters here:

- Plain SQL against JSON arrays, relational tables and nested JSON, plus schemaless and graph data.
- Import, export and direct queries over Excel (xls and xlsx), CSV, JSON, TAB, IndexedDB, localStorage and SQLite files.
- User-defined JavaScript functions inside queries, for the cases standard SQL can't express.
- A real engine underneath: statements are parsed into an abstract syntax tree, compiled, WHERE expressions are pre-filtered for joins, joined tables are pre-indexed, and indexes are hash tables stored in a plain JavaScript object.

## Where does it fit, and where doesn't it?

The fitment list is honest: use it when you don't need persistent storage or permanent results, when query speed matters, and when you want joins, filtering and grouping in memory. The typical pattern is to hit the server-side database once for an initial filter, bring the slice back, and run every subsequent sort, search and aggregation locally. Processing a local file, pre-processing large data at the edge, lightweight ETL and BI-style fat clients all qualify.

Bhagyajit Jagdev's demo loads a local file and runs a duplicate search plus count, sum and average. Those are easy in plain JavaScript, he points out; joins across two files are where SQL starts paying for itself. He also shows the two directions of the trade: crunch data on the client before sending a smaller result to the server, or ship a dataset down once and stop round-tripping every time the user changes a filter.

The limitations are the ones you would guess, and it's good that they are said out loud. Pulling a large dataset from server to browser takes time, and that wait is the app's problem. Joins across three or four uploaded files slow down as the record count grows. And joining a subselect doesn't work.

## Who should watch

Front-end and full-stack developers building reporting screens, admin tools or multi-tenant dashboards where every user wants a slightly different cut of the same data. It is an intro to one library, light on benchmarks, so treat it as a map of what AlaSQL can do rather than a performance study.

## Related Conf42 talks

- Joe Karlsson on [SQL vs NoSQL](https://www.conf42.com/JavaScript_2020_Joe_Karlsson_sql_nosql) at Conf42 JavaScript 2020.
- Francesco Leardini on [offline web apps](https://www.conf42.com/JavaScript_2020_Francesco_Leardini_offline_web_apps), also at Conf42 JavaScript 2020.
- Aleksandr Tkachenko on [keeping the main thread responsive with scheduler.yield()](https://www.conf42.com/JavaScript_2025_Aleksandr_Tkachenko_let_browser_take) at Conf42 JavaScript 2025, for when the in-browser crunching gets heavy.

[Watch Gaurab Patra and Bhagyajit Jagdev's talk](https://www.conf42.com/JavaScript_2022_Gaurab_Patra_Bhagyajit_Jagdev_data_analytics_browser_alasqljs)

[Watch the talk on YouTube](https://youtu.be/ADbzspZrZu4).

## Watch the talk

[Data analytics in browser with AlaSQL.JS](https://www.conf42.com/JavaScript_2022_Gaurab_Patra_Bhagyajit_Jagdev_data_analytics_browser_alasqljs) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
