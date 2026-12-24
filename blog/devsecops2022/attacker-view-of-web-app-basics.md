# A 15-year-old pen tester shows how your login form falls over

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/attacker-view-of-web-app-basics

In short: Francesco Vecchi at Conf42 DevSecOps 2022 demos XSS, SQL injection, broken auth and LFI from the attacker's side, then the cheap fixes

`' OR 1=1--` in a password field still gets you into an admin account on a deliberately vulnerable app, and Francesco Vecchi, a 15-year-old student pen tester and web developer, demonstrated it live at Conf42 DevSecOps 2022. His talk walks through four classic web vulnerabilities from the attacker's chair in Kali Linux (cross-site scripting, SQL injection, broken authentication and local file inclusion), then lists the habits and free tools that stop them.

Nothing here is new to a seasoned AppSec engineer, and that is the point: these are the bugs that keep turning up in real breaches, shown by someone who exploits them for practice.

## How does an unsanitised comment box steal cookies?

He starts with stored XSS. A comment form posts user input to an API, and if neither frontend nor backend sanitises it, whatever HTML the attacker typed is rendered for every visitor. His sample payload is an image tag with an invalid source, so the browser fires the `onerror` handler, which sends `document.cookie` to the attacker's server.

On OWASP Juice Shop he shows the search bar rendering injected heading tags, the quick way to confirm a field is not sanitised before trying JavaScript.

## Why SQL injection is worse

The same root cause, an unsanitised input, gets more dangerous when the input lands in a query. The leading quote closes the password string, `OR 1=1` makes the condition true, and `--` comments out the rest. On Juice Shop that login lands him in the admin account.

"Just signing into someone's account is really the least you could do with an SQL injection vulnerability," Francesco Vecchi said at Conf42 DevSecOps 2022. He then captures a request from DVWA in Burp Suite, feeds it with the session cookie to sqlmap, enumerates the databases and tables, and dumps the users table, MD5 password hashes included.

## Broken authentication has four flavours

He lists insecure cookies, unsafe password policies, no request limits on login and sign-up (which leaves brute forcing running all night), and passwords stored in plain text. Plain text makes every other bug worse: an SQL injection that would have leaked hashes now leaks the passwords themselves. His fixes: hash passwords (bcryptjs for a Node.js backend), set a password policy, log and rate-limit requests, and issue unique, unguessable cookies such as JWTs. The insecure cookie demo is a `privilege` cookie set to `user`; change it to `admin` and see what happens.

## One `include` away from `/etc/shadow`

The local file inclusion example is a few lines of PHP that include whatever file the request names. With path traversal on a parameter, he reads `/etc/passwd` on DVWA and explains how pairing it with `/etc/shadow` lets an attacker crack the hashes. Point the same parameter at an attacker-hosted reverse shell and LFI becomes remote file inclusion.

## What should developers actually do?

His prevention list is practical and mostly free:

- Listen to your package manager: read what `npm install` warns about and ask a senior developer when it looks serious.
- Get code reviews done, and keep libraries updated. He mentions Tomcat bugs with ready-made Metasploit modules and a Grafana path traversal exploit.
- Schedule a pen test before a new branch goes public. No budget? Run scanners: Nmap scripts, Nessus, or the slower but more thorough OpenVAS, plus Masscan to check for ports you did not mean to open.
- Behind Cloudflare or another WAF, check SecurityTrails and ZoomEye to see whether your origin IP has leaked. He found a real server IP that way on an engagement.
- Put an access control list in front of services like MySQL; on one engagement an ACL is what stopped him.
- Plan for lateral movement. "But it's usually that one vulnerable machine that allows the attackers to get access to everything else using privilege escalation." He shows LinPEAS output and mentions BloodHound for mapping a network.

## Who should watch

Junior web developers, and anyone who wants to see what an attacker's workflow with Burp Suite and sqlmap actually looks like. Security pros can skip it, or send it to the frontend team.

## Related Conf42 talks

- Joylynn Kirui on [defensive programming with CodeQL](https://www.conf42.com/DevSecOps_2022_Joylynn_Kirui_defensive_programming) at the same event.
- Josh Armitage on [red teaming AWS](https://www.conf42.com/DevSecOps_2022_Josh_Armitage_red_teaming_aws_practice_preach).
- Thomas Chauchefoin and Paul Gerste on [attacks through your package manager](https://www.conf42.com/DevSecOps_2022_Thomas_Chauchefoin_Paul_Gerste_somebody_in_my_package_manager).

[Watch Francesco Vecchi's talk](https://www.conf42.com/DevSecOps_2022_Francesco_Vecchi_integrating_security_measures_development)

[Watch the talk on YouTube](https://youtu.be/eNk290fAoCk).

## Watch the talk

[The Importance of Integrating Security Measures Throughout Development](https://www.conf42.com/DevSecOps_2022_Francesco_Vecchi_integrating_security_measures_development) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
