# Honeytokens, or how to make the attacker's favourite loot snitch

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/devsecops2023/honeytokens-fake-keys-real-alerts

In short: Dwayne McDaniel (GitGuardian) at Conf42 DevSecOps 2023 on honeytokens, decoy credentials that alert you the moment an intruder tries them

Attackers who get inside go looking for hardcoded credentials, so give them some that only ring an alarm. At Conf42 DevSecOps 2023, [Dwayne McDaniel](https://www.conf42.com/DevSecOps_2023_Dwayne_McDaniel_detecting_honeytokens), Developer Advocate at GitGuardian, makes the case for honeytokens: decoy keys that look real, grant nothing, and tell you who tried them. He opens the talk by pasting an AWS key pair into a public GitHub repo, and closes it by showing who came knocking.

## Why bet on credentials as bait?

Because that is what attackers want, and they are predictable about it. McDaniel walks through three breaches. At Uber in September 2022, an MFA-fatigued admin let an attacker in, who then found PowerShell scripts on a network share with hardcoded credentials, including admin access to the Thycotic PAM, and from there AWS, GCP, Slack and the HackerOne console. At AstraZeneca, test environment credentials sat on public GitHub for over a year while another developer had pushed real patient data into that same test environment. At CircleCI in January 2023, malware on a remote engineer's unpatched machine stole secrets from the internal network and customer applications.

The CircleCI one is the hook: an outside researcher noticed his honeytokens firing inside CircleCI and said so publicly before the official announcement. The scale numbers come from GitGuardian's own scanning of every public GitHub commit: 10 million secrets exposed in 2022, a 67% jump on the 6 million of 2021, and on average 5.5 commits out of every 1,000 leaking at least one secret.

## Deception is older than your threat model

There is a fun history detour, from the Trojan horse and the inflatable tanks of the WWII Ghost Army to Cliff Stoll chasing a 75-cent billing error at Lawrence Berkeley National Laboratory in 1985 and inventing the honeypot along the way. Then Fred Cohen's Deception Toolkit in 1991, Augusto Paes de Barros coining the term honeytokens in 2003, Thinkst adding AWS keys to Canarytokens in 2016, and Kevin Mandia calling honeytokens early warning signs at RSA 2023. The arc is the useful bit: from fake systems to fake data to fake credentials that look exactly like the real thing.

"Honey token is a decoy credential that doesn't allow any real access," McDaniel said at Conf42 DevSecOps 2023. It looks identical to a real one, and using it raises an alert with at least the caller's IP address.

## How do you build one?

The reference design is GitGuardian's open source ggcanary, built with Terraform on AWS: IAM users with no permissions at all, CloudTrail logging into an S3 bucket, a Lambda that matches access attempts against the list of decoy users, and a Slack message or an email via SES or SendGrid when one matches. He recommends deploying it in a region you use for nothing else. Other DIY routes are SpaceSiren (needs AWS know-how) and Thinkst's self-hosted canarytokens (needs Docker). Off the shelf there is the free canarytokens.org for one-off tokens (AWS keys, fake credit cards, PDFs), Thinkst Canary for scale, GitGuardian's Honeytoken module, and options inside Microsoft Sentinel, CrowdStrike and Proofpoint. It is a vendor talk with an honest vendor list, and he says plainly he is biased toward his employer.

## Where do they go, and where don't they?

The rules are short and sensible:

- **Private places only**: private repos, CI, Jira, Slack, Vault. Nobody has a legitimate reason to touch them, so any use means trouble.
- **Never public**: AWS, GitHub, GitLab, GitGuardian and plenty of bots scan public code constantly and will set them off.
- **One token per repo or environment**, so an alert points at exactly one place.
- **Automate it**, and treat it as a habit rather than a project: "If you added one new honey token per sprint, and your average sprint is three weeks, then you're going to get a lot of coverage in a year's time."
- **Think blue team**: use the IP and user agent to block and rotate, not to hunt people down.

## The demo pays off the opening

Remember that key he pasted into a public repo? Twenty-six minutes later it had been tried twelve times. First AWS itself, which scans for its own leaked keys, then GitGuardian, then two callers in the US and one in India with TruffleHog as the user agent, all calling get-caller-identity to see whether it worked. That is the best argument in the talk for keeping honeytokens out of public repos, and for how fast leaked keys get picked up.

His closing line is the thesis: "it's really hard to win if you only play defense." Cut the dwell time, break the attacker's playbook, and most of them move on.

## Who should watch

Security engineers and platform teams who own CI, repos or Vault and want a cheap tripwire. It is an introductory talk, well paced, with a live demo that lands. If you already run Canarytokens, skip to the best practices.

## Related Conf42 talks

- Dwayne McDaniel's earlier talk on [stopping secrets at commit time with git hooks](https://www.conf42.com/DevSecOps_2022_Dwayne_McDaniel_stop_committing_your_secrets_git_hooks) at Conf42 DevSecOps 2022.
- Daniel Oates-Lee on [secrets in git repos](https://www.conf42.com/DevSecOps_2023_Daniel_OatesLee_git_secrets_repos) at the same event.
- Brian Contos on [hacking demos, secrets and asset intelligence](https://www.conf42.com/DevSecOps_2023_Brian_Contos_hacking_demos_secrets_asset_intelligence).

[Watch the talk on YouTube](https://youtu.be/xe62lvbP-hM).

## Watch the talk

[Who Goes There? Actively Detecting Intruders With Honeytokens](https://www.conf42.com/DevSecOps_2023_Dwayne_McDaniel_detecting_honeytokens) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
