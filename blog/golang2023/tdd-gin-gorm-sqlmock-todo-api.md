# TDD on a real Go handler, five failure modes before one line of code

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/golang2023/tdd-gin-gorm-sqlmock-todo-api

In short: Ivan Pesenti (Sorint Lab) at Conf42 Golang 2023 on test-driving a Gin and Gorm update handler, with sqlmock standing in for PostgreSQL

Most TDD tutorials stop at a function that adds two numbers. At Conf42 Golang 2023, Ivan Pesenti, a software developer at Sorint Lab, skips FizzBuzz and test-drives the hardest handler in a to-do REST API, the edit route, through red, green and refactor, with a mocked PostgreSQL behind it. The takeaway: list every outcome first, then let the tests drag the design out of you.

## What does TDD actually ask of you?

Ivan opens with the three rules and takes them literally. No production code unless it makes a failing unit test pass. No more of a unit test than is enough to fail, and compilation failures count. No more production code than is enough to pass that one test. His first test fails because the handler doesn't exist yet, which by rule two is a perfectly good red.

A clean test, in his checklist, follows Arrange, Act, Assert, has no code smells (a function with a pile of parameters gets a struct), no magic numbers or magic strings, a name that tells you its input and output, and the F.I.R.S.T. principle: fast, independent, repeatable, self-validating, thorough. On coverage he pushes back on the 100% obsession: cover the critical business logic. If you follow TDD strictly you land near 100% statement coverage anyway, because no code exists without a test.

His sharpest line is the one people forget: "test driven development is not about testing but about designing," Ivan Pesenti said at Conf42 Golang 2023. The tests are the feedback loop that shapes the solution.

## Five scenarios, decided before the code

The route is `PUT todos/:id` with a JSON body of description, completion flag and due date. Before writing anything, Ivan lists every outcome:

- id not an integer (say, `abc`): 400 Bad Request
- payload not valid (an empty description): 400 Bad Request
- database error: 500 Internal Server Error
- to-do not found: 404 Not Found
- happy path: 202 Accepted, empty body

If you can't name the scenarios, he argues, you can't do TDD. Each one becomes a test, then just enough handler code, then cleanup.

## The toolbox

Production code uses Gin, Gorm and Gorm's Postgres driver. Ivan picked Gin partly because Gorilla Mux had just been publicly archived, and he puts Gin at roughly 70,000 GitHub stars against Gorilla Mux's 20,000. Tests use the standard `testing` package (no framework needed in Go, which he counts as a win), `net/http/httptest` for recorders and requests, testify's `assert`, and DATA-DOG's go-sqlmock. The mock is the design point: you program against an abstraction and push the choice of database engine to the end of the project.

## The refactor phase does the real work

The demo is a patient loop. A recorder and a Gin test context, a failing test, `c.String` with a 400, then out go the magic numbers in favour of `http.StatusBadRequest` and a constant for the error string. Two tests that cover the same scenario get merged. Ivan reminds you that tests are code too: you can adjust, delete or improve them as long as every scenario stays covered. Later rounds add sqlmock expectations for Gorm's queries, a DTO struct for the payload, and finally a `repo` package that pulls the database logic out of the handler.

## Proving the 500 path for real

The wiring at the end is where it stops being a toy. Postgres runs in Docker, Gorm runs auto-migration, and a middleware injects the Gorm DB into each request. Ivan wraps it with a 5-second context timeout and a deferred cancel, as a habit for any IO. Postman then walks through each scenario. The database error is the awkward one to trigger by hand, so he adds `SELECT pg_sleep(10)` to the repo, and the request hangs, then comes back as a 500 with context deadline exceeded. A timeout you've watched fire is worth ten you've only configured.

## Who should watch

Go developers who know TDD in theory but have only ever applied it to katas, and anyone who wants to see Gin handlers tested without a live database. It is a long, code-heavy demo; have an editor open.

## Related Conf42 talks

- Mohammad Quanit on [test-driven development in Go](https://www.conf42.com/Golang_2023_Mohammad_Quanit_test_driven_development) at the same event.
- Francisco Daines on [testing 101](https://www.conf42.com/Golang_2022_Francisco_Daines_testing_101).
- Julien Breux on [testing with Testcontainers](https://www.conf42.com/Golang_2024_Julien_Breux_test_testcontainers_container), for when the mock isn't enough.

[Watch Ivan Pesenti's talk](https://www.conf42.com/Golang_2023_Ivan_Pesenti_complex_app_tdd)

[Watch the talk on YouTube](https://youtu.be/-ngNReCPRLE).

## Watch the talk

[Build a complex app with TDD](https://www.conf42.com/Golang_2023_Ivan_Pesenti_complex_app_tdd) at Conf42 Golang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
