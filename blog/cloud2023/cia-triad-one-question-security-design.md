# Security fits in one design-doc question, if it's the right one

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/cia-triad-one-question-security-design

In short: Wiktoria Dalach at Conf42 Cloud Native 2023 on asking how the CIA of a project can be broken, at design time instead of the last sprint

Security is an ocean, and you are one developer with a deadline. At Conf42 Cloud Native 2023, software and security engineer [Wiktoria Dalach](https://www.conf42.com/Cloud_Native_2023_Wiktoria_Dalach_security_nightmare) offered a way to stop drowning: sort every threat into confidentiality, integrity or availability, and put a single question in your design template: how can the CIA of this thing be broken?

It's a short, friendly talk aimed at product teams more than security specialists, and it works because the speaker has sat on both sides of the review.

## Why does the last-sprint security review keep happening?

Dalach opens with a scene every engineer knows. Monday of the final sprint: two bugs, the docs, then release. Tuesday: the engineering manager suggests running it past security first, which means you must. The security team reads the half-written documentation and hands back a pile of bugs. At the retro everyone agrees this was painful, and by the time the meeting-room door closes everyone has forgotten.

She spent about a decade building software, mostly backend, before moving to a security team. The switch taught her the political half of the problem: as an engineer she was a peer in design meetings; as a security engineer she was another stakeholder getting pushback. And product people, she says, treat security as purely an engineering problem, while engineers scoping an MVP shelve security features under nice-to-have.

## The low-hanging fruit

Before the main idea, four basics:

- **Access control.** Roles don't have to match the org chart. A senior engineer doesn't need production access to customer data to see their feature, and the CEO doesn't need access to every AWS instance.
- **Secure your APIs.** An internal address nobody else knows is not authorisation. She calls skipping auth on internal services the easiest way to cause a data breach.
- **Misconfiguration hurts.** Default settings and plain-text credentials are what turns a server compromise into an admin-account compromise.
- **Let the machines work for you.** DAST throws malicious input at the running app; SAST reads the code base and can sit in your pull request workflow, flagging a fresh SQL injection before review. Small startups trade speed against security, but in a growing organisation, the earlier these tools arrive, the more the culture grows with them.

## One ocean, three buckets

The main idea is the CIA triad, and the move is to use it as a question rather than a checklist. There are infinitely many threats, but each falls into one of three buckets: confidentiality (secrets stay secret), integrity (we get what we expect) and availability (we can always reach the information). She declines the obvious spy joke in favour of the Spice Girls.

"Instead of looking at security as an ocean, you can use the question," Dalach said at Conf42 Cloud Native 2023. It works for front end, back end, cloud or not, junior or director, engineer or designer. Expanded per bucket, it gives you concrete prompts:

- **Confidentiality:** who can see this resource, how do we store credentials, what goes into the logs?
- **Integrity:** who can create, update and delete it, what happens when malicious data arrives via a form, could we spot someone deleting all of a customer's resources?
- **Availability:** is this endpoint rate-limited, what happens when a product we depend on is down, how long does the database migration take?

## When to ask it

At design time, which is what shifting left means. Her aside on the SDLC is the one engineers will nod at: it's drawn as a cycle, but in a decade of shipping she has mostly seen a timeline, analyse to release, then on to the next project. Changing a sketch means moving a few lines; changing shipped code is slow, expensive and stressful.

To make it stick, present the triad to your peers, discuss it with your team, and add a security section with that one question to the templates you already write: solution briefs, enhancement proposals, RFCs. Her closing line on the slides: move fast and break things is over.

## Who should watch

Product managers, designers and engineers who only meet security at review time, and security engineers looking for a lightweight way into the design process. Seasoned threat modellers will find it familiar; the value is in how cheap she makes it to start.

## Related Conf42 talks

- Mohammed Aboullaite on [moving fast and building things safely](https://www.conf42.com/Cloud_Native_2023_Mohammed_Aboullaite_move_fast_build_things) at the same event.
- Jagdsh Chand on [iterative threat modelling in agile development](https://www.conf42.com/DevSecOps_2023_Jagdsh_Chand_iterative_threat_modelling_agile_development) at Conf42 DevSecOps 2023.
- Krishna Chaitanya Rudraraju on [threat modeling for developers](https://www.conf42.com/DevOps_2025_Krishna_Chaitanya_Rudraraju_threat_modeling_developers) at Conf42 DevOps 2025.

[Watch the talk on YouTube](https://youtu.be/ZMjtDuF9TfU).

## Watch the talk

[Security Doesn't Have To Be a Nightmare](https://www.conf42.com/Cloud_Native_2023_Wiktoria_Dalach_security_nightmare) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
