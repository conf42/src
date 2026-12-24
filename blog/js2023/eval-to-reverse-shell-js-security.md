# From one eval() to a reverse shell: securing JavaScript apps end to end

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/eval-to-reverse-shell-js-security

In short: Joshua Arvin Lat (NuWorks Interactive Labs) at Conf42 JavaScript 2023 on the attack chain from unsafe JS code to cloud IAM abuse and denial of wallet

Every developer knows `eval` is bad. Far fewer could show you why. At Conf42 JavaScript 2023, Joshua Arvin Lat, CTO of NuWorks Interactive Labs, AWS Machine Learning Hero and author of a book on building penetration testing labs in the cloud, did exactly that: he took a harmless-looking calculator, turned it into a reverse shell, and then followed the attack chain out into the cloud account behind it.

It is a broad, introductory security talk in three parts: the code, machine learning in the browser, and the infrastructure around your app. Expect a demo and a checklist, not a close study of any single tool.

## Why does security get skipped?

He starts with the honest bit. Organisations rank short- and long-term financial goals and customer happiness high, and compliance low. So teams ship features and push security checks down the backlog, with the familiar argument that there's nothing to secure without a business. His counter: security has to be there from day zero or day one, because bolting it onto a running app is far harder than adding a firewall.

There's a second gap. Developers know some security best practices, but most have never seen an attack work. Becoming a productive developer already takes months to a year; nobody budgets another two or three years to learn offensive security. That's why he frames everything around the cyber attack chain: knowing what an attacker does next tells you what to fix first.

## How does a calculator become a reverse shell?

The demo is a Node.js app that evaluates a maths expression. Type `1 + 1`, get `2`. Bare minimum met.

Then the input changes to `require('child_process').exec('touch hello.txt')`, and a file appears on the production server. Still a toy, so he escalates. On an attacker machine, `nc -nvl 14344` starts listening. The next input pipes `/bin/sh` through a named pipe into netcat pointed at the attacker's IP. The victim server connects out, and the attacker now runs commands on it as if over SSH. Once the attacker has that shell, in his words, "it's technically game over for that machine."

From there the chain continues: hunting for passwords, finding and downloading databases, and, if the server runs in the cloud, IAM privilege escalation. His fix at the code level is mundane and correct: code reviews, with someone in the room who can not just say that `eval` is dangerous but demonstrate it.

## What changes when the model runs in the browser?

Part two covers machine learning in JavaScript. The classic setup runs inference on a server: a mobile app uploads a cat photo, the backend model returns one for cat, zero for not. Now you can also ship the model to the browser and run inference there. The benefits he lists are real: it works offline, needs no inference servers, helps data privacy because the image never leaves the device, and cuts latency.

The catch is equally simple: anything you push to the browser can be downloaded by anyone who knows how. A competitor can lift your model and build their own site on it. His rule of thumb is to keep proprietary models server-side, and put models in the browser for demos, non-proprietary data, or when you're comfortable with the model being copied or know how to protect it.

## What about everything around the code?

Part three widens the frame:

- **Libraries and frameworks.** Know each one's vulnerabilities and configuration risks, such as forgetting to enable production mode, and watch for malicious packages with backdoors.
- **Automated vulnerability management.** A scanner that re-checks servers and container images whenever they change, as a second layer beside code review.
- **Network isolation.** Private and public subnets designed so one compromised machine doesn't hand over its neighbours.
- **Restrictive IAM permissions.** This is the one that turns a breach into a catastrophe. A server's IAM role lets scripts on it call cloud APIs, and an over-permissioned role can let an attacker who popped one box delete every resource in the account. "Never give too much power or permissions to a server," Joshua Arvin Lat said at Conf42 JavaScript 2023. Machines are principals now, so scope them like you'd scope a human, or give them nothing at all.
- **Denial of wallet.** A serverless API on AWS Lambda can autoscale happily under a flood of requests, and you pay for what you use. Plan for DDoS in the architecture before a bill arrives that is too big to pay.

## Who should watch

JavaScript developers who have never seen an exploit run, and teams moving Node.js workloads or ML inference into the cloud without a security person on staff. Security engineers will find it familiar, but the `eval`-to-shell demo is a handy one to show a team that still thinks input validation is optional.

## Related Conf42 talks

- Joshua Arvin Lat on [ML-powered JavaScript applications](https://www.conf42.com/JavaScript_2022_Joshua_Arvin_Lat_mlpowered_applications) at Conf42 JavaScript 2022.
- Joshua Arvin Lat on [hacking and securing ML systems and environments](https://www.conf42.com/Machine_Learning_2022_Joshua_Arvin_Lat_hacking_securing_systems_environments) at Conf42 Machine Learning 2022.
- Josh Stella on [cloud security and IAM](https://www.conf42.com/Cloud_Native_2021_Josh_Stella_security_iam) at Conf42 Cloud Native 2021.

[Watch Joshua Arvin Lat's talk](https://www.conf42.com/JavaScript_2023_Joshua_Arvin_Lat_securing_applications)

[Watch the talk on YouTube](https://youtu.be/VNXFx8sZnpY).

## Watch the talk

[Beyond the Basics: Securing JavaScript Applications](https://www.conf42.com/JavaScript_2023_Joshua_Arvin_Lat_securing_applications) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
