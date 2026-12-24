# Your forgotten DNS records are someone else's free subdomain

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/dangling-dns-records-subdomain-takeover

In short: Simon Gurney (Punk Security) at Conf42 DevOps 2023 on subdomain and NS takeovers, why DevOps delegation multiplies them, and DNS Reaper

Delete the GitHub Pages site, forget the DNS record, and anyone can serve content from your subdomain with no proof of ownership. Simon Gurney, co-founder of Punk Security, demoed exactly that at Conf42 DevOps 2023, then went one level up and brute-forced an AWS Route 53 name-server delegation. His point: the DevOps habits of buying SaaS instead of building and letting teams own their own DNS make these leftovers more common, and a scheduled scan catches them cheaply.

## A two-minute refresher on how DNS resolves

He starts with the plumbing, because the attacks live in it. 13 root servers, hard-coded into resolvers as root hints, point to the TLD servers (Nominet runs .co.uk). The TLD servers hold NS records pointing at wherever you host your zone, such as Azure, AWS or Cloudflare, and that zone holds the A, AAAA, CNAME and NS records you actually edit. Everything along the way is cached, which matters later: adding a record takes effect fast, removing one lingers.

## Attack one: the GitHub Pages leftover

A subdomain CNAMEs to GitHub Pages, and the site is gone (or was never set up). Ping it and you get one of GitHub Pages' handful of IPs; browse it and you get GitHub's 404 page. That is a detectable condition. In the demo he adds the domain to his own repository's Pages settings, GitHub checks only that DNS points at GitHub Pages, and his content is live. "So as an attacker with no authentication, no method of proving that that domain is mine, I can serve content for it."

## Attack two: brute-forcing a Route 53 delegation

NS delegation is how central ops gives a dev team its own zone: create a hosted zone for a dev subdomain in AWS, copy its four name servers into an NS record in the parent zone. The trap is a mismatch. In his demo the zone is created under one name and the parent's NS record points at a different one, so the name servers listed in the parent know nothing about it.

An attacker reads those name servers with nslookup, then keeps asking Route 53 for a hosted zone with that name, deleting every zone that lands on the wrong servers and keeping the ones that match until all four are covered. The servers are less random than you'd expect, so he puts it at around five minutes, slowed mainly by AWS rate limiting. His Python script for this is deliberately unreleased. There are mitigations on AWS's side, such as recently deleted zones being held back, so not every finding is exploitable.

## How is DevOps making it worse?

Three ways, by his account. Core-versus-context thinking, which he credits to Gene Kim, pushes teams onto SaaS for blogs, forums and auth, so more records point at services that later get dropped. Ticket handoffs between developers and the ops team that owns DNS leave gaps of a week or two, a race an attacker can win. And Terraform plus copy-paste makes a wrong NS block hard to spot in a pull request, while per-PR environments make delegation more common than ever. He is clear that he still advocates infrastructure as code.

## What can an attacker do with it?

Credible phishing links on your real domain; his examples from HackerOne disclosures include signup.uber.com. With an NS takeover they control MX records too, so they can send and receive mail from that subdomain. The nastiest one pairs a takeover with loosely scoped cookies: a session cookie set on the parent domain (leading dot) is sent to every subdomain, so "just by having an image tag we can steal their session tokens," Gurney said at Conf42 DevOps 2023. His demo removes the dot and the cookie stops flowing.

## Defence is mostly hygiene

DNS is treated as set-and-forget, so audit it and add a removal step. Run a bug bounty, and widen pen tests beyond web apps to DNS, git and other auxiliary services. Then automate: Punk Security's open-source DNS Reaper runs in Docker, pulls records from AWS, Azure, Cloudflare, DigitalOcean, zone transfers or BIND files, and checks them against nearly 60 signatures, matching both the record and the web response. It reports potential and confirmed findings to screen, CSV and JSON; his demo scan took 1.68 seconds. Run it as a pipeline step after DNS changes to fail a bad deployment, or as a one-off audit of years of accumulated records.

## Who should watch

Anyone who owns a DNS zone with more than a handful of records, and platform teams that hand out delegated zones. The DNS primer is gentle enough for newcomers; the Route 53 brute force will interest the experts.

## Related Conf42 talks

- Atif Siddiqui on [hybrid DNS with Route 53](https://www.conf42.com/Platform_Engineering_2024_Atif_Siddiqui_hybrid_dns_route_53) at Conf42 Platform Engineering 2024.
- Greta Jocyte on [why to put Sec in DevOps](https://www.conf42.com/DevOps_2023_Greta_Jocyte_put_sec_in_devops), from the same event.
- Kenneth DuMez on [static shared secrets in GitHub Actions](https://www.conf42.com/DevOps_2023_Kenneth_DuMez_static_shared_secrets_github_actions), also at Conf42 DevOps 2023.

[Watch Simon Gurney's talk](https://www.conf42.com/DevOps_2023_Simon_Gurney_subdomain_hijacking_vulnerable)

[Watch the talk on YouTube](https://youtu.be/-1_0nqy2Bak).

## Watch the talk

[Subdomain hijacking - why DevOps is making us more vulnerable](https://www.conf42.com/DevOps_2023_Simon_Gurney_subdomain_hijacking_vulnerable) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
