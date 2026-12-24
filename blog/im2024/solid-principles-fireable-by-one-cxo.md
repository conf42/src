# A class should be fireable by exactly one executive

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/im2024/solid-principles-fireable-by-one-cxo

In short: Arpit Gaur (Microsoft) at Conf42 Incident Management 2024 on SOLID principles as loose-coupling rules for any code, not just OOP, with C# examples

How small is a single responsibility, exactly? Arpit Gaur, Principal Engineer at Microsoft, has a test you won't forget: a class should only be fireable by one C-level executive. At Conf42 Incident Management 2024 he walked through all five SOLID principles with C# examples, argued that they are general loose-coupling rules rather than an object-oriented thing, and showed an anonymised e-commerce refactor where adopting them cut the bug count by 40%.

It is a classic, well-paced refresher with memorable analogies, aimed at engineers who know the acronym and want it to stick.

## Who is the code for?

His starting point: machines have become fast and efficient, so readability is the real constraint. "We are not writing the code for machines," Arpit Gaur said at Conf42 Incident Management 2024. We are writing it for teammates and for our future selves two to six months from now, so a change in one component must not break something five steps down the control flow.

He credits the principles to Robert C. Martin (Uncle Bob) and the acronym to Michael Feathers, and repeats throughout that they apply to functions, modules, classes and services alike.

## S and O - one boss, and new shapes without surgery

The single responsibility example is an Employee class that calculates pay, saves to the database and generates reports. Pay belongs to the CFO, persistence to the CTO, reporting to the CEO or COO: three executives who could fire you over one class. The fix splits it into Employee, EmployeeRepository and ReportGenerator, each doing one job well. The hard part, he admits, is choosing the granularity, and the executive test is his heuristic.

For open/closed, an AreaCalculator with overloads for rectangle and circle has to be modified for every new shape, because a triangle's base and height mean nothing to it. Put a calculate-area method on an IShape interface and a triangle becomes a new class, with the risk of breaking existing features close to zero.

## L - the square is not a rectangle, at least not in code

The Liskov example is the classic square that overrides a rectangle's width and height setters, which quietly breaks any code expecting a rectangle. His analogy is the best line in the talk: when a couple divorces, their lawyers are not getting divorced themselves. Classes are representatives of real-world things, and the relationship between a real square and a real rectangle doesn't have to hold between their classes. Make both implement IShape with their own dimensions, and swapping one for the other returns the right area instead of a surprise.

## I and D - robots don't eat, and engines don't weld to chassis

Interface segregation: a robot worker forced to implement a human IWorker interface with work, eat and sleep ends up with not-implemented exceptions and awkward tests. Split into Workable, Eatable and Sleepable, and the robot implements only what it does. He points out that Java has spent roughly the last decade splitting its own big interfaces into smaller ones.

Dependency inversion: a CustomerService that depends directly on a SqlCustomerRepository has to be opened up the day you move to DynamoDB, MongoDB or Cassandra. Depend on an ICustomerRepository instead and the new database is a new class. His analogies are an IDE that shouldn't crash because one small vendor's plugin has a bug, and an engine connected to the chassis through standard cables rather than welded in.

## Does it pay off in production?

His case study is an e-commerce platform that started as a small monolith selling books on the internet, anonymised from his decade at Amazon. Tight coupling made changes risky and caused outages, and developers stopped refactoring for fear of breaking things. The refactor applied each principle: SRP to split product catalog, order management and payment processing, OCP for pluggable payment gateways (cards, bank transfers, one-time cards, cash on delivery, per country), DIP to decouple business logic from the move from Oracle SQL to in-house SQL and NoSQL stores. The slides give the results: bug count down 40%, new feature development time down 30%, and better developer morale.

He then maps SOLID onto the cloud: small Lambda or Azure Functions doing one job, easier unit tests, a better fit for TDD and safer CI/CD.

## When not to use it

His pitfalls section is worth the price of admission. Don't force SOLID into everything, and if a simple codebase gives you no trouble, leave it alone. "Don't fix what isn't broken," he says, and don't build ten interfaces for ten classes around a function that will never change. Tech debt can't be avoided, only kept low.

## Who should watch

Mid-level engineers who want SOLID explained with examples they can repeat in a code review, and seniors looking for better analogies for their juniors. Those who already teach SOLID will mostly come away with the CXO test and the divorce lawyers.

## Related Conf42 talks

- Karan Balkar on [clean code](https://www.conf42.com/JavaScript_2021_Karan_Balkar_Clean_code) at Conf42 JavaScript 2021.
- Luca Mezzalira on [hexagonal architecture with serverless](https://www.conf42.com/JavaScript_2021_Luca_Mezzalira_hexagonal_architecture_serverless) at Conf42 JavaScript 2021.
- Giulio Vian on [technical debt as the right metaphor](https://www.conf42.com/DevSecOps_2022_Giulio_Vian_technical_debt_right_metaphor_continuous_update) at Conf42 DevSecOps 2022.

[Watch Arpit Gaur's talk](https://www.conf42.com/Incident_Management_2024_Arpit_Gaur_6_solid_principles_architecture)

[Watch the talk on YouTube](https://youtu.be/CubcodsKgSo).

## Watch the talk

[Implementing SOLID Principles for Effective Code Architecture](https://www.conf42.com/Incident_Management_2024_Arpit_Gaur_6_solid_principles_architecture) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
