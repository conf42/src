# Your test framework deserves upgrades too, so move to JUnit 5

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/enterprise2021/upgrade-junit-5-skip-vintage

In short: Jonathan Meek (The Home Depot) at Conf42 Enterprise Software 2021 on migrating a Spring Boot app from JUnit 4 to JUnit 5 without JUnit Vintage

Teams argue for hours about how often to upgrade dependencies and the JVM, then leave the test framework untouched for years. At Conf42 Enterprise Software 2021, Jonathan Meek, software developer at The Home Depot, argues that's backwards for anyone practising TDD, then live-migrates a small Spring Boot app from JUnit 4 to JUnit 5 and adds two features worth the move.

## Why do test frameworks get left behind?

"Test frameworks are usually the last thing to be upgraded," Jonathan Meek said at Conf42 Enterprise Software 2021.

His reasoning: we want things to keep working, and nobody wants to touch the ancient code. But the test framework is the tool that tells you the software works as intended, and in TDD it's the first thing you touch. He also points out that conference programmes are full of talks on moving past Java 8 and very few on moving test frameworks.

## Is it just a dependency swap?

No. JUnit 5 is a reorganisation into three projects: the JUnit Platform (including the test engine API), JUnit Jupiter (the implementation you write tests against) and JUnit Vintage (which runs JUnit 3 and 4 tests on the new platform).

Can't you just use Vintage? You could, he says, but it kicks the problem down the road, and in his experience it hasn't worked well: tests fail or behave oddly. Better to make the changes.

The annotation renames are the first thing you'll touch, and he thinks they're clearer:

- `@BeforeClass` becomes `@BeforeAll`, `@Before` becomes `@BeforeEach`, `@After` becomes `@AfterEach`.
- `@Ignore` becomes `@Disabled` (his favourite).
- Imports move to the Jupiter packages, and `Assert` becomes `Assertions`.

## The Spring Boot recipe

Prerequisites: Java 8 or higher and Spring Framework 5 or higher; JUnit 5 became the default in Spring Boot 2.4, which is what he uses. Then:

- `@RunWith(SpringRunner.class)` becomes `@ExtendWith(SpringExtension.class)`.
- `MockitoJUnitRunner` becomes `MockitoExtension`.
- You can now stack several extensions, where JUnit 4 let you pick a single runner. He used exactly that recently to add the Mockito extension to a Spring test.

## Watching it break, then pass

The demo app is a coffee REST API backed by an H2 in-memory database, with endpoints for all coffees, a coffee by ID, and the best-rated coffee, tested with MockMvc. He runs the Maven build first to prove all nine tests pass, bumps Spring Boot to 2.4, and lets the IDE complain.

The controller test needs mostly import and annotation changes. The service test hits the one real semantic change: JUnit 4's `expected` attribute on `@Test` is gone. Instead you call `assertThrows` with the exception class and a lambda that runs the code under test. A bonus he points out: the unused-variable warning on the call goes away, because the call now has a purpose.

## The two features worth the move

`@DisplayName` gives tests a human-readable name. His team used to encode should-do-this-when-that patterns into method names; now a scrum master or a newcomer can read the test report and see what failed. He labels a controller test with the endpoint, HTTP method and expected 200.

`@ParameterizedTest` with `@CsvFileSource` runs one test per row of a CSV file in the test resources folder, with columns matching the method parameters (mismatch them and JUnit tells you). His single-coffee lookup test grows from one case to three, and the suite from nine tests to 11.

## Who should watch

Teams still on JUnit 4 in Spring Boot, especially anyone tempted to leave Vintage in place forever. It's a practical walkthrough, and the code is on his GitHub.

## Related Conf42 talks

- Catalin Tudose on [BDD with JUnit 5 and Cucumber](https://www.conf42.com/Enterprise_Software_2021_Catalin_Tudose_bdd_junit_5_cucumber) at the same event.
- Rafał Leszko on [mutation testing with PIT](https://www.conf42.com/Enterprise_Software_2021_Rafa_Leszko_mutation_testing_pit).
- John Fletcher and Manuel Wessner on [Chaos Monkey for Spring Boot](https://www.conf42.com/Chaos_Engineering_2020_John_Fletcher_Manuel_Wessner_chaos_monkey_for_spring_boot).

[Watch Jonathan Meek's talk](https://www.conf42.com/Enterprise_Software_2021_Jonathan_Meek_junit_4_junit_5)

[Watch the talk on YouTube](https://youtu.be/zUPZRUlVnYY).

## Watch the talk

[Making the Jump to JUnit 5: A walkthrough of migrating code from JUnit 4 to JUnit 5](https://www.conf42.com/Enterprise_Software_2021_Jonathan_Meek_junit_4_junit_5) at Conf42 Enterprise Software 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
