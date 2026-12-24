# FastAPI turns plain Python type hints into docs, parsing and validation

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/oss2020/fastapi-type-hints-do-the-api-work

In short: Sebastián Ramírez (FastAPI) at Conf42 Open Source Showcase 2020 on how standard Python type hints give you API docs, conversion and validation for free

You write `item_id: int` once, and FastAPI uses it to document the endpoint, convert the incoming string and reject anything that isn't an integer. At Conf42 Open Source Showcase 2020, [Sebastián Ramírez](https://www.conf42.com/Open_Source_Showcase_2020_Sebastin_Ramrez_cryptpad_collaboration_suite), the creator of FastAPI, gave a code-first introduction to the framework, and the whole talk hangs on that one idea: standard Python type annotations are the API definition.

It is a 101, and a good one. If you already ship FastAPI services you will know most of it; if you are still hand-writing request parsing in Flask, this is the half hour that explains why people moved.

## What did FastAPI look like in 2020?

Ramírez opens with the numbers of the moment: about 15,000 GitHub stars, growing by roughly 1,000 a month, with Microsoft, Uber and Netflix among the users. The framework sits on open standards (OpenAPI, JSON Schema, OAuth2), which is why the interactive documentation page appears without anyone writing it.

The smallest app is a few lines: create a `FastAPI` object, decorate a function with the path and HTTP method, return a dictionary. FastAPI turns the dict into JSON. Plain `def` works as well as `async def`, so you don't have to learn async before you can write your first endpoint.

## One annotation, three jobs

The talk builds up a food-ordering API, tacos included. A path parameter declared as `int`, a query parameter `q` that defaults to `None`, then a request body modelled with Pydantic: a `Food` class with a `name` string and an `ingredients` list of strings. Each declaration does three jobs at once. It shows up in the generated docs, it converts input (a `delivery=true` query string arrives in your function as a real boolean, not as a string), and it validates.

The validation demo is the best part. He sends a list of orders with a sneaky object hidden inside an ingredients list and an item that spells its key `food_name` instead of `name`. FastAPI rejects the request with two errors, each pointing at the exact location: the index in the list, the field, and what was expected.

"This is saving us like, I don't know, 50 lines of code in here, something like that," Sebastián Ramírez said at Conf42 Open Source Showcase 2020. By the time your function runs, the data is already valid, so the function body is business logic only.

Because it is all standard typing, the editor keeps up too. Two `for` loops deep into a list of Pydantic models, autocompletion still knows that `ingredient` is a string, and the type checker flags adding it to an integer before you run anything.

## Required query parameters and the ellipsis trick

Extra metadata goes through `Query`: a description for the docs, or numeric bounds such as greater than zero and at most ten. The catch is that `Query(...)` sits where the default value would be, so to keep a parameter required you pass Python's ellipsis, `...`, as the first argument. Small, odd-looking, and exactly the kind of thing you'd otherwise lose an afternoon to.

He also has an opinion on required query parameters in general: clients rarely expect them, so keep them few. "One does not simply make all query parameters required."

## Docs that can't drift

His pitch for the generated documentation is organisational, not technical. No wiki page to forget to update, no frontend team discovering a changed endpoint in production, because the description lives next to the parameter. In his words, "everything will live right there in the code right where it belongs."

## Is it fast, and should you rewrite?

On performance he points to the TechEmpower benchmarks, where FastAPI ranks among the fastest Python frameworks, and is honest about what that means: it runs on Uvicorn and is built on Starlette, so the bare server underneath should always win, and the exact ranking within that cluster matters less than being in it.

He is just as honest about when not to use it. A stable Django app that isn't an API and needs no new features should stay as it is; the gentler path is putting a FastAPI layer in front for new endpoints. He closes with the dependency injection system (auth, database sessions), WebSockets, background tasks, Typer for command-line apps built the same way, and Thinc, a deep learning library that uses the same type-annotation approach.

## Who should watch

Python developers who build or consume HTTP APIs and haven't tried FastAPI yet, and anyone who wants a crisp argument for type hints in Python. Seasoned FastAPI users can skip to the validation and `Query` sections.

## Related Conf42 talks

- Aby M Joseph on [building GraphQL microservices with FastAPI](https://www.conf42.com/Python_2025_Aby_M_Joseph_Jayalekshmi_K_S_graphql_microservices_fastapi) at Conf42 Python 2025.
- Jose Haro Peralta on [delivering successful API integrations with Python](https://www.conf42.com/Python_2021_Jose_Haro_Peralta_successful_API_integrations) at Conf42 Python 2021.
- Aditya Mattos on [gRPC in Python for fast, scalable APIs](https://www.conf42.com/Python_2023_Aditya_Mattos_grpc_fast_scalable_apis) at Conf42 Python 2023.

[Watch Sebastián Ramírez's talk](https://www.conf42.com/Open_Source_Showcase_2020_Sebastin_Ramrez_cryptpad_collaboration_suite)

[Watch the talk on YouTube](https://youtu.be/syf6ZSiRSbw).

## Watch the talk

[Intro to FastAPI](https://www.conf42.com/Open_Source_Showcase_2020_Sebastin_Ramrez_cryptpad_collaboration_suite) at Conf42 Open Source Showcase 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
