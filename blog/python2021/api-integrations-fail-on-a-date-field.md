# API integrations fail on a date field, so write the spec first

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/api-integrations-fail-on-a-date-field

In short: Jose Haro Peralta (microapis.io) at Conf42 Python 2021 on documentation-driven API development with OpenAPI, FastAPI, Prism and Dredd in CI

Jose Haro Peralta, founder of microapis.io and author of a Manning book on microservice APIs in Python, argued at Conf42 Python 2021 that most API integrations fail for boring reasons, like a client sending a date with slashes to a server that expects dashes. His fix is documentation-driven development: write the OpenAPI specification first, mock it for the frontend, generate models from it for the backend, and let a contract test in CI refuse anything that drifts from it.

The talk is a full worked example, a to-do API from spec to Heroku, so it is as practical as it gets.

## Why do API integrations fail so often?

The familiar story: one team builds the server, another builds the client, both ship, they get connected, and the integration breaks. He traces it to three habits. No documentation, only JSON examples that cover a fraction of the valid payloads. Documentation in Google Docs, SharePoint or Confluence in no standard format, which no tool can read. And no design stage at all, with the API as an afterthought of the backend and a messy collection of URLs as the result.

Proper documentation depends on the protocol: OpenAPI for REST, the schema definition language for GraphQL, protocol buffers for gRPC. Use the standard format and the tooling comes free. You may know the approach as design-first, API-first or contract-first: produce the specification before anyone writes a client or a server, build both against it, and validate both against it before release.

> "These kind of errors are very common and they lead to all sorts of problems in our API integrations."

Jose Haro Peralta said that at Conf42 Python 2021 about the slashes-versus-dashes date bug. The rest of the talk turns the spec-first idea into a pipeline.

## The client side: mock the spec, not the server

The example is an OpenAPI 3 YAML spec with five endpoints and schemas for tasks and errors, edited in Swagger Editor, which validates as you type and points at the broken line. For the frontend team he shows two mock servers. Prism, Stoplight's CLI, serves valid responses straight from the spec on your machine. His own microapis.io does the same in the cloud: paste a spec, get a base URL, no sign-up. Clients can then build against realistic payloads, and realistic latency, while the real endpoints are still being written.

## The server side: generate the models, don't type them

The backend is FastAPI with pydantic models. Rather than hand-writing the models, he runs datamodel-code-generator over the spec to translate its schemas into pydantic classes, then cleans up a couple of duplicated classes it produces. His advice is blunt: if you have a spec, don't write your data models manually, because the translation step is where mistakes creep in. The endpoints themselves are Flask-like decorators with a response_model for validation and serialisation, explicit status codes, and typed path parameters. FastAPI also generates its own OpenAPI document and Swagger UI, handy for clicking through the result.

## Dredd catches what your unit tests miss

Unit tests check behaviour. A contract test checks that the server speaks the spec. He runs Dredd against the live app, and the first run is instructive: five tests pass, three fail, all of them on single-item GET, PUT and DELETE. Dredd uses random IDs, so it tries to fetch a task that was never created. The fix is a hooks file, written in Python via dredd-hooks, that saves the ID from the POST and reuses it in the following requests. Eight out of eight.

Finally, a Travis CI config installs Dredd and the Python dependencies, runs the suite, and only then deploys to Heroku. A push to master goes through the contract test or nowhere.

## Who should watch

Backend and frontend developers who have lived through an integration that broke on day one, and teams starting a new service with FastAPI. If you already run contract tests in CI, the Dredd hooks trick is the part to take home.

## Related Conf42 talks

- Aditya Mattos on [fast, scalable APIs with gRPC](https://www.conf42.com/Python_2023_Aditya_Mattos_grpc_fast_scalable_apis) at Conf42 Python 2023.
- Santosh Nikhil Kumar on [API design for scalable distributed systems](https://www.conf42.com/Python_2024_Santosh_Nikhil_Kumar_api_design_scalable_distributed_systems) at Conf42 Python 2024.
- Shweta Mishra on [a Python Flask API in Google Colab](https://www.conf42.com/Python_2022_Shweta_Mishra_python_flask_api_google_colab) at Conf42 Python 2022.

[Watch Jose Haro Peralta's talk](https://www.conf42.com/Python_2021_Jose_Haro_Peralta_successful_API_integrations)

[Watch the talk on YouTube](https://youtu.be/4mNHGg2yNyI).

## Watch the talk

[Delivering successful API integrations with Python](https://www.conf42.com/Python_2021_Jose_Haro_Peralta_successful_API_integrations) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
