# Cucumber turns your JUnit 5 nested tests into plain English, and shorter

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/enterprise2021/bdd-cucumber-shorter-tests-junit-5

In short: Catalin Tudose (Luxoft) at Conf42 Enterprise Software 2021 on moving JUnit 5 tests to Cucumber and Gherkin so the business can read them

TDD tells you the code works. It doesn't tell you the code does what the business asked for. At Conf42 Enterprise Software 2021, Catalin Tudose, Java and web technologies expert at Luxoft and author of JUnit in Action (third edition), takes one small flight management app, tests it with plain JUnit 5, then rewrites the same tests in Cucumber. The Cucumber version reads like a spec and ends up shorter.

It's a hands-on demo, not a theory lecture, and a good first look at BDD for a Java developer who already lives in JUnit.

## What is wrong with plain TDD?

Nothing, Tudose argues, except where it points your attention. TDD tests are tightly coupled to the implementation: to write them you need to know what the method or class does inside, and the business goals drift out of view. His one-line summary is the one to keep.

"if TDD is making sure that you are doing the things right, BDD is making sure that you are doing the right thing," Catalin Tudose said at Conf42 Enterprise Software 2021.

BDD also gives business analysts and developers one shared artefact to argue over, instead of a requirements doc on one side and test code on the other.

## The demo app has just enough business logic

The vehicle is an airline with economy and business flights and regular and VIP passengers. The rules are small but fiddly: anyone can join an economy flight, only VIPs can join a business flight, a VIP on an economy flight can never be removed, and nobody can be added to the same flight twice. Later a bonus policy joins in: VIP passengers earn mileage divided by 10 in points, regular ones mileage divided by 20.

## JUnit 5 already gets you halfway

Before any Cucumber appears, Tudose shows how far JUnit 5 alone goes. Nested test classes (an airport test containing economy and business flight tests, each containing regular and VIP passenger tests) plus `@DisplayName` produce a test report you can read as given/when/then sentences. He also makes the case for `assertAll`: with a run of plain `assertEquals` calls, the first failure hides every assertion after it, while `assertAll` runs them all and reports every failure.

## Cucumber flattens the tree

Then the same policy moves into a Gherkin feature file: a feature, scenarios, and `Given`/`When`/`Then` steps in plain English. Each step maps to a Java method annotated with the matching Cucumber annotation, a small runner class points Cucumber at the features folder on the classpath, and the nesting disappears. All step methods sit at the same level, and a step repeated across scenarios is implemented once.

The payoff he measures is concrete: the Cucumber test class is about 157 lines against 207 for the nested JUnit 5 version, for the same behaviour.

Tudose is also clear that the three annotations carry no semantic difference for Cucumber. They exist so a reader knows which line is a precondition, which is an action and which is a consequence.

## The IntelliJ plugin writes your step skeletons

With the Cucumber for Java and Gherkin plugins installed in IntelliJ IDEA, you can run a feature file directly (six scenarios and 22 steps in the passenger policy) and get instant feedback. Delete a step implementation and the plugin highlights the orphaned line; run the feature and Cucumber prints a ready-to-paste method snippet for the missing step. That is the BDD loop in practice: write the sentence, let the tool hand you the stub, fill in the Java.

## Scenario outlines cover the parameterised case

For the bonus policy he uses scenario outlines: parameterised steps with an examples table underneath. Four columns map one-to-one to the method parameters (through regular expressions in the step annotations), and five rows mean each outline runs five times. Two outlines, regular and VIP, give ten scenarios and 30 steps from a few lines of Gherkin.

## Who should watch

Java developers who write good JUnit tests but find the business never reads them, and teams curious whether Cucumber is worth the extra moving part. If you already run Cucumber in CI, this is a refresher; if you're on JUnit 4, watch the migration talk below first.

## Related Conf42 talks

- Jonathan Meek on [migrating from JUnit 4 to JUnit 5](https://www.conf42.com/Enterprise_Software_2021_Jonathan_Meek_junit_4_junit_5) at the same event.
- Rafał Leszko on [mutation testing with PIT](https://www.conf42.com/Enterprise_Software_2021_Rafa_Leszko_mutation_testing_pit), for checking whether your tests catch anything.

[Watch Catalin Tudose's talk](https://www.conf42.com/Enterprise_Software_2021_Catalin_Tudose_bdd_junit_5_cucumber)

[Watch the talk on YouTube](https://youtu.be/6KXGJKx4WcM).

## Watch the talk

[BDD with JUnit 5 and Cucumber](https://www.conf42.com/Enterprise_Software_2021_Catalin_Tudose_bdd_junit_5_cucumber) at Conf42 Enterprise Software 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
