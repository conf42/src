# The backend changed the API again, so sign a contract first

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/openapi-contracts-stop-surprise-api-changes

In short: Julio Cesar Abalde Reyes (Sngular) at Conf42 JavaScript 2022 on API-first OpenAPI contracts and Node.js tools for codegen and mock servers

Every frontend team knows the sprint-end surprise: the backend renamed a field, nobody told you, and the integration day turns into a hunt. At Conf42 JavaScript 2022, Julio Cesar Abalde Reyes, head frontend developer at Sngular, argues that the fix is an agreed OpenAPI contract before anyone writes code, and shows two Node.js command-line tools his team built so frontend developers can work from that contract without installing a Java toolchain.

"The problem is not usually a technology problem, it's a communication problem," Julio Cesar Abalde Reyes said at Conf42 JavaScript 2022.

It is a short talk with a quick demo, best taken as a pitch for the API-first workflow plus a look at open source tools from the Sngular team.

## What goes wrong without a contract?

He names two pains. The first is waiting: until the API exists, the frontend either writes its own mocks, which usually drift from the final API and cost extra work at integration, or waits and blocks the whole team. Waiting also means you discover design gaps late, when the API lands and the UI needs something it doesn't provide. The second is the silent change: a difference in the API, now or months later, can break the frontend, and if nobody catches it early it surfaces at integration time with the whole team under stress.

## How does API first fix it?

The two teams negotiate the API signature until they agree. From then on, both sides build in parallel against the same contract, the API is designed and documented up front, and the risk drops because everyone must honour it. A team that changes the API without telling the other breaks the build before integration, especially once the checks run in the CI/CD pipeline.

The contract format is an OpenAPI specification file (formerly Swagger): endpoints and methods, parameters, input and output schemas, authentication, plus contact and licence details.

## Why build new tools?

Contract tools already exist, he notes, citing Spring Cloud Contract and Pact, but almost all of them run on the JVM. Asking frontend developers to install the Java world to read a YAML file is a non-starter, so the team wrote the tools in Node.js, which every frontend machine already has.

## What do the tools do?

**openapi-nodejs-cli**, published on npm as `@corunet/openapi-nodejs-cli`, reads a spec and generates client code, an Express server skeleton and interfaces for the schemas, in JavaScript or TypeScript, with Angular service files as an option. In the demo the generated server endpoints simply throw a not-implemented error, ready for your database code; the client and interfaces mean both sides speak the same types.

**openapi-contracts-nodejs-cli**, still in development at the time, does two jobs. First, it launches a mock server straight from the spec as soon as the contract is signed: in the demo it reads the routes and starts in memory in about two seconds, and Postman calls return list and single-item responses. POST and PUT bodies are validated against the spec, so a missing mandatory field returns an error naming the key, and an extra field not in the spec is rejected too. Second, it will validate a real API server against the contract, so drift shows up in the development flow instead of at integration.

## Who should watch

Frontend leads who keep getting burned by unannounced backend changes, and teams that want contract testing but have no JVM in their JavaScript workflow. Don't expect a deep comparison with Pact or a production case study; the value is the workflow and a starting point in the team's GitHub repositories.

## Related Conf42 talks

- Arlemi Turpault on [winning friends with API first](https://www.conf42.com/Chaos_Engineering_2022_Arlemi_Turpault_how_to_win_friends_and_influence_people_with_api_first) at Conf42 Chaos Engineering 2022.
- Daniele Fontani and Daniele Ciulli on [developing your APIs without a backend](https://www.conf42.com/JavaScript_2023_Daniele_Fontani_Daniele_Ciulli_frontend_unchained_develop_apis) at Conf42 JavaScript 2023.
- Navendu Pottekkat on [SRE best practices for API design](https://www.conf42.com/Site_Reliability_Engineering_2022_Navendu_Pottekkat_sre_best_practices_api_design) at Conf42 SRE 2022.

[Watch Julio Cesar Abalde Reyes's talk](https://www.conf42.com/JavaScript_2022_Julio_Cesar_Abalde_Reyes_changing_api_problem)

[Watch the talk on YouTube](https://youtu.be/5fpkIDuzCFQ).

## Watch the talk

[The changing API problem](https://www.conf42.com/JavaScript_2022_Julio_Cesar_Abalde_Reyes_changing_api_problem) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
