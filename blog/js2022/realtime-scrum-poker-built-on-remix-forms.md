# A real-time scrum poker app in Remix, built from plain HTML forms up

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/realtime-scrum-poker-built-on-remix-forms

In short: Dave Bitter (iO) at Conf42 JavaScript 2022 on building a multi-user real-time Remix app on forms, server state and progressive enhancement

The usual knock on Remix is that it's great for a dashboard with a form and not much else. At Conf42 JavaScript 2022, Dave Bitter, Developer Advocate at iO in the Netherlands, answers it by building something deliberately interactive: a multi-user, real-time scrum poker app for remote estimation sessions that works without client-side JavaScript first and only then gets optimistic UI and live updates layered on top.

The stack is Remix, Supabase for data and Tailwind for styling. The app has four features: create or join a session, cast a vote, toggle vote visibility, clear the round.

## Why build on web fundamentals?

The talk opens with a Twitter argument: someone told him Remix is a framework for over-engineered websites, and that web apps will inevitably fail at being native apps. His reply is the thesis of the talk. Remix counters over-engineering by going back to what the browser already does well (forms, HTTP, cookies), then progressively enhancing toward modern UX. Build every layer so it works, rather than building the fancy version and trying to degrade it gracefully later.

"It's not about your user not having client side JavaScript, it's about reducing the complexity of your app," Dave Bitter said at Conf42 JavaScript 2022.

The anecdote that sells it: a colleague's two-month-old Remix app loaded as a blank page. He suggested turning JavaScript off, and the whole app worked again, because the server routes and actions were doing the real work.

## How do forms work in Remix?

File-based routing gives an index page and a dynamic `session/$id` route. The create-session form is a Remix `Form` with `method="post"`, which renders a native form element. No `preventDefault`, no event listeners. An exported `action` function on the server reads the form data, inserts the session through the Supabase client and returns a redirect, or returns an error object that the page reads with `useActionData`. Without JavaScript that's a full page post; with it, Remix does the same round trip without the reload.

Two forms on one route share one action through an old trick: a hidden `form_type` input and a switch statement. The invite link uses the native Web Share API on phones, the clipboard when JavaScript is available, and the plain URL otherwise. On the index page `useSearchParams` reads the session ID during server-side rendering, so the create form is hidden and the join form is prefilled and focused before the page arrives. No `useEffect` flash.

## Interactivity without client state

Data comes in through a `loader` (think `getServerSideProps`) and `useLoaderData`. The voting grid turns out to be just a fieldset of radio inputs over the Fibonacci numbers, which already guarantees one active vote; CSS makes them look like cards. `useSubmit` on change posts the form immediately, and a small CSS trick (a no-JavaScript data attribute on the body, plus helper classes with a 500 ms delay so the bundle can load) shows a manual submit button only to users without JavaScript. The admin's show and clear buttons are two more micro-forms with the same hidden-input trick.

## Who is allowed to vote?

His first version passed the username in a query parameter, so anyone could vote as anyone or become admin. The fix needs no sign-up: a cookie-based server session stores a user ID and username per session ID, and the action reads identity from the session rather than from the request body. The loader also strips user IDs from the votes it sends back, so the client only ever sees names and efforts. For defence in depth, the Supabase policies block everything, and only a server-only key (in `process.env`, in a `.server.ts` file) can bypass them.

## Making it fast and live

A full round trip per click feels slow, so `useTransition` (the Remix API at the time) provides optimistic UI: while a form is submitting, read its form data on the client and show the new vote straight away. Real-time comes last, through a custom Supabase subscription hook. His first attempt pushed every change into client state and hit ordering problems as people spammed the buttons. The better fix reuses what already exists: on any change, `useFetcher` reruns the route's loader and the page renders the fresh server state.

"Databases are perfect at keeping the latest state," he said.

In the test run with his team, colleagues tried to break it with things like DROP TABLE in the form fields (they didn't) and hammered the free Supabase tier with clicks, so he throttled the refresh. With optimistic UI on your own vote, nobody notices a second's delay on someone else's.

## Who should watch

React developers who reach for client state and an API layer for every button, and anyone who has only seen Remix demos with a single form. Some APIs have since moved (Remix was folding into React Router even then), but the order of operations he argues for is the part that lasts.

## Related Conf42 talks

- Ken Snyder on [the Remix philosophy](https://www.conf42.com/JavaScript_2023_Ken_Snyder_remix_philosophy) at Conf42 JavaScript 2023.
- Tejas Kumar on [React Server Components](https://www.conf42.com/JavaScript_2023_Tejas_Kumar_react_server_components) at Conf42 JavaScript 2023.
- Michael Solati on [progressive web apps](https://www.conf42.com/JavaScript_2020_Michael_Solati_progressive_web_app) at Conf42 JavaScript 2020.

[Watch Dave Bitter's talk](https://www.conf42.com/JavaScript_2022_Dave_Bitter_remix_party)

[Watch the talk on YouTube](https://youtu.be/n-FeKhabV-o).

## Watch the talk

[Remix party, you’re invited!](https://www.conf42.com/JavaScript_2022_Dave_Bitter_remix_party) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
