# Point it at a database, get REST, GraphQL and gRPC for free

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/service-engine-database-to-three-apis

In short: Joe Wingard (CMI/Compas) at Conf42 JavaScript 2021 on Service Engine, which surveys a database and auto-provisions validated REST, GraphQL and gRPC CRUD

Most data access layers are the same CRUD endpoints written again for every table, with validation that drifts from the schema it's supposed to mirror. At [Conf42 JavaScript 2021](https://www.conf42.com/js2021), Joe Wingard, Associate Director of Engineering at CMI/Compas, presented Service Engine, his open source Node.js application that connects to a database, surveys its tables, views and materialized views, and provisions REST, GraphQL and gRPC interfaces with full CRUD and validation, without you writing the endpoints.

It's an author's tour of his own project (his first npm package, he notes), focused on the REST interface, with the other two described as working the same way.

## How does it know what to serve?

At startup Service Engine runs migrations, then a database survey query against the internal tables. For every resource it collects the field names, whether each accepts null, and whether it belongs to a primary or unique key. That material builds Joi validators for each resource, and only then are the services published: REST and GraphQL on port 8080, gRPC on 50051.

Anything Knex supports works: PostgreSQL (including PostGIS), MySQL, SQLite, Oracle, Redshift and SQL Server. It ships three ways: the npm package, a Docker implementation that also builds the generic public image, and a template repo that uses that image, which is what Wingard uses himself. Running it is an env file plus one docker command.

On boot you also get a health check route, an auto-generated OpenAPI 3 document (render it like Swagger UI, or import it into Insomnia or Postman), the `.proto` file gRPC clients need, and a GraphQL Playground when the node environment isn't production.

## A URL that reads like a WHERE clause

The core idea, as he puts it, is that "the exercise is to build a rest query and generate SQL and then execute it." The path names the resource as schema and table; query string keys name fields, with an optional dot suffix for the SQL operator. His example searches for engineers in New Jersey or Pennsylvania with a handle like `sudo%`: a plain field means equals, `state.in` takes several values, `handle.like` does pattern matching.

Supported operators cover the comparisons, not, like, null and not null, in and not in, range and not range. Some take a fixed number of arguments: range needs exactly a lower and an upper, and sending more gets a verbose 400. With PostGIS and geometry fields you also get bounding box, radius (a lat/long centre plus metres) and custom polygon queries in WKT.

Query-wide context (page, limit, orderBy, fields, separator) is prefixed with a pipe, a deliberate choice to avoid colliding with real column names. Fields work on every action, not only reads.

## What gets validated, and where?

Every request, REST, GraphQL or gRPC, goes through one chain Wingard summarises as normalize, validate, build SQL. A call for a resource that doesn't exist fails early with a 400. Otherwise it becomes a standard query object, which the validators check field by field: missing required fields, a string that can't be cast to a number, an unsupported operator, a geo operator on a non-geometry field or a non-PostGIS database, an orderBy on a field that isn't there. Only valid objects reach the query builder.

Single-record read, update and delete exist only for keyed resources; unkeyed tables and views still get create and search. Create accepts one record or many. Three headers help with debugging: every response carries a request UUID that is also injected into every log line, `x-get-sql` returns the generated SQL, and `x-get-count` returns the unpaginated total, which he suggests sending only on the first page to save a database query. Swap `service` for `debug` in the path and the whole chain runs but stops short of execution.

## Middleware for the keys users never see

The feature he clearly built for himself is middleware: a function that receives the validated query object before SQL is built and can modify it. His real use was appending a partition key to inbound queries, invisible to the caller, to optimise them. Redactions hide fields from responses, permissions restrict CRUD per resource (whole service read-only, a couple of tables writable), and aggregate or subquery resources can be predefined in configuration.

## What will bite you

GraphQL SDL accepts only a narrow character set, so table or field names with spaces won't provision. Startup migrations need a database user allowed to create objects; he recommends disabling them and running migrations once from CI/CD rather than from every container in a cluster. MySQL and SQLite can't return fields on mutations, so you get a 201 with no body; Postgres can, and is his recommendation for new projects. His deployment picture puts several instances, one per database, behind a reverse proxy so callers see one data access layer, and he says "you get a lot of wins by deploying a system in this manner."

## Who should watch

Backend and full stack developers who maintain internal data APIs, and anyone curious about schema-driven API generation.

Related Conf42 talks:

- Phillip Krüger on [queryable APIs with MicroProfile GraphQL](https://www.conf42.com/Enterprise_Software_2021_Phillip_Krger_queryable_apis_microprofile_graphql) at Conf42 Enterprise Software 2021.
- Aditya Mattos on [fast, scalable APIs with gRPC](https://www.conf42.com/Python_2023_Aditya_Mattos_grpc_fast_scalable_apis) at Conf42 Python 2023.
- Roy Derks on [TypeScript and GraphQL for future web apps](https://www.conf42.com/JavaScript_2022_Roy_Derks_web_apps_future_typescript_graphql) at Conf42 JavaScript 2022.

[Watch Joe Wingard's talk](https://www.conf42.com/JavaScript_2021_Joe_Wingard_Autoprovisioned_REST_GraphQL_gRPC)

[Watch the talk on YouTube](https://youtu.be/8raNZ-kvpvE).

## Watch the talk

[Service Engine: Auto-provisioned REST, GraphQL & gRPC Services](https://www.conf42.com/JavaScript_2021_Joe_Wingard_Autoprovisioned_REST_GraphQL_gRPC) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
