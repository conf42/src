# CryptPad edits documents in real time while the server sees only ciphertext

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/oss2020/cryptpad-server-sees-only-ciphertext

In short: Ludovic Dubost (XWiki SAS) at Conf42 Open Source Showcase 2020 on CryptPad, a collaboration suite where the server stores only encrypted patches

Most collaboration suites can read every document you put in them. CryptPad is built so that its own hosts can't. At Conf42 Open Source Showcase 2020, [Ludovic Dubost](https://www.conf42.com/Open_Source_Showcase_2020_Ludovic_Dubost_cloud_security_hacker), founder and CEO of XWiki SAS, explained how the suite does real-time co-editing entirely in the browser, with the server reduced to a store of encrypted patches, and how a small open-source team pays for it.

It is part product tour, part architecture walkthrough, part honest funding report. The last part is rarer than the first two.

## Why build it at all?

Dubost frames the problem in two halves. Privacy: the "we value your privacy" banner usually means your data is used and sold. Security: work moved from laptops and company networks to the cloud, where most data sits unencrypted and you have little visibility into how it is handled. Self-hosting is the obvious escape, but securing your own server takes real experience. CryptPad started as a question XWiki SAS, a 40-person open-source company from France and Romania, asked itself: can encryption enforce privacy inside a collaboration tool, with no business model based on users' data?

## How does real-time editing work without the server?

The origin story is the key. The team was working on real-time collaboration for XWiki and realised the server didn't need to understand the edits at all. Every change in your browser becomes a patch, encrypted with the document's key and sent to the server. The ChainPad algorithm merges concurrent patches on the clients, without the server being involved.

The trade-off is spelled out plainly. "So there is not 100% guarantee that your change is going to make it through if you're in a collaboration session. But what is 100% guaranteed is that everybody will be at the same result in the end," Ludovic Dubost said at Conf42 Open Source Showcase 2020. If one person edits a paragraph while another deletes it, every client picks the same order.

Documents are stored as a history of patches, with a full checkpoint every 50 patches so a reload doesn't replay a document from its birth. Every editor is written in JavaScript with no server component, which is the constraint that makes the whole design possible.

## Where do the keys live?

Key management is the second hard problem. Your username and password never leave your machine: CryptPad derives a key from them with scrypt, and that key points at your personal drive, itself an encrypted CryptPad document holding the keys of all your other pads. Shared and team drives share keys along with documents. To send a pad to a contact, CryptPad uses personal mailboxes and public-key cryptography.

The consequence: lose your password, or even your username, and the hosts can't recover your account. "So it's really your job to secure this properly and make sure you're not losing them."

He is just as precise about what the operator can see. IPs and the public keys tied to them are visible but not collected. Encrypted files, the identity of paying users (required by law) and opt-in telemetry are stored. Passwords, usernames and content (text, titles, structured data, the names of collaborators) are not knowable.

## What can you actually do in it?

The demo covers a rich text editor with comments and mentions, a Markdown code pad with author colours and Mermaid diagrams, Markdown slides, a Kanban board, a whiteboard, polls, and spreadsheets built on OnlyOffice. The spreadsheet export to Excel runs OnlyOffice's C conversion code compiled to WebAssembly, in the browser, so even the file conversion stays client-side.

The roadmap items are candid about the cost of encryption: every editor competes with mature unencrypted tools, and mobile, offline, search and decentralisation between instances all need significant work.

## Who pays for it?

The usage numbers are from the COVID spring of 2020: more than 50,000 users and 350,000 pads opened per week on cryptpad.fr, four times the earlier level, with Germany ahead of France. Pads went from 150,000 a month to 1.3 million in a year, and more than 400 independent instances run elsewhere. The team behind it: three full-time developers.

Funding came from BPI France at the start, then NLnet's NGI Zero PET fund (150,000 euros), NGI Trust (70,000 euros) and a 10,000 dollar Mozilla Open Source Fund grant. Long-term, cryptpad.fr was a paid service from day one: about 170 subscribers bringing 1,000 euros a month, plus around 500 euros a month from 150 Open Collective donors. That is not yet enough to run the team without grants, and he says so.

## Who should watch

Anyone building collaborative software who wants to see what end-to-end encryption costs in architecture, and open-source maintainers who want real numbers on funding.

## Related Conf42 talks

- Clément Aubin, also of XWiki SAS, on [bringing ActivityPub to XWiki](https://www.conf42.com/Open_Source_Showcase_2020_Clment_Aubin_webiny_serverless_full_stack) at the same event.
- Vitor Norton on [the code behind every real-time collaboration tool](https://www.conf42.com/Platform_Engineering_2024_Vitor_Norton_code_collaboration_realtime) at Conf42 Platform Engineering 2024.
- Senthil Raja Chermapandian on [patterns for encrypting data at rest](https://www.conf42.com/DevSecOps_2021_Senthil_Raja_Chermapandian_Encrypting_Data_Rest_cloudnative_apps) at Conf42 DevSecOps 2021.

[Watch the talk on YouTube](https://youtu.be/N3NAlHlLv5I).

## Watch the talk

[CryptPad: The Encrypted Collaboration Suite](https://www.conf42.com/Open_Source_Showcase_2020_Ludovic_Dubost_cloud_security_hacker) at Conf42 Open Source Showcase 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
