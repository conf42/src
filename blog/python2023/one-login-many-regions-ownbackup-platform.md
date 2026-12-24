# One login for every region - the identity platform behind OwnBackup

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/python2023/one-login-many-regions-ownbackup-platform

In short: Hila Israeli (OwnBackup) at Conf42 Python 2023 on one global identity platform with Okta, mTLS and FastAPI for users spread across regional silos

Data residency rules can leave a SaaS company with one customer and a separate user account for every region and product they buy. At Conf42 Python 2023, Hila Israeli, Senior Software Engineer at OwnBackup, told how her team fixed that with a platform: one global identity service in front of the regional silos, built on Okta, mutual TLS and FastAPI, which ended up changing how the company sells.

She tells it as a story with three characters, and it's a short talk; expect architecture at the whiteboard level rather than code.

## Why does John have six accounts?

John runs a small company using a backup and recovery product. He signs up in the US region. His company grows and serves customers worldwide, so he signs up again in the EMEA region and the Australian region, adding every employee each time. Then the company buys a security product with a different UI, and John repeats it all again. Adding or removing a user means doing it everywhere.

The reason, explained by Alice, the principal engineer of the tale: regulations keep user data inside its geographical region, so each region is a web server on EC2 with its own database and distinct URL. Like islands, a user on one knows nothing of the same email and username on another. Developers suffer too. Products written at different times in different technologies mean that reusing another product's ability is so awkward that people rewrite the same code again and again.

Victoria, the VP of product, sets the vision: a single login with one username and password for all regions, products and supported SaaS providers, centralized account and user management, one modern UI, and secure throughout.

## Don't build the identity layer, rent it

Alice's first problem is identity. Every database has its own version of each user, so the regions must be merged into one identity per user, with one global service for authentication, authorization, passwords, central account configuration and security settings like MFA, SSO and expiration. That, Israeli points out, is exactly what an identity provider is for, and OwnBackup uses Okta.

The login flow is standard OpenID Connect on top of OAuth 2: redirect to the Okta login page, return with an authorization code, exchange it along with the Okta app's client ID and secret for a JWT, and the regional service validates the token before starting the session.

## Fixing the problem you just created

A global user service talking to every region creates a new problem: that traffic must be secure. They use HTTPS with mTLS, so client and server each validate the other's certificate against the certificate authority, not just the client checking the server. Authentication isn't authorization, though, so services also use machine-to-machine tokens. The backup service in one region asks Okta's authorization server for, say, read permission on the global user service, receives a JWT, forwards it in the headers, and the global service validates it before answering.

## Gunicorn, FastAPI and Kubernetes

The platform is now the system's front door, serving thousands of customers across products and regions, so it has to be scalable, highly available and resilient; nobody wants John staring at an error page on login. OwnBackup split the monolith into microservices on managed Kubernetes (Amazon EKS) for self-healing, rolling updates and scaling with demand. Docker images build from a base image that's rebuilt occasionally, with separate service and test images, stored in ECR. Each container runs Gunicorn with FastAPI, chosen for performance and for its plugins: Pydantic for validation and serialization, SQLAlchemy for the database, middleware, and auto-generated OpenAPI docs that other teams in the company can integrate against.

## The part sales noticed

The payoff goes beyond fewer passwords. John gets one login, central user management, consistent security settings across the system and cross-product features: data in his backups can now be scanned and potential risks flagged to the security product. And once he's logged in, he sees the other products, can read about them and start a free trial without talking to a salesperson. Signing up to a new region and adding existing users is simple, so upselling gets easier, and new products launch faster because R&D focuses on business logic while the platform handles identity. "A successful product is a product that generates new revenue streams," Hila Israeli said at Conf42 Python 2023.

## Who should watch

Engineers at multi-product or multi-region SaaS companies stuck with per-region user stores, and anyone making the case for a platform team to people who care about revenue as much as architecture. Identity specialists will find the OIDC and mTLS parts introductory; the value is in seeing the pieces assembled and the business case made.

## Related Conf42 talks

- Mahesh Vankayala on [identity federation security](https://www.conf42.com/DevSecOps_2024_Mahesh_Vankayala_identity_federation_security) at Conf42 DevSecOps 2024.
- Matt Williams on [SSO for the homelab](https://www.conf42.com/Kube_Native_2022_Matt_Williams_homelab_sso) at Conf42 Kube Native 2022.
- Aditya Mattos on [gRPC in Python for fast, scalable APIs](https://www.conf42.com/Python_2023_Aditya_Mattos_grpc_fast_scalable_apis) at Conf42 Python 2023.

[Watch Hila Israeli's talk](https://www.conf42.com/Python_2023_Hila_Israeli_one_platform_product_revolution_customers_developers_sales)

[Watch the talk on YouTube](https://youtu.be/jXR47dubRW8).

## Watch the talk

[One Platform Product for All: A Revolution for Customers, Developers, and Sales](https://www.conf42.com/Python_2023_Hila_Israeli_one_platform_product_revolution_customers_developers_sales) at Conf42 Python 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
