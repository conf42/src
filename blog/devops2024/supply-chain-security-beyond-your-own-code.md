# Secure code is not enough when 114 dependencies ride along

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/supply-chain-security-beyond-your-own-code

In short: Melissa McKay (JFrog) at Conf42 DevOps 2024 on why supply chain security goes past your own code - dependencies, base images, pinned versions, least privilege

Melissa McKay took the secure coding courses, learned SQL injection and CSRF, and thought she was set. Then she ran a Maven dependency tree on one microservice and found 114 direct and indirect dependencies, seven layers deep, in an application of seven microservices. At Conf42 DevOps 2024, the Developer Advocate at JFrog (also a Java Champion and Docker Captain) walks the software supply chain from the developer's laptop to production and shows how many attacks never touch the code you wrote.

The talk grew out of a JFrog and NGINX discussion series she ran with Damien Curry of F5, following an application's journey episode by episode. This is the security episode, told from a developer's point of view.

## Why should a developer care beyond their own code?

The stakes first. Equifax, March to July 2017, was an Apache Struts vulnerability that was known but not patched in time: $1.4 billion in cleanup costs, $1.38 billion in consumer claims, 143 million customers. Log4Shell had every Java developer cringing; she cites Stephen Magill of Sonatype estimating about 70,000 open source projects using log4j directly and about 174,000 transitively. The MOVEit Transfer hacks of 2023 hit Zellis, British Airways, the BBC, PokerStars (110,000 users) and IBM-managed systems holding data on 4.1 million Colorado patients. IBM put the global average cost of a breach in 2023 at $4.45 million, up 15% over three years.

Writing secure code is still your job. She recommends OWASP's sarcastic essay on how to write insecure code (default deny means denying your code can ever be broken; mix as many languages as possible so nobody can learn all the security rules). But SolarWinds is the counterexample: 18,000 customers received a digitally signed update with a backdoor, which suggests the binary was swapped after compilation, likely in the build or distribution pipeline. No amount of careful coding prevents that.

## Where can an attacker get in?

Everywhere an artifact or dependency moves, which is why she points to SLSA (Supply-chain Levels for Software Artifacts) as a way to measure progress. Two developer-controllable examples get the most time.

**Dependency confusion.** Alex Birsan showed that internal package names leak (npm requests reveal them) and version requirements accept the specified version or anything greater. Publish a public package with the same name and a higher version, and a misconfigured package manager pulls it instead of the internal one. His bug bounties for this came to $130,000. The fix is to configure your artifact manager so internal package requests resolve only from internal repositories, because that is not the default.

**Left-pad.** After a naming dispute with the messaging company kik, npm sided with the company, and the developer unpublished his kik package along with 272 others, including left-pad. A short padding function, depended on transitively by half the JavaScript world, vanished. Cameron Westland republished an identical version as 1.0.0, but projects pinned to 0.0.3 stayed broken. No malicious code involved: just the trap of relying solely on public repositories.

## The Dockerfile that has every problem

Her contrived Dockerfile is a checklist in nine lines. An untrusted parent image pulled from Docker Hub by default, with no tag or SHA. Even a tag is not enough, she argues, because it is "more of a pointer than anything" and can be overwritten. Packages installed with no version, or with an old, possibly vulnerable one, which bites hardest when a new developer builds from a fresh cache. A `curl | bash` of an external script, which in her own team broke builds twice when the vendor first changed it to an incompatible version and then moved it. And running as root: Sysdig's 2022 report found 76% of 3 million containers ran as root, and its 2023 report found 83% of 7 million. We are getting worse.

## Is there any hope?

Her list of fixes:

- **Educate yourselves** and mix seniors with juniors so mentorship happens. OWASP cheat sheets and the OpenSSF trio of free secure software development courses on edX are her picks.
- **Don't rely solely on public repos.** Save every artifact your builds need in a local artifact management system. She works for JFrog and mentions Artifactory, but says open source options exist and the point is to have one.
- **Pin explicit versions**, with SHAs for Docker images and where appropriate for npm.
- **Manage permissions.** Sysdig found 90% of granted permissions are not used.
- **Scan regularly, keep systems maintained, and have a plan** for the production security incident, because it will happen.

Melissa McKay said at Conf42 DevOps 2024: "Make sure that you're keeping track of your dependencies so that you don't have broken builds for unknown reasons."

## Who should watch

Developers who think security is the security team's job, and anyone writing Dockerfiles from copied examples. Security engineers will know the incidents; the Dockerfile walk-through is still a good thing to show a team.

## Related Conf42 talks

- Danish Tariq and Hassan Khan Yusufzai on [npm supply chain attacks](https://www.conf42.com/DevSecOps_2023_Danish_Tariq_Hassan_Khan_Yusufzai_supply_chain_npm_attacks) at Conf42 DevSecOps 2023.
- Ciara Carey on [making SBOMs actionable](https://www.conf42.com/DevSecOps_2022_Ciara_Carey_software_bill_of_materials_sboms_actionable) at Conf42 DevSecOps 2022.
- Sven Ruppert on [supply chain security for open source projects](https://www.conf42.com/Cloud_Native_2023_Sven_Ruppert_supply_chain_security_opensource_projects) at Conf42 Cloud Native 2023.

[Watch Melissa McKay's talk](https://www.conf42.com/DevOps_2024_Melissa_McKay_addressing_security_concerns)

[Watch the talk on YouTube](https://youtu.be/tFC_xKIyB7g).

## Watch the talk

[Addressing Security Concerns in Every Stage of the Software Supply Chain](https://www.conf42.com/DevOps_2024_Melissa_McKay_addressing_security_concerns) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
