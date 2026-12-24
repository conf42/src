# Turn your OpenAPI spec into tests and stubs, then skip integration testing

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/im2022/openapi-as-executable-contract

In short: Hari Krishnan (Polarizer Technologies) at Conf42 Incident Management 2022 on contract-driven development to catch API breaks before integration

A broken API contract is an incident that has already been written; it's just waiting for deployment. At Conf42 Incident Management 2022, Hari Krishnan, Founder and CEO of Polarizer Technologies, made the case for contract-driven development: treat the OpenAPI specification as an executable contract, generate provider tests and consumer stubs from it, and check two versions of the contract for backward compatibility before anyone writes code. The goal is to deploy microservices independently, with compatibility problems caught on a laptop or in CI rather than in a shared integration environment.

All the demos use Specmatic, an open source tool that reads OpenAPI (or WSDL) specs, so this is a tool-led talk as much as a methodology one.

## Why do hand-rolled mocks break integration?

His setup is the familiar one. A mobile app (the consumer) needs data from a backend (the provider). Waiting for the provider is sequential and slow, so the consumer team stands up a mock server. The trouble is that the mock only reflects the consumer's assumptions: maybe they send the product id as a string when the provider expects an integer, or expect name and price when the provider returns name and SKU. The provider, meanwhile, is built with no emulation of the consumer at all. Nobody finds out until both land in integration testing, which then gets blocked for everyone, or worse, until production.

Writing an OpenAPI spec reduces the ambiguity, but a spec only describes the API. Enforcing it is the part teams skip.

## Contract as test, on the provider side

He points Specmatic at an e-commerce spec (products and orders, CRUD operations) stored in a Git repo, and runs it against a Kotlin Spring Boot app through its JUnit support; the tool itself is a language-agnostic executable. Without writing a test, he gets twelve generated scenarios, one per operation, each sending a request built from the schema and validating the response. Hari Krishnan said at Conf42 Incident Management 2022: "That's money for nothing and tests for free."

Then the useful part. Happy paths are not where trouble lives; in his words, "Incidents do not happen in the happy path scenarios." Turning on generative tests for boundary conditions raises the count to 26 tests, and only 16 pass. One negative case sends a null to a field the spec says must not be null, and the app answers with a 500 Internal Server Error instead of a 400, because nobody wrote the null check. That's the kind of bug that becomes a production incident, found with zero lines of test code.

## Smart mocks, on the consumer side

For the consumer, a 30-40 line products spec becomes a local stub server with one command. Ask it for a product and it generates schema-valid strings for name and SKU; drop request/response JSON files into a products_data folder (named by convention after the spec) and it returns specific examples, such as The Mythical Man-Month for id 1.

The trick is that the stub validates your examples. When he edits an example to return name and price, the running stub rejects it immediately: price is not part of the contract. The wrong assumption from the opening story is caught before the mobile team builds against it. The same expectations can be set dynamically over HTTP for component tests, slotting into the arrange step the way Mockito does in a unit test.

## Is this change backward compatible?

Comparing two versions of a contract, no code involved, answers a pop quiz of escalating difficulty:

- **Adding a required request field**: obviously breaking, and the comparison says the new contract expects a key the old one didn't send.
- **Making an optional nullable field optional and non-nullable**: also breaking, since old clients may still send null - less obvious, and flagged correctly.
- **Making fields of a shared address schema optional**, when that schema appears in requests and responses, at several levels of nesting, and possibly across files via remote references: he admits he can't work that one out in his head, which is the point of having a tool do it.

## Keep the contract in one repo

All of that falls apart if the provider updates the wrong file or the consumer builds against an old spec someone emailed. So the specs live in a central contract repository under version control, with pull requests, linting (he mentions Stoplight Spectral) and an automated backward-compatibility check against the previous version before merge. In each service's CI, consumers run component tests against the contract stub, and providers run contract tests before their component tests. When both pass, deploying to integration should be uneventful.

## Who should watch

Teams with many services whose shared integration environment is permanently red, and tech leads who own API versioning. You'll want basic OpenAPI knowledge; contract-testing experience helps but isn't required.

Related talks: [Navendu Pottekkat on SRE best practices for API design](https://www.conf42.com/Site_Reliability_Engineering_2022_Navendu_Pottekkat_sre_best_practices_api_design), [Barkatul Mujauddin on API testing](https://www.conf42.com/Cloud_Native_2023_Barkatul_Mujauddin_api_testing), and [Prathamesh Sonpatki on policies and contracts in distributed systems](https://www.conf42.com/Site_Reliability_Engineering_2023_Prathamesh_Sonpatki_policies_contracts_distributed_systems).

[Watch Hari Krishnan's talk](https://www.conf42.com/Incident_Management_2022_Hari_Krishnan_contract_driven_development_microservices)

[Watch the talk on YouTube](https://youtu.be/vBwzEpnQ7To).

## Watch the talk

[Contract Driven Development - Deploying your MicroServices independently without integration testing](https://www.conf42.com/Incident_Management_2022_Hari_Krishnan_contract_driven_development_microservices) at Conf42 Incident Management 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
