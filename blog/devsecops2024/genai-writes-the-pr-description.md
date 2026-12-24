# Let the pull request write its own tests, docs and description

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/genai-writes-the-pr-description

In short: Julio Arruda at Conf42 DevSecOps 2024 on GenAI in DevOps workflows, from context-rich prompts to a pull request that adds its own tests and docs

Nobody reads the pull request description because nobody writes one. At Conf42 DevSecOps 2024, Julio Arruda, Microsoft MVP and GitHub Star, shows two places generative AI earns its keep in a DevOps workflow: inside the IDE, where GitHub Copilot fixes a SQL injection and explains unfamiliar code, and inside the pipeline, where opening a pull request triggers a GitHub Actions job that writes the unit tests, the documentation and the review summary.

Half the talk is a practical primer on prompting; the other half is demos.

## Why does the same question get two different answers?

Arruda calls prompt engineering an art rather than a recipe, and his reason is the one everyone learns the hard way. Julio Arruda said at Conf42 DevSecOps 2024: "If you change one thing, one small thing, if you include a comma in your prompt, your answer can be changed, entirely changed".

His demo makes the point with Copilot Chat. The first prompt asks how to structure an app that displays electric vehicle data, and gets a generic menu: MVC, MVVM, microservices, serverless, monolith. The second prompt says it is Express and TypeScript, a large project with more than 1,000 users online, Keycloak for authentication, deployed on Azure Kubernetes Service. Now the answer has a project layout, Keycloak integration code, routes for the vehicle data and container configuration. His summary: "Basically, good things in the prompting, good things out in the answer."

He also explains the system prompt, the set of rules a tool like Copilot adds before your question (be a code assistant, don't write vulnerable code, don't discuss politics), which is why your request and the tool's answer are never just your words in and the model's words out.

## Where does GenAI help across the SDLC?

He gives four reasons to use it: developer experience, productivity, learning, and more time for the business logic. The learning one comes with a personal story. He needed a VS Code extension in TypeScript, a language he had never written, and with Copilot explaining and suggesting code he shipped a working extension in two days.

Then he lists where it fits in the workflow:

- **Code creation**: the assistant in the IDE, the use everyone already knows.
- **Code review**: generating a detailed description of what a change does, change by change, so the approver doesn't have to read every line or call the author.
- **Documentation**: regenerating Markdown docs from the code on every change, so docs stop rotting after version one.
- **Test generation**: unit tests that follow your standards, and functional tests written in natural language that find the page fields themselves, so a renamed component doesn't break the suite.
- **Code correction**: fixing bugs and vulnerabilities, by hand in chat or in batch.

He adds modernisation, from COBOL to Java or from Java 8 to Java 21, as the next frontier.

## What does the IDE demo show?

A SAST tool has flagged a SQL injection in `User.java` in a project he doesn't know. He asks Copilot to explain the class, then to refactor it and fix the injection. Copilot swaps the statement for a prepared statement and explains each change. He notes that Copilot lets you switch models, with Claude 3.5 Sonnet, o1-mini and o1-preview in the picker. Then an SDLC assistant extension he helps build generates Markdown documentation for the class and a unit test file with mocks, asking whether to include existing tests as extra context.

## What happens when the pull request opens?

The second demo is the one to watch. He commits the fixed `User.java` to a new branch and opens a pull request on GitHub. That triggers a GitHub Actions pipeline that calls the assistant three times: update the unit tests for the changed implementation (some tests removed, others added), generate fresh documentation including a section on the vulnerabilities still present (password storage, exception handling), and post a review. The review is a summary of the change, a file-by-file explanation, recommendations specific to this change, and an explanation of the vulnerabilities, with examples.

It is a vendor-neutral idea even though he shows his own tools: any CI system that triggers on pull requests can do this.

## Who should watch?

Teams that use Copilot as autocomplete and want to see it in code review and documentation, and platform engineers thinking about AI steps in CI. Prompting experts can skip to the demos.

## Related Conf42 talks

- Peter De Tender on [Microsoft Copilot capabilities](https://www.conf42.com/Prompt_Engineering_2024_Peter_De_Tender_copilot_capabilities_microsoft) at Conf42 Prompt Engineering 2024.
- Sharon Barr on [GenAI dev tools for unit testing](https://www.conf42.com/JavaScript_2024_Sharon_Barr_63_genaidevtools_unittesting_automation) at Conf42 JavaScript 2024.
- Rajesh Lingam on [quality gates for GenAI](https://www.conf42.com/Feature_Flags_2026_Rajesh_Lingam_quality_gates_genai) at Conf42 Feature Flags 2026.

[Watch Julio Arruda's talk](https://www.conf42.com/DevSecOps_2024_Julio_Arruda_devops_workflows_genai)

[Watch the talk on YouTube](https://youtu.be/l5gaCV80lIM).

## Watch the talk

[Improving DevOps workflows with GenAI](https://www.conf42.com/DevSecOps_2024_Julio_Arruda_devops_workflows_genai) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
