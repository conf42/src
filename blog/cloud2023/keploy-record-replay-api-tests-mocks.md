# Record production traffic, replay it as API tests with the DB mocked

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/keploy-record-replay-api-tests-mocks

In short: Barkatul Mujauddin (Keploy) at Conf42 Cloud Native 2023 on turning recorded API calls into tests, with database responses captured as mocks

Record-and-replay testing sounds like free coverage until the replayed request asks for a user who doesn't exist in your test database. At Conf42 Cloud Native 2023, Barkatul Mujauddin, DevRel Intern at Keploy, walked through why plain record-replay is expensive and flaky, how capturing the database's answers alongside each request fixes the state problem, and demoed Keploy doing exactly that for a Java app on Postgres.

Honest scope: the abstract promises a broad tour of API testing types and test-writing tips, but the talk is mostly one approach, record-replay with dependency mocking, followed by a demo of the speaker's company's open source tool.

## Why do teams under-test their APIs?

His diagnosis is short: strict timelines. Limited time means limited testing, which means regressions. What would actually help is three things: real-world functional tests, tests that are easy to create and update without hand-writing them, and test infrastructure that sets itself up.

## Why does plain record-replay hurt?

The classic version: capture user traffic hitting version 1 in production, set up a shadow or snapshot database in a non-production environment, replay the traffic against version 2 and compare responses. The upsides he credits are real. It is low code, coverage is high because you exercise every flow users actually take, and you discover user flows nobody coded for on purpose.

The downsides are why few teams keep it running. Snapshot databases are expensive and need regular refreshes, the comparison layer is work, and the dependency state (databases, internal and external APIs) makes tests flaky. That makes it, in his words, fine for load and stress testing but "not suitable for functional testing", Barkatul Mujauddin said at Conf42 Cloud Native 2023: when one API breaks, many recorded calls fail and you debug each one. Writes are tricky too.

## The fix is a virtual database

The step he proposes: if you are already recording API requests and responses, record the database queries and their responses too, and package them with the test case. His example is a `getGames` call for user Thomson that returns cricket, volleyball, carrom and boxing in production. Replay it in a test environment where Thomson doesn't exist and the app answers that the user was not found. Replay it with the captured MongoDB response served as a mock and you get the same four sports, every time.

That trade has its own costs, which he lists: you need support for every kind of dependency your app talks to, and the mocks are brittle when your API schema changes, so you re-record. In return you don't replicate a whole database, and storing just the query data is cheap.

## What does the demo show?

Keploy, as he describes it, converts API calls into test cases, mocks external dependencies automatically and detects noise. The demo uses a Java employee-management sample doing CRUD against Postgres:

1. Add the Keploy dependency and middleware, download the agent JAR from Maven Central and pass it as a `-javaagent` VM option.
2. Set the Keploy mode environment variable to record, with denoise on so timestamps and random values don't break comparisons.
3. Make a POST to add an employee and a GET to fetch it; each produces a test case with request, response and the captured Postgres query as a mock.
4. Switch to test mode and run: both pass.
5. Break the code by changing the queried field from the first name to `name`, stop Postgres entirely, and run again. The tests still run without the database, because the mocks stand in for it, and one fails with a null first name, which is exactly the regression you want caught.

That last step is the best minute of the talk.

## Who should watch

Backend developers who have no API regression suite and no time to write one, and teams who tried snapshot-database replay and gave up. If you want a survey of contract testing, fuzzing or test design, this isn't it.

## Related Conf42 talks

- Manuel de la Pena on [delightful integration tests in Go with Testcontainers](https://www.conf42.com/Golang_2025_Manuel_de_la_Pena_testing_go_integration) at Conf42 Golang 2025.
- Natalie Lunbeck on [end-to-end tests before merge](https://www.conf42.com/DevOps_2024_Natalie_Lunbeck_e2e_test_merge).
- Ricardo Castro on [why CI/CD is more than build and deploy automation](https://www.conf42.com/Cloud_Native_2023_Ricardo_Castro_cicd_builddeploy_automation), also at Conf42 Cloud Native 2023.

[Watch Barkatul Mujauddin's talk](https://www.conf42.com/Cloud_Native_2023_Barkatul_Mujauddin_api_testing)

[Watch the talk on YouTube](https://youtu.be/GLoYj_Htm-A).

## Watch the talk

[API Testing Made Easy](https://www.conf42.com/Cloud_Native_2023_Barkatul_Mujauddin_api_testing) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
