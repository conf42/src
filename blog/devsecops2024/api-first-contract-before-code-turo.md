# At Turo, the API contract comes before the code

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/api-first-contract-before-code-turo

In short: Nikhil Bharadwaj Ramashasthri (Turo) at Conf42 DevSecOps 2024 on API-first development with OpenAPI 3.0, stakeholders in the design room and strict versioning

Most API scope arguments happen after the endpoint ships, when the mobile team discovers what the backend meant. Nikhil Bharadwaj Ramashasthri, Staff Software Engineer at Turo, used his Conf42 DevSecOps 2024 talk to explain how Turo moved that argument to the start: define the API contract with the people who will consume it, then implement, then test and deploy. His teams report 29% higher developer satisfaction and a 35% higher API adoption rate since.

It is a short talk, under ten minutes, and works best as a field report on adopting API-first rather than a tutorial. The abstract's promise of real-world examples from Uber and GitHub amounts to a mention in the use cases and the conclusion.

## What problem pushed Turo to API-first?

Scope. He describes Turo struggling with the explicit versus implicit scope of an API when the backend team didn't understand what third-party clients, frontend developers or mobile developers actually needed. The lesson they took: the stakeholders using an API define its scope.

So the backend team started inviting those stakeholders into API design brainstorming, which closed a lot of loose ends. The pattern that came out of it is three steps: define the API contract, implement it, test and deploy.

He also cites a 2023 Postman survey in which 67% of developers expected to spend more time on API work, which is the economic case for getting the contract right early.

## What goes into the contract?

The producer side defines the endpoints and the request and response structures together with stakeholders, sometimes with mocked data so consumers can start before the implementation exists. The principles on top: loose coupling and modularity so components scale and change independently, abstraction and encapsulation so internals can change without consumers noticing, and consumer-driven design.

For the format, Turo uses OpenAPI 3.0. He compares it with RAML 1.0 and the Markdown-based API Blueprint: OpenAPI supports both YAML and JSON and has extensive code generation, where the others are limited. The tools around it are Stoplight, SwaggerHub and Postman for design, Postman, SoapUI and Prism for testing and mocking, and Swagger UI for documentation. Swagger UI is where his teams explicitly agreed on things like HTTP error code responses, which is exactly the detail that otherwise gets decided by whoever writes the handler.

## Where does security come in?

Mostly through process. The challenges he lists are a steep learning curve, version management with backward compatibility, and API vulnerabilities. Turo handled the first with breakout sessions and training on Swagger and OpenAPI, the second by following versioning policies strictly (URL versioning is the example strategy), and the third with API gateways and regular audits.

The best practices round it out:

- Design APIs with the intention of future-proofing them, for reuse and extension.
- Implement robust error handling and validation; it improves both reliability and security.
- Keep documentation current (Stripe is his example of doing it well).
- Involve stakeholders early and gather feedback.
- Version effectively so transitions are smooth.

## Did the developers like it?

That is the most telling line in the talk: after a few projects, "our developers are never going back to code first approach," Nikhil Bharadwaj Ramashasthri said at Conf42 DevSecOps 2024. Beyond the satisfaction and adoption figures, he credits API-first with parallel development (frontend and backend working against the same contract at once) and shorter time to market. Use cases he sees for it include independently scaling microservices, headless CMSs, integration platforms, mobile apps like Turo's, and IoT ecosystems such as Philips Hue.

## Who should watch

Backend leads whose frontend and mobile teams keep discovering API changes in production, and anyone making the case for OpenAPI-first to a team that writes the spec after the code. Ten minutes is a cheap price for the Turo story.

## Related Conf42 talks

- Arlemi Turpault on [winning friends with API-first](https://www.conf42.com/Chaos_Engineering_2022_Arlemi_Turpault_how_to_win_friends_and_influence_people_with_api_first) at Conf42 Chaos Engineering 2022.
- Navendu Pottekkat on [SRE best practices for API design](https://www.conf42.com/Site_Reliability_Engineering_2022_Navendu_Pottekkat_sre_best_practices_api_design) at Conf42 SRE 2022.
- Santosh Nikhil Kumar on [API design for scalable distributed systems](https://www.conf42.com/Python_2024_Santosh_Nikhil_Kumar_api_design_scalable_distributed_systems) at Conf42 Python 2024.

[Watch Nikhil Bharadwaj Ramashasthri's talk](https://www.conf42.com/DevSecOps_2024_Nikhil_Bharadwaj_Ramashasthri_api_development_scalable)

[Watch the talk on YouTube](https://youtu.be/pa-mzfFHkV8).

## Watch the talk

[API-First Development: Building Scalable, Secure, and Future-Ready Systems](https://www.conf42.com/DevSecOps_2024_Nikhil_Bharadwaj_Ramashasthri_api_development_scalable) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
