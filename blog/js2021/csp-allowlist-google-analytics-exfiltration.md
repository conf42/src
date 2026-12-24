# Your CSP allows Google Analytics, so does the skimmer

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/js2021/csp-allowlist-google-analytics-exfiltration

In short: Amir Shaked (PerimeterX) at Conf42 JavaScript 2021 on why Content Security Policy allowlists leak data and how to make CSP worth having anyway

A strict Content Security Policy that allows Google Analytics also allows an attacker to send your users' passwords to their own Google Analytics account. Amir Shaked, Senior VP R&D at PerimeterX, demonstrates exactly that in his Conf42 JavaScript 2021 talk, [CSP is broken, let's fix it](https://www.conf42.com/JavaScript_2021_Amir_Shaked_CSP_broken), and then spends the rest of it explaining why CSP is still worth deploying, as long as you stop treating it as the last line of defence.

## The CSP rollout story nobody has told

He opens with a fairy tale: read every directive across CSP 2 and 3, deploy in report-only mode, collect a day of reports into some Lambda functions, mark the legitimate resources, flip to blocking, and nothing breaks. Shaked said at Conf42 JavaScript 2021: "I think nobody ever said that story when it comes to CSP."

The real story he sees more often: a merchant gets a call from the credit card company about stolen cards, and the investigation finds no breach of the site itself, only a compromised third-party vendor injecting code into the frontend and sending data to a new destination. That is precisely the attack CSP was designed to stop, and in some of those cases CSP was in place.

## How many sites actually use CSP properly?

Very few. From his crawl of HTTP Archive scans over two years, about 690,000 domains sent a CSP header at all, out of roughly 6 million scanned. Most of those use it only as a replacement for older headers: frame-ancestors for framing, upgrade-insecure-requests and mixed-content blocking for HTTPS. Only about 17% go further and use default-src and friends to control where content loads from and goes to.

Among the ones that do, many policies allow unsafe-eval and unsafe-inline in default-src, which switches the protection off while keeping the header. At the strict end are nonces and hashes for allowed scripts, which very few sites use. He also found over 700 distinct directive names in the wild, against around 30 that exist, plus plenty of policies broken by invalid syntax. His plea: run your policy through Google's CSP Evaluator before shipping it.

## Why are CSP reports so hard to read?

Three reasons. Reports are full of noise from extensions, ads and proxies injecting code unrelated to your site; a domain with very few reports is probably noise. Browsers disagree: Chrome sends one report for a repeatedly blocked resource, Firefox sends them repeatedly, and Safari may give you only the truncated top-level domain instead of the full blocked URI. And nothing authenticates the reporter, so anyone can post fake violations. If you auto-allowlist domains by report volume, someone can try to game that into allowlisting theirs.

## Browser bugs and the allowlist flaw

Implementation gaps are real. He walks through a CVE his team reported about a year before the talk: under a policy that looked very strict, appending a script element one way was blocked while another call path loaded and ran the same unauthorised script. It has since been fixed. Sites that used nonces or hashes for inline scripts were not vulnerable, which is his argument that a really strict policy also protects you from browser bugs.

The deeper problem is the allowlist itself. Google Analytics was the most commonly allowed target in his data, and anyone can open a free account. Because the tracking ID is just a parameter, injected code can send collected data, username and password in his demo, to the attacker's own property. You cannot pin the allowed destination to your ID, because CSP source matching ignores query strings. After PerimeterX published the method, other vendors found it in use by attackers within days.

Sources are at risk too: an allowed vendor can be compromised, a long-forgotten allowlisted domain can lapse and be bought by someone else (an allowlist never reports the entries nobody uses any more), and in 2021 a vulnerability in Cloudflare's cdnjs could have let anyone replace libraries served from it, since fixed.

## How to make CSP worth having

- Filter reports instead of reading every violation.
- A/B test the policy: run a stricter report-only policy beside the blocking one, and drop domains that stop producing reports.
- Use different strictness per page: checkout and login pages get the strictest policy and the fewest libraries, Google Analytics included.
- Add nonces and hashes on those sensitive pages, where the work stays manageable.
- Clean up regularly, and comment on CSP 3 while it is still a draft.

His three takeaways: skimmers are a growing risk every time you add a JavaScript library, CSP is not a silver bullet, and you need a checklist for your own site.

## Who should watch

Frontend and security engineers who own a CSP header, or are about to inherit one. The Google Analytics demo alone is worth the time.

## Related Conf42 talks

- Elena Darevskaya on [browser security policies in practice](https://www.conf42.com/DevSecOps_2026_Elena_Darevskaya_csp_browser_javascript) at Conf42 DevSecOps 2026.
- Danish Tariq and Hassan Khan Yusufzai on [npm supply chain attacks](https://www.conf42.com/DevSecOps_2023_Danish_Tariq_Hassan_Khan_Yusufzai_supply_chain_npm_attacks) at Conf42 DevSecOps 2023.
- Srinivasa Rao Gunda on [a framework for frontend and Node.js vulnerability management](https://www.conf42.com/JavaScript_2025_Srinivasa_Rao_Gunda_securing_framework_frontend) at Conf42 JavaScript 2025.

[Watch Amir Shaked's talk](https://www.conf42.com/JavaScript_2021_Amir_Shaked_CSP_broken)

[Watch the talk on YouTube](https://youtu.be/-9Xnhc8vgUM).

## Watch the talk

[CSP is broken, let’s fix it](https://www.conf42.com/JavaScript_2021_Amir_Shaked_CSP_broken) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
