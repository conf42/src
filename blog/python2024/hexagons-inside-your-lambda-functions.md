# Put a hexagon inside your Lambda and swapping DynamoDB stops hurting

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/python2024/hexagons-inside-your-lambda-functions

In short: Hazel Andrea Saenz Giron (Cognits) at Conf42 Python 2024 on hexagonal architecture inside AWS Lambda, so storage and email become swappable adapters.

Serverless splits your system into functions; hexagonal architecture splits each function into a business core and replaceable edges. At Conf42 Python 2024, Hazel Andrea Saenz Giron, Software Architect at Cognits and an AWS Community Builder in the serverless category, argued the two belong together, and showed a Python Lambda where moving from DynamoDB to Aurora, or from email to SMS, touches one adapter and nothing else.

It's an introductory, story-led talk with a small working demo: a good first look at ports and adapters for anyone writing Lambdas, less so for people who already run the pattern.

## How she got here

Her design history is a familiar one. First monoliths, everything on one server. Then layers: web server, application server, database server. Then MVC and microservices. Moving to the cloud showed the old habits still work but cost more than they used to, and in serverless projects she found the code harder to maintain. Her conclusion: the change can't stop at the server level, it has to reach how the code inside each function is organised.

## What is hexagonal architecture, in one picture?

It is a pattern that separates an application's core logic from its interactions with the outside world. At the centre sits the domain, where all the business logic lives. Around it are ports, the interfaces the domain talks through. On the outside are adapters, the concrete pieces: an API, a database, an email service. Because the domain only knows about ports, you can plug a new input or output in, take an old one away, and the business logic stays put.

Her three benefits:

- **Testability**: the business logic is decoupled from external components, so unit tests can feed mock adapters into the ports and test the domain alone.
- **Flexibility**: changing the database, the user interface (mobile to web) or the transport is an adapter change.
- **Maintainability as you grow**: when the business rules change, you know exactly where to go.

## Why serverless and hexagons fit

Serverless already treats an application as a collection of functions responding to events, with no servers to patch and scaling handled for you. Both ideas push towards separation of concerns, and she lists what the mix gives you: interchangeability, simplicity despite the intimidating name, separation of concerns, event-driven entry points (each event comes in through an adapter) and decoupling. Lambda decouples your code from the infrastructure; the hexagon decouples it further inside the function.

Then the warning, with a Spider-Man slide. Hazel Andrea Saenz Giron said at Conf42 Python 2024: "With a great power comes a greater responsibility." The pattern only works if the team actually designs the split before typing, and holds that line across many developers and many change requests. Skip that step and you get spaghetti in hexagonal clothing.

## The demo: a signup Lambda with two adapters

The example is a basic API: API Gateway invokes a Lambda that creates a user, stores it in DynamoDB and sends a welcome email through Amazon SES. Inside the function:

- the **handler is the domain**: it receives the payload and calls a save-user port and a send-email port, with no database or email code in sight;
- a **DynamoDB adapter** holds the table name and the insert, and returns the new user id;
- an **SES adapter** holds the sender, recipient and message body.

She runs a test event with a name and an email address, and the welcome message arrives in her inbox. Then the point of the whole exercise: "If I'm going to change that, the only thing that I need to change is the adapter and I don't have to change any logic into the business side." Moving to Aurora is a new storage adapter; switching the welcome email to an SMS is a new notification adapter. Testing also splits cleanly: unit tests aim at the domain, integration tests at the adapters.

The code is in her article on implementing hexagonal architecture for serverless apps in under ten minutes, linked from the talk. Her parting advice is to design a function before writing it, because the time spent comes back during maintenance and when onboarding new developers.

## Related Conf42 talks

- Luca Mezzalira on [embracing hexagonal architecture with serverless](https://www.conf42.com/JavaScript_2021_Luca_Mezzalira_hexagonal_architecture_serverless).
- Olumide Akinremi on [building resilient systems with serverless web development](https://www.conf42.com/Chaos_Engineering_2024_Olumide_Akinremi_resilient_systems_serverless_web_development).
- Gunnar Grosch on [chaos engineering for serverless with AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2022_Gunnar_Grosch_serverless_aws_fault_injection_simulator).

[Watch Hazel Andrea Saenz Giron's talk](https://www.conf42.com/Python_2024_Hazel_Andrea_Saenz_Giron_resilient_applications_serverless)

[Watch the talk on YouTube](https://youtu.be/twKb1YV-zVU).

## Watch the talk

[Building resilient applications - Implementing Hexagonal Architecture in Serverless Applications with Python](https://www.conf42.com/Python_2024_Hazel_Andrea_Saenz_Giron_resilient_applications_serverless) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
