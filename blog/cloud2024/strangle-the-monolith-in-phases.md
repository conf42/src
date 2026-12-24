# Don't rewrite the monolith, strangle it one capability at a time

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/strangle-the-monolith-in-phases

In short: Hareesh Iyer (AWS) at Conf42 Cloud Native 2024 on moving from monolith to microservices in phases with the strangler fig pattern, not a big-bang rewrite.

Most monolith-to-microservices projects fail at the plan, not at the code. At Conf42 Cloud Native 2024, Hareesh Iyer, Senior Solutions Architect at AWS, argues for a three-step route: decompose the business domain first, strangle the monolith piece by piece, then automate the plumbing so you can repeat it.

He opens with a memory most of us will recognise: supporting a monolith with four or five releases a year, and showing up on Saturday evenings "often with a sleeping bag" to wait for midnight, deploy, and hope nothing broke. That is the case for microservices, and he makes it fairly. Then he spends the rest of the talk on how not to wreck things while getting there.

## What counts as a microservice, really?

Iyer borrows Sam Newman's definition: "small, autonomous services that work together". He unpacks it into three tests. Small enough for one team to build, test, deploy and run (at Amazon, the two-pizza team). Autonomous, so a change ships without touching other services, which means each has its own data store. And talking to each other through well-defined, loosely coupled contracts.

## Is a monolith technical debt?

No, and he is blunt about it. Choosing between the two is "very similar to asking which box to choose to ship" something: it depends on the dimensions of what is inside. He points to Amazon Prime Video moving one of its monitoring platforms from microservices back to a monolith for higher scale, better resilience and lower cost, while Prime Video still runs many other applications as microservices. His line: let business requirements drive the architecture and make software systems "a strategy, not a religion".

He is also candid about the costs. Twenty services means twenty deployments, twenty CI/CD pipelines and twenty sets of logs, metrics and traces, so an unchanged operations team cannot keep up. Data consistency across separate stores is "extremely difficult". And skip the boundaries and you get a distributed monolith: all the overhead of microservices, none of the benefits.

## Step one: find the boundaries before you build anything

Iyer recommends domain-driven design and event storming. Put developers, architects, business analysts, product and leadership in one room. Everyone writes the business events they know on sticky notes; duplicates are fine, because a repeated event is an important one. Arrange them on a timeline, add actors and pain points, draw swim lanes for parallel flows. Events that cluster tightly become a bounded context, and those boundaries are the candidate scope for microservices. Map the owning team to each one while you are there. Get this step wrong, he warns, and you build a distributed monolith.

## Step two: the strangler fig

Quoting Martin Fowler, Iyer says that with a single big-bang cutover "the only thing you're guaranteed of is a big bang". The alternative is the strangler fig, named after the vines Fowler saw in Queensland that grow down a host tree until they replace it.

The mechanics, using a storefront with order, inventory and cart features:

- Put a proxy between the front end and the back end first, so the front end still sees a single back end.
- Build one service (say inventory) with its own data store, test it, then route inventory requests to it. Everything else still hits the monolith.
- Sync data between the new store and the monolith's database, with a queue or the change data capture and change streams many cloud databases offer.
- Repeat. When the monolith is empty, or what remains is fine to leave, drop it, and the proxy with it.

On AWS his example uses Amazon S3 for the front end, Amazon API Gateway as the proxy, and AWS Lambda with Amazon RDS for the new services; the final reference architecture is polyglot, with each Lambda in a different language.

## Step three: automate the plumbing

The proxy, the routes and the account isolation are heavy lifting that has nothing to do with your business logic. If you are on AWS, he points to AWS Migration Hub Refactor Spaces, which sets up that infrastructure so teams can focus on the services. It is a vendor tool and he presents it as one option, not the point of the talk.

## Who should watch

Architects and tech leads weighing a monolith breakup, and anyone who has been handed a "rewrite it all" plan. It is a fundamentals talk: clear on principles and process, light on code. If you already run an event-storming workshop and a proxy-based migration, you will mostly nod along.

## Related Conf42 talks

- [Richard Lees and Jorge Alvarez on monolith to microservices with AWS App2Container and Amazon Q](https://www.conf42.com/Cloud_Native_2024_Richard_Lees_Jorge_Alvarez_monolith_microservice_modernization), the hands-on companion on the strangler fig pattern.
- [Manik Kashikar on architecting resilient microservices with an Envoy service mesh](https://www.conf42.com/Cloud_Native_2024_Manik_Kashikar_architecting_resilient_microservices), for what comes after the split.
- [Chad Green on defending microservices](https://www.conf42.com/Cloud_Native_2025_Chad_Green_microservices_architecture_defense) at Conf42 Cloud Native 2025, for the other side of the argument.

[Watch Hareesh Iyer's talk](https://www.conf42.com/Cloud_Native_2024_Hareesh_Iyer_modernize_monoliths_microservices).

[Watch the talk on YouTube](https://youtu.be/unvG6Kgl-b0?si=UxAA2EwaD9WQZSmH).

## Watch the talk

[Modernize without the madness: Transforming monoliths to microservices in a phased approach](https://www.conf42.com/Cloud_Native_2024_Hareesh_Iyer_modernize_monoliths_microservices) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
