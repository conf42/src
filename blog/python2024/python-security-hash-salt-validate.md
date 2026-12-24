# A Python security checklist that starts with salting your hashes

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/python2024/python-security-hash-salt-validate

In short: Ukanah Dean (Khalide) at Conf42 Python 2024 on Python security basics, from input validation and file uploads to hashing, Fernet and bcrypt

In 2012, LinkedIn lost the passwords of about 6.5 million accounts, and security experts said they were easy to unscramble because the hashes were not salted. At Conf42 Python 2024, Ukanah Dean, Fullstack Developer at Khalide, opened his tour of Python application security with that story and ended it with a live demo that shows the difference between a bare SHA-256 digest and a bcrypt hash. His closing advice, as Ukanah Dean said at Conf42 Python 2024: "one big encouragement is try not to get hacked."

Honest scope: this is a broad, checklist-style survey of web application security for Python developers, not a close study of one attack. It works best as a map of what to look up next, and as a reminder list for a team about to ship a Django or Flask app.

## Why do Python apps get targeted?

His argument is that popularity is the attack surface. Python comes preinstalled on many Unix systems, so a compromised box with a vulnerable Python app is an easy target. The risks he lists: weak input handling (the root of SQL injection, XSS and command injection), vulnerable third-party libraries, framework-specific pitfalls, a preinstalled Python nobody updates, and sloppy file permissions. Past breaches he uses as cautionary tales include Reddit in 2018, with passwords hashed with SHA-1, already considered weak at the time.

The threats get a short explainer each: SQL injection, cross-site scripting, cross-site request forgery, and command injection, which he calls less common because it takes more effort to pull off, and more dangerous because it can mean full remote code execution and lateral movement across the network.

## Input validation is the first line of defence

The secure-coding section is the most practical part:

- Trim inputs, validate formats with regular expressions (`re`, or regex validators in Django forms), enforce numeric ranges, and prefer dropdowns where the set of valid values is fixed.
- Enforce password policies (length, character classes, no dictionary words), with libraries like passlib for generating and hashing.
- Treat file uploads as hostile: validate on the server, never only on the client, check the MIME type and extension against an allow-list, cap upload sizes per file and per user, scan for malware, use Pillow to check that images are what they claim to be, and park uploads in temporary storage until they pass.
- For file handling in general: sanitise file names to block path traversal, lock down permissions with chmod and chown, encrypt sensitive files at rest and use `with open(...)` so files get closed.
- Manage dependencies deliberately; he recommends Poetry, and pipdeptree to see what you actually pull in.

## Authentication, authorisation, sessions

The checklist here is familiar but complete: HTTPS everywhere, MFA, secure unique session tokens stored server side with timeouts, rate limiting against brute force, no hard-coded credentials (environment variables or config files instead), established libraries like Flask-Login or Django's auth system, safe password-reset flows, logging every login attempt, successful or failed, and role-based access control for who can do what.

## Encryption or hashing?

He draws the line cleanly. Encryption is reversible with a key and protects confidentiality (AES, RSA, ChaCha20). Hashing is one-way and protects integrity (SHA-256, SHA-3, bcrypt). Need the original back? Encrypt. Need to check it has not changed, or store a password? Hash, with a salt.

The live demo makes it concrete. With the `cryptography` package he generates a Fernet key, encrypts a message and decrypts it back. Then `hashlib` for a plain SHA-256 digest, a salted SHA-256, and `bcrypt.hashpw` with `bcrypt.gensalt()`. The bcrypt output, full of dollar signs, dots and slashes, carries its own salt and cost, which is why it is his personal favourite for passwords.

## Tools beyond your own code

For security work in Python he points to cryptography (symmetric and asymmetric encryption, HMAC, signatures), Nmap for network discovery, Scapy for crafting and sniffing packets, and Impacket for SMB, RPC and Active Directory work in Windows penetration tests. Static analysis with Bandit, Flake8 and pylint, central logging with the ELK Stack or Graylog, and regular penetration tests with Metasploit or Kali Linux round out the list.

## Who should watch

Junior and mid-level Python web developers who want one talk that names every area they should be checking. Seasoned AppSec engineers will know the material; the demo is the part to skip to.

## Related Conf42 talks

- David Melamed on [minimum viable security for applications](https://www.conf42.com/Python_2022_David_Melamed_minimum_viable_security_applications) at Conf42 Python 2022.
- Gajendra Deshpande on [security considerations in Python packaging](https://www.conf42.com/Python_2022_Gajendra_Deshpande_security_considerations_packaging) at Conf42 Python 2022.
- Wiktoria Dalach on [great security being one question away](https://www.conf42.com/Python_2023_Wiktoria_Dalach_great_security_one_question_away) at Conf42 Python 2023.

[Watch Ukanah Dean's talk](https://www.conf42.com/Python_2024_Ukanah_Dean_python_security_best_practices_protecting_common_vulnerabilities)

[Watch the talk on YouTube](https://youtu.be/vPEYy6BrIUw).

## Watch the talk

[Python Security Best Practices: Protecting Against Common Vulnerabilities](https://www.conf42.com/Python_2024_Ukanah_Dean_python_security_best_practices_protecting_common_vulnerabilities) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
