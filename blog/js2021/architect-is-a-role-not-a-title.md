# The architect is a role, not a title (and not the architecture police)

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/js2021/architect-is-a-role-not-a-title

In short: Mihaela-Roxana Ghidersa (Strongbytes) at Conf42 JavaScript 2021 on why architecture belongs to the whole team and architects must stay close to the code

Plenty of developers spend their first project never meeting the architect. Mihaela-Roxana Ghidersa, Technical Lead at Strongbytes, did exactly that for over a year, and her Conf42 JavaScript 2021 talk, [The (too) Many Faces Of Architecture](https://www.conf42.com/JavaScript_2021_MihaelaRoxana_Ghidersa_many_faces_architecture), is the argument that it should never happen: architecture is a structure the whole team builds on, the architect is a flexible role rather than a title, and developers who never look up from the IDE pay for it later.

Fair warning, as she gives it herself: this is not a technical talk. There are no patterns or diagrams of the "best architecture". It is about people, roles and decisions, which is the part of the job the internet has far fewer tutorials for.

## Where does architecture end and design begin?

Her working definition: architecture is the base structure, the high-level units, how they relate and how they evolve, decided with the whole product in view, stakeholders included. System design sits at the code level: what each class and module is for, and which design patterns fit. She leans on Grady Booch (significance is measured by the cost of change) and on Simon Brown's version of the same test: if you cannot reverse a decision without a lot of effort, it is architecture. In her words, "You can't change an architectural decision in an afternoon."

That is why the first step is deciding what is significant and why. She gives Darwin a software job, too: the system that survives longest is the one whose architecture predicts and adapts to change, so the goal is an architecture that "anticipates change and evolution in a cost efficient way".

## Three myths she wants dead

She lists the beliefs she picked up early and had to unlearn once she started asking questions above her task list:

- Software architecture is inflexible and forever.
- Architecture is the architect's problem, not mine.
- Architecture is not about coding, so architects never look at the code.

The fix for all three is the same: developers look up, architects look down. When she started asking why the system was shaped the way it was, she went from complaining about problems to proposing fixes, and says she liked the job more for it.

## The architect does not architect the architecture alone

Her sharpest line is aimed at the lone-genius model. Ghidersa said at Conf42 JavaScript 2021: "We need to just quit this mindset that the architect architects the architecture."

She contrasts the old model (a title, the most experienced person, the one who defines and guards the architecture) with the one she wants: a flexible role that uses the team's technical expertise while growing the team, and that understands the developers' perspective. Owning the whole stack is unrealistic; pair programming, code reviews and the occasional look at the codebase are how an architect keeps their vision grounded in what real people can implement. As for guarding: "Is architecture something so fixed and hard to implement that it needs someone to guard it?"

## Leadership over management, expertise over know-it-all

Two principles carry the second half. Leadership over management: communication, influencing, coaching, delegation, and giving the team a direction they understand. She recounts a team that barely talked to its architect until she went and asked for explanations, after which the rest of the team said they had wanted the same context all along. Expertise over know-it-all: a pragmatic view of requirements and constraints, spotting high-risk areas, managing technical debt before it damages the architectural vision, and owning the system's evolution.

On decisions she is practical: gather feedback from the whole team, avoid getting emotionally attached to your choices, and delay commitments to the last responsible moment, or better, build evolvable structures so that late changes stay cheap. She also rejects the idea that self-organising teams make the role unnecessary for complex, evolving products, because somebody has to stay engaged with the product as team members come and go.

## Who should watch

Mid-level developers wondering what growing into architecture actually means, and architects who suspect they have drifted into abstractions. Her closing advice for each group: developers should think globally and implement towards the big picture; architects should keep working on abstractions but get their hands dirty in the code from time to time.

## Related Conf42 talks

- Luca Mezzalira (AWS) on [hexagonal architecture with serverless](https://www.conf42.com/JavaScript_2021_Luca_Mezzalira_hexagonal_architecture_serverless), from the same event, for the evolvable-structures idea in code.
- Ben Tlusty on [the five developer principles that helped him as a new father](https://www.conf42.com/JavaScript_2022_Ben_Tlusty_architecture_principles_helped_as_father) at Conf42 JavaScript 2022.
- Alexandre Omeyer on [technical debt lessons from 300+ engineering teams](https://www.conf42.com/JavaScript_2021_Alexandre_Omeyer_technical_deb_300_engineering_teams), also at Conf42 JavaScript 2021.

[Watch Mihaela-Roxana Ghidersa's talk](https://www.conf42.com/JavaScript_2021_MihaelaRoxana_Ghidersa_many_faces_architecture)

[Watch the talk on YouTube](https://youtu.be/aidldOBxnJY).

## Watch the talk

[The (too) Many Faces Of Architecture](https://www.conf42.com/JavaScript_2021_MihaelaRoxana_Ghidersa_many_faces_architecture) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
