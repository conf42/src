# SRP, YAGNI and a pacifier on a strap, clean code for tired parents

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/clean-code-principles-for-tired-parents

In short: Ben Tlusty (Forter) at Conf42 JavaScript 2022 on five clean-code principles, from SRP to Tell Don't Ask, explained in code and with a toddler

A toddler turns a tidy living room into a monolith in minutes, which is roughly what a few fast-moving sprints do to a codebase. At Conf42 JavaScript 2022, Ben Tlusty, Senior Software Engineer at Forter, takes five classic principles (single responsibility, the Boy Scout rule, KISS, YAGNI and Tell, Don't Ask), shows each as a before-and-after code refactor, then shows how he applied the same idea at home in his first, very tired year as a father.

The title promises seven and delivers five. That's the first joke: a tired father who forgot how to count. It is a short, light talk, and a good one to send a junior developer.

## Where does the mess come from?

His starting point is honest: the mess is fine at first, because you want to move fast. Once you reach a certain size it starts eating productivity, and, as with a house with a newborn, you can't fix everything at once, so you prioritise. His two takeaways up front: fight coupling as hard as you can where it applies, and keep the code simple and be kind to whoever reads it next. Kind in the code, he clarifies, not only in code reviews.

## One responsibility, one function

The single responsibility example is a function that fetches a user and their location, needing the whole user object just to read an IP, and returning two unrelated objects. The fix splits it in two: one function validates and normalises the user, the other enriches a location from just an IP, so anyone can reuse it without a user ID.

"Always remember if there is an and or an or in the function name," Ben Tlusty said at Conf42 JavaScript 2022.

The home version: the trolley, the laptop and the dishes don't belong in the living room, and the toys get their own room. The living room isn't empty, it's just doing one job.

## Leave it better than you found it

The Boy Scout rule example is adding a profit calculation to a file where the surrounding code is cryptic. The task is the new function with tests. The bonus is fixing the typo in a default date and renaming `acc`, `row` and `r` to names like total income and expense. Nobody asked, and the next reader will thank you. At the campsite, the family picks up litter even when it isn't theirs.

## Simple beats clever

KISS gets a single invoice function that computes every section, which grows long and is hard to test because you run the whole thing every time. Split it into one function per section, test each one, and as a bonus you can reorder the sections. At home: instead of stashing pacifiers in every closet and cot, put a strap on the one pacifier. Problem solved.

## You ain't gonna need it

This is the most relatable code in the talk. A feature needs one thing, get a user by ID from the database. The first draft has a base repository interface, a user repository extending it and a Prisma ORM with its setup code. He strips it step by step: drop the interface built for a single method, drop the ORM for plain SQL, then ask why it's a class at all and not a function. He admits he has written the bloated version himself. The rule, from his slides: always implement things when you actually need them, never when you just foresee that you may need them.

The parenting version is a spreadsheet of every food a baby should try in the first year, tracked with special cups to catch a salt allergy that most children don't have. They end up eating off the floor anyway.

## Tell, don't ask

The last example is caller code that checks whether a task is not started, created before January 2022 and has no subscribers, and then closes it. That logic belongs inside the task class, so the caller just tells the task to close. His toddler is the purest tell-don't-ask client he knows: no questions, just demands.

## Who should watch

Junior and mid-level developers who know the acronyms but haven't seen them applied to small, believable JavaScript and TypeScript snippets, and anyone who wants a gentle refresher with a few laughs. Senior engineers won't learn new principles here, but they might borrow the analogies for their next mentoring session.

## Related Conf42 talks

- Karan Balkar on [clean code](https://www.conf42.com/JavaScript_2021_Karan_Balkar_Clean_code) at Conf42 JavaScript 2021.
- Gil Zilberfeld on [refactoring patterns for APIs](https://www.conf42.com/JavaScript_2023_Gil_Zilberfeld_apis_refactoring_patterns) at Conf42 JavaScript 2023.
- Arpit Gaur on [SOLID principles in architecture](https://www.conf42.com/Incident_Management_2024_Arpit_Gaur_6_solid_principles_architecture) at Conf42 Incident Management 2024.

[Watch Ben Tlusty's talk](https://www.conf42.com/JavaScript_2022_Ben_Tlusty_architecture_principles_helped_as_father)

[Watch the talk on YouTube](https://youtu.be/rmww_rO0VZc).

## Watch the talk

[The 5 developers’ principles that helped me as a new father](https://www.conf42.com/JavaScript_2022_Ben_Tlusty_architecture_principles_helped_as_father) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
