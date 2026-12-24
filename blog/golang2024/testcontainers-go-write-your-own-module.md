# Testcontainers in Go, then a module of your own in one function

Conf42 Blog, 2026-12-15. https://www.conf42.com/blog/golang2024/testcontainers-go-write-your-own-module

In short: Julien Breux (Google Cloud) at Conf42 Golang 2024 on testing Go code against real Redis, Microcks mocks and a homemade Nginx Testcontainers module

If your integration tests start with a reminder to run Redis on your laptop first, they are not really tests yet. At Conf42 Golang 2024, Julien Breux, Kubernetes and Serverless specialist at Google Cloud, shows how Testcontainers for Go replaces that sticky note with code: start the dependency from the test, point the client at it, assert, clean up. Then he goes one step further and writes his own Testcontainers module in a single function.

It is a short, demo-only talk: a terminal, an editor and three examples that get progressively more interesting.

## What problem does Testcontainers solve?

Julien's pitch is simple. "Test containers is a framework that makes testing the dependencies of your backend application really easy," Julien Breux said at Conf42 Golang 2024. The important part for him is that everything is written in the language you already use, so the setup lives next to the test instead of in a Compose file someone forgot to update. Containers bring the rest: they are easy to ship, immutable and identical on every machine.

His starting point is a deliberately retro visitor counter, an HTTP server that increments a key in Redis on every request. Testing it by hand means running Redis in the background, starting the app and curling it. It works, and it is exactly the kind of setup that breaks in CI.

## How much code does a real Redis in a test take?

One line, more or less. Testcontainers ships ready-made modules (Redis, MongoDB and plenty more, browsable per language on the project's site), and the Redis module's run function starts the container without even asking for an image name, which is optional. The test grabs the container's endpoint, builds a Redis client on it and calls the same increment function the app uses. Julien's tip: seed the counter with a value you pick, say 20, so the assertion proves the increment happened rather than matching a default.

Swap Redis for MongoDB and the pattern stays the same, because a module exists for that too.

## What about the service you call over HTTP?

The second example is a microservice that calls the first one. Running twenty real services to test one is how test suites die, so Julien brings in Microcks, which mocks APIs from their OpenAPI description and keeps the contract between services honest. The Microcks container loads the counter API spec as its main artifact (with a small script that generates the incrementing response), the test asks it for the REST mock endpoint, and the client code under test talks to the mock as if it were the real service. testify's require keeps the error checks short.

Two projects in one video, as he puts it, because both have earned a place in his everyday toolbox.

## How do you write your own module?

This is the part worth the click. Since it was late and, in his words, his imagination was limited, Julien builds an Nginx module. The convention: declare a Go package with a run container function that takes a context and a list of customizers (options). Inside, build a container request with the image and exposed ports, wrap it in a generic container request with started set to true, and create a generic container. Leave started out and your users get a container that never comes up, which is a fun bug to debug at 6pm.

The module then reads the host and mapped port and builds the URI. He adds one custom option that replaces Nginx's default index file with your own, so the test can serve a page containing the word conf42, fetch it and compare. The first run fails on purpose, BDD style, then passes once the expected value is fixed. The test also registers the container cleanup.

The takeaway is that a module is not magic: it is a thin, typed wrapper over generic containers, so wrapping your own internal dependency for the rest of the team is an afternoon's work.

## Who should watch?

Go developers whose integration tests depend on a shared database or a teammate's goodwill, and anyone who has heard of Testcontainers but never tried it. If you already use it daily, jump to the custom module part. Julien's code is on GitHub at [JulienBreux/conf42-2024](https://github.com/JulienBreux/conf42-2024).

## Related Conf42 talks

- Manuel de la Peña on [integration testing in Go with Dockerized services](https://www.conf42.com/Golang_2025_Manuel_de_la_Pena_testing_go_integration) at Conf42 Golang 2025.
- Nikolay Kuznetsov on [testing Go services](https://www.conf42.com/Golang_2025_Nikolay_Kuznetsov_testing_go_services).
- Mohammad Quanit on [test-driven development in Go](https://www.conf42.com/Golang_2023_Mohammad_Quanit_test_driven_development).

[Watch Julien Breux's talk](https://www.conf42.com/Golang_2024_Julien_Breux_test_testcontainers_container)

[Watch the talk on YouTube](https://youtu.be/BkPDbFEMmbs).

## Watch the talk

[How to test your code with Testcontainers in Go, and create your first test container](https://www.conf42.com/Golang_2024_Julien_Breux_test_testcontainers_container) at Conf42 Golang 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
