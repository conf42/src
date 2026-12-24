# 800 KB of auth library versus 9.5 KB of your own code

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/chaos2025/skip-the-auth-library-nextjs

In short: Denis Ermakov of Techflow at Conf42 Chaos Engineering 2025 replaces NextAuth.js with 9.5 KB of session code and asks what a dependency is really doing for you.

The most popular auth library for Next.js promises authentication in minutes. Denis Ermakov, lead software engineer at Techflow, took it at its word, kept score, and ended up replacing it with three files and 9.5 KB of code. His short, cheerful talk at Conf42 Chaos Engineering 2025 is a worked example of a question every team should ask about every dependency: what is this library actually doing for us?

Ermakov leads front-end work at Techflow, which builds program, portfolio and project management software for banks. Serious users, serious money, and, as he insists, no obligation to be serious all the time.

## The setup is standard, which is the point

The stack is ordinary: a Next.js front end, a REST API on a Java backend, and a separate authentication service. Two tokens, a refresh token that lives a week and an access token that lives a day, packed into a JWT stored in cookies on the client and in the database on the server. Nothing exotic, which makes it a fair test.

Google "auth library for Next.js" and you land on NextAuth.js. Ermakov reads the stats aloud: a huge weekly download count, about 800 KB unpacked, around 500 files, and 86 open pull requests. Setup is genuinely quick: an API route, a provider around the client, a few sign-in components. Library 1, do-it-yourself 0.

## The score turns

Then the gaps. The team needs credential-based login against its own backend, and that isn't supported out of the box, so they write a credentials provider whose authorize function calls the auth service. That's about 5 KB of code. Then access tokens need refreshing in the background so users don't get logged out at random. The library doesn't handle that either, so they write a refresh function and wire it into the JWT callback. More custom code, and the scoreboard flips.

## Sunk cost versus alternative cost

The useful framing is his split of costs. Sunk cost is code you write regardless, library or not: here, the 5 KB of credentials setup. Alternative cost is what replacing the library would take. For that he tallies a session module with encrypt, decrypt, create, delete, refresh, update, getSession and a session-exists helper (about 6 KB), a session context provider for the client (1.3 KB) and middleware for early token validation and refresh (2.2 KB). Total: 9.5 KB in three files, against 800 KB and 500 files.

## When a library is worth it

He isn't anti-dependency. Use one when you're on the clock and need something running now, when the problem is truly complex (he names React and WebRTC as things you shouldn't rebuild), or when the alternative is far more expensive. But count the hidden costs: upgrades, breaking changes, and being locked into someone else's roadmap, bugs and API decisions.

His homework is concrete: find one library in your project, calculate the cost of the alternative, remove it if that makes sense, and repeat every month. He even pre-empts the obvious heckle; the Axios and query-string imports in his old code have since become plain fetch with a tiny wrapper.

## Who should watch

Front-end and full-stack engineers, especially on Next.js, and tech leads who review dependency additions. It's quick, has real file sizes rather than vibes, and ends on a line worth stealing for your next code review: "Syntactic sugar causes cancer of semicolons."

## Related Conf42 talks

- [The "Rabbit Hole" of Dependencies in Golang](https://www.conf42.com/Golang_2025_Andrii_Raikov_dependencies_code_management) by Andrii Raikov at Conf42 Golang 2025.
- [Building Authorization with Node.js: Dos and Don'ts](https://www.conf42.com/JavaScript_2023_Gabriel_Liechtman_Manor_building_auth_nodejs) by Gabriel Liechtman Manor at Conf42 JavaScript 2023.
- [Going Beyond Metadata: Why We Need to Think of Adopting Static Analysis in Dependency Tools](https://www.conf42.com/DevSecOps_2022_Joseph_Hejderup_going_beyond_metadata_adopting_static_analysis_dependency_tools) by Joseph Hejderup at Conf42 DevSecOps 2022.

[Watch Denis Ermakov's talk](https://www.conf42.com/Chaos_Engineering_2025_Denis_Ermakov_library_fundamentals_need)

[Watch the talk on YouTube](https://youtu.be/jDtQbir6LEg).

## Watch the talk

[Why You Don’t Need That New Library: Sticking to Fundamentals](https://www.conf42.com/Chaos_Engineering_2025_Denis_Ermakov_library_fundamentals_need) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
