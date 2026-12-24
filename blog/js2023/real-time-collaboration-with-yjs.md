# What Multiplayer learned adding real-time collaboration with Yjs

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/real-time-collaboration-with-yjs

In short: Vladi Stevanovic (Multiplayer) at Conf42 JavaScript 2023 on building real-time collaboration with CRDTs and Yjs, and the four lessons it taught

Everyone has a folder with design_final_aj.psd and final_aj+tj_design.psd in it. At Conf42 JavaScript 2023, Vladi Stevanovic, Director of Community at Multiplayer, explains how the company built Figma-style real-time collaboration into its product with CRDTs and the open-source Yjs library, behind a central collaboration service, and the four things that turned out harder than the docs suggest.

Multiplayer, Stevanovic clarifies early, is not an MMORPG. It is a collaborative SaaS platform for teams designing and managing distributed systems, which is why collaboration was a core requirement rather than a feature request.

## What counts as real-time collaborative?

Vladi Stevanovic said at Conf42 JavaScript 2023: "Real time collaboration is now table stakes". The working definition has four parts: real-time updates that reach every user as near instantly as the network allows, live playback down to each collaborator's cursor, presence and status so you can see who is around, and data integrity, so concurrent changes never silently lose work. That last one is both a UX and a backend problem.

## Why not just broadcast over WebSockets?

The first idea is to take your REST API and broadcast every request and response to all connected clients. That works until two people change the same thing at once, at which point you get the classic symptom: words in the wrong order, characters in odd places. Merging conflicting changes sensibly requires the context of the data and the state of the client making the change, not just the new value.

Two families of technology solve this: operational transformation (what Google Docs uses, which may be too complex for a startup that wants to ship) and conflict-free replicated data types. "You could still use websockets, but it's just a lot more work and time," Stevanovic adds.

CRDTs give strong eventual consistency: even when clients drift because of a flaky connection or high latency, every replica ends up in the same state. Multiplayer chose Yjs because its docs, maps and arrays map onto ordinary JavaScript types, so the app needed no radical refactor. It also brings a big set of ready integrations (code editors, whiteboards, rich text), painless client reconnects, network agnosticism and awareness features out of the box.

## A central peer, on purpose

CRDTs can run peer to peer, but Multiplayer put a central peer in the middle: a collaboration service that serves the latest document to a joining client, shares edits across connected clients and saves snapshots. A directory service cluster decides where sessions run, tracks them and can move them, and collaboration services are deployed close to users to keep latency down. The talk is upfront about the cost: more CPU and memory on the server, and harder scaling, because the central peer must sit near its clients.

Not everything goes through Yjs either. Presence (avatar stacks) uses plain WebSockets because it spans multiple documents at project level. Comments have one owner and aren't temporary, so they are REST calls plus WebSocket notifications. Yjs is reserved for state that needs conflict resolution or temporary state belonging to the document: live updates, co-editing, undo and redo.

## Four lessons from production

1. **Order isn't free.** Yjs arrays don't maintain element order without some work. An integer order field means renumbering everything after each insert, which doesn't scale on long lists. Multiplayer used fractional indexing, the approach Figma uses, backed by an arbitrary-precision library, because JavaScript's built-in number type runs out of precision after enough inserts in the same spot.
2. **Architecture follows the business.** Snapshotting and keeping data in specific locations for security requirements such as GDPR needed the central service. If you need offline mode, peer to peer fits better.
3. **Scope the collaboration.** Multiplayer has branches and filtered views of documents, so cursors and avatars only show people on the same document, in the same branch, at the same time. Showing everyone everywhere would only confuse.
4. **Yjs won't wire dependent views for you.** Rename a component in one view and every document referencing it must update without a refresh, so the team built that propagation by listening for changes on the Yjs documents.

The closing advice: don't reinvent the wheel (Liveblocks gets a mention as a hosted option), and design for collaboration from the start, since bolting it on later is messier, though still far less work with Yjs than with raw WebSockets.

## Who should watch

Developers about to add live presence and co-editing to a Node.js app and wondering whether WebSockets alone will cut it. Expect architecture and lessons rather than a code walkthrough.

## Related Conf42 talks

- Vitor Norton on [the code behind every real-time collaboration tool](https://www.conf42.com/Platform_Engineering_2024_Vitor_Norton_code_collaboration_realtime) at Conf42 Platform Engineering 2024.
- Mohammed Zubair Ahmed on [real-time chat performance with 100k active users](https://www.conf42.com/JavaScript_2024_Mohammed_Zubair_Ahmed_41_realtimechat_performance_100kusers) at Conf42 JavaScript 2024.
- Dmitry Khorev on [scalable event-driven applications with NestJS](https://www.conf42.com/JavaScript_2022_Dmitry_Khorev_scalable_eventdriven_applications_nestjs).

[Watch Vladi Stevanovic's talk](https://www.conf42.com/JavaScript_2023_Vladi_Stevanovic_nodejs_app_realtime_collaboration)

[Watch the talk on YouTube](https://youtu.be/2WpA3z0m3yE).

## Watch the talk

[Every Node.js app should have real-time collaboration features](https://www.conf42.com/JavaScript_2023_Vladi_Stevanovic_nodejs_app_realtime_collaboration) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
