# Let AI write your unit tests, then let mutants check them

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/js2024/ai-unit-tests-then-mutation-test-them

In short: Sharon Barr (Early) at Conf42 JavaScript 2024 on generating unit tests with an AI assistant versus an AI agent, and mutation testing the result

Most developers would rather write the feature than the test for it, and generative AI tools are now good enough to take that second job off their plate. At Conf42 JavaScript 2024, Sharon Barr, co-founder and CEO of Early, generated Jest unit tests for the same user service twice, once with the Cursor assistant and once with Early's own test-generation agent, then used Stryker mutation testing to show that 100% coverage is not the finish line.

Honest scope: Barr is a founder demoing the company's own product next to a general-purpose competitor. The comparison is useful anyway, and the mutation-testing section stands on its own whatever tool wrote the tests.

## Why bother with unit tests at all?

Barr opens with the CrowdStrike outage: an array out-of-bounds read, a null pointer exception, a blue screen of death, and $5.4bn in losses by one report, with Delta Air Lines alone losing $500M. The cost of a bug climbs steeply the further it travels from the keyboard, and unit tests are the cheapest place to catch it.

The time split Barr cites from developer studies makes the same point from the other side: roughly 38% of developer time goes on test code and testing-related work, from writing tests to maintaining them to debugging. People are already paying for testing; the question is whether they spend that time well.

Henry Ford's faster-horses line frames the pitch. Writing tests by hand is the horse; generating them automatically is the car, and the interesting question is what you can do with a car that you couldn't with a horse.

## Assistant or agent: what is the difference in practice?

The demo method is small: `checkMaxNumberOfUsers` throws if a user count exceeds a configured maximum. Ask Cursor to generate happy-path and edge-case tests, apply them to a new file, and the suggestions don't compile at first. Wrong object properties, a `number` where a `bigint` belongs, a missing decimal import. Each error gets a quick fix with AI, one at a time, and some tests still fail on dependencies.

Early runs as an IDE extension that lists files, classes and methods with coverage at the method level. Generate tests for the same method and it adds mocks, groups happy-path and edge-case tests, and suggests documentation and a code improvement (cache the max-users value to save database calls) along the way. Three methods reach 100% coverage. A few tests come back red, and Barr points out that a red generated test is sometimes a broken test and sometimes a real bug.

The framing: an assistant answers question by question until you're satisfied, while an agent takes over a whole task, loops with the LLM on its own and hands back a working result. As Sharon Barr said at Conf42 JavaScript 2024 about finishing an agent's output with an assistant: "It's trying to complete something that started at 90%, not 50%."

## Where does generation fit in the workflow?

Four use cases: continuous testing during development, testing a pull request thoroughly before submitting it, testing private methods (make one public, generate tests, make it private again) and test-driven development done differently. In the TDD flow Barr starts from a bare method signature, generates basic red tests, writes fuller documentation so the next round gets specific (return 404 if the project is not found), then implements happy path and edge cases until four tests go green at full coverage.

## Who tests the tests?

The best part of the talk. As Sharon Barr said at Conf42 JavaScript 2024: "high coverage does not necessarily mean high quality." Mutation testing injects small changes into your code and expects your tests to fail; every mutant that survives marks code your tests don't really check.

Barr runs Stryker on the user service. With the full generated suite (100% coverage) the mutation score is 96.55%, with only one mutant surviving. Then three tests get deleted. Coverage still looks respectable at 84%, but the mutation score falls to 51.72%. That gap is the argument for running mutation testing on any suite, generated or not. One practical catch from the demo: red tests have to be fixed or skipped before Stryker will run.

## Who should watch

Teams weighing AI test generation who want to see the rough edges of a general assistant next to a dedicated agent, and anyone who still treats a coverage percentage as proof. Skip the middle if you have seen Cursor before; don't skip the Stryker part.

## Related Conf42 talks

- Joe Skeen on [falling in love with unit testing](https://www.conf42.com/DevOps_2024_Joe_Skeen_love_unit_testing).
- Rafal Leszko on [mutation testing with PIT](https://www.conf42.com/Enterprise_Software_2021_Rafa_Leszko_mutation_testing_pit).
- Prakash Ojha on [AI-enhanced code review in JavaScript](https://www.conf42.com/JavaScript_2024_Prakash_Ojha_49_aicodereview_automation), at the same event.

[Watch Sharon Barr's talk](https://www.conf42.com/JavaScript_2024_Sharon_Barr_63_genaidevtools_unittesting_automation)

[Watch the talk on YouTube](https://youtu.be/MsT_CCSlGJ0).

## Watch the talk

[Who likes unit testing? You code, let GenAI DevTools worry about the test](https://www.conf42.com/JavaScript_2024_Sharon_Barr_63_genaidevtools_unittesting_automation) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
