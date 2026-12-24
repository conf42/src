# XWiki borrows ActivityPub from the fediverse to federate wikis

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/oss2020/xwiki-activitypub-federated-knowledge

In short: Clément Aubin (XWiki SAS) at Conf42 Open Source Showcase 2020 on an XWiki extension that uses ActivityPub to share documents across wiki instances

ActivityPub is the protocol behind Mastodon and PeerTube, built for people talking to people. At Conf42 Open Source Showcase 2020, [Clément Aubin](https://www.conf42.com/Open_Source_Showcase_2020_Clment_Aubin_webiny_serverless_full_stack), a developer at XWiki SAS, showed what happens when you point it at knowledge management instead: an XWiki extension that lets users and whole wikis follow each other, exchange messages and share documents across separate instances.

It is a short talk about an early research project, and it says so. Expect a working demo and an honest list of what's next, not a production rollout.

## Why use a social protocol for a wiki?

Aubin's framing is that knowledge sits in separate silos, and the useful connections are often between sources of knowledge, not just between users. ActivityPub already solves the hard part of federation: actors on different servers, running different software, sending and receiving messages. It first appeared around 2016 and became a W3C Recommendation in early 2018, so there is a stable standard to build against.

He points to the projects already using it: Mastodon for messaging, PeerTube from Framasoft as a decentralised YouTube alternative, and Nextcloud for federated file sharing, one of the first document-centric adopters. The implementation report on activitypub.rocks lists the rest.

## What does XWiki bring to the pairing?

XWiki is a wiki engine with two traits that matter here. It holds structured data, so a meeting-notes page can have typed fields for title, author, date and participants. And it is extensible, with more than 700 extensions from the community. The ActivityPub integration is one of those extensions: you find it in the wiki's administration, install it, and a new ActivityPub section appears.

The work was funded by the NLnet foundation and built mainly by Simon Urli and Manuel Leduc. The goals were cross-instance communication, following a user's activity, following the activity of a whole wiki, and eventually integrating with other platforms.

## What did the demo show?

Two wikis side by side, one user on each. Alice follows Bob by pasting his identifier; Bob gets the follow request as a notification. Bob messages Alice, and the message can go to one user, to all followers or to the public, which is ActivityPub's collections concept at work. Each user decides in their profile which events (announcements, document creation, follow requests, messages, updates) arrive in the web UI or by email.

The more interesting part is the knowledge side. Alice shares a page with Bob, and Bob can open an HTML preview of it without leaving his own wiki, useful when he has no access to the other instance. When Alice edits a page, Bob, who follows her, is notified. And an administrator on the second wiki follows the first wiki as a whole, so any edit there shows up as a notification on the other side.

"what we are trying to do is really to help the collaboration and the sharing of information between two sources of information that might be very distinct," Clément Aubin said at Conf42 Open Source Showcase 2020.

## What's next?

The roadmap has three items. Integrate with Nextcloud and Matomo, which he calls a good example of an ActivityPub integration, while Nextcloud fits the knowledge-sharing goal. Improve reliability, since this is still research code and events must reliably reach their destination. And define new actors, so you could follow a set of pages or a type of event rather than a user or an entire wiki.

## Who should watch

Wiki admins and knowledge-management folks curious about federation, and developers wondering whether ActivityPub works outside social media. It is short, so it also suits a quick look at the protocol in practice.

## Related Conf42 talks

- Ludovic Dubost, also of XWiki SAS, on [CryptPad, the encrypted collaboration suite](https://www.conf42.com/Open_Source_Showcase_2020_Ludovic_Dubost_cloud_security_hacker) at the same event.
- Vitor Norton on [the code behind every real-time collaboration tool](https://www.conf42.com/Platform_Engineering_2024_Vitor_Norton_code_collaboration_realtime) at Conf42 Platform Engineering 2024.

[Watch the talk on YouTube](https://youtu.be/eK1krh81z_A).

## Watch the talk

[Bringing ActivityPup to knowledge management with XWiki](https://www.conf42.com/Open_Source_Showcase_2020_Clment_Aubin_webiny_serverless_full_stack) at Conf42 Open Source Showcase 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
