# The bug that owns your container is usually in code you didn't write

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/cloud2021/hacking-docker-images-imagemagick-spring

In short: Brian Vermeer (Snyk) at Conf42 Cloud Native 2021 on Docker image security, shown by hacking an outdated ImageMagick and a vulnerable Spring Data REST

Putting an application in a container doesn't seal it off from the world; the container ships its own operating system, binaries and dependencies, and each one is attack surface. At Conf42 Cloud Native 2021, [Brian Vermeer](https://www.conf42.com/Cloud_Native_2021_Brian_Vermeer_containers_breaking_in), Developer Advocate at Snyk and Java Champion, went through Docker image best practices and proved the point twice by getting remote code execution in apps whose own code was fine.

## Why isn't a container a safe box?

A real-world container, a soda can or a lunch box, keeps the outside out. Software containers need two-way traffic: a UI, a database connection, incoming requests. And everything inside is your responsibility. His slides put Docker Hub at 1 billion container image downloads a week, so the defaults people start from matter.

## Start from less

Tip one: prefer minimal base images. In Snyk's late-2019 research, all ten of the most popular free images on Docker Hub had known vulnerabilities by default. The untagged node image, for example, sat on a full Debian install. Switching Debian to Debian slim already removes a pile of issues; Alpine or Fedora may remove more. For OpenJDK 11, the default image was Ubuntu-based with 25 known vulnerabilities, mostly from the OS rather than the JDK. "What you do not have in your container cannot harm you," Brian Vermeer said at Conf42 Cloud Native 2021.

## Don't run as root, and check whether a user already exists

Least privilege: create a system user with no password, home directory or shell, give it ownership of the app folder only, and switch to it with a USER line, because creating the user without switching still runs everything as root. The node image already ships a node user; many people never call it. Security is a chain of attacks, he says, so each link you harden limits how far the next step goes.

## Scan, rebuild, monitor

Most teams scan their application and forget the OS layer they ship. He shows the Snyk CLI testing a node 10 image and suggesting a better base image, then a monitor command that snapshots the image and alerts daily on new vulnerabilities and fixes. Two numbers from the slides: 44% of Docker image vulnerabilities can be fixed with newer base images, and 20% just by rebuilding. FROM ubuntu:latest today isn't the latest in three weeks, so rebuild regularly with no cache, even if your code hasn't changed a character.

## What can go wrong? Demo one: ImageTragick

A small Node.js app resizes uploaded pictures for Twitter using ImageMagick, an outdated version with improper input validation. A crafted file named like a JPEG breaks out of a URL with a pipe and runs touch; an empty file appears in the container. A second payload fetches a script from the host via host.docker.internal, downloads and unpacks a Netcat tarball, and opens a reverse shell to his machine. The application code did nothing wrong; the binary shipped with the image did.

## Your dependencies are in the container too

Lint the Dockerfile itself: he uses hadolint, which catches things like ADD where COPY belongs. Then look at the app: most of the binary is frameworks and libraries, and most of their vulnerabilities sit in indirect dependencies several levels deep.

## Demo two: the grocery list that runs commands

A Spring Boot grocery list (beans for 50 cents, milk for $1.09) uses Spring Data REST to turn a CRUD repository into endpoints. In the vulnerable version, a PATCH request to the item endpoint carries a JSON body that the server evaluates as Spring Expression Language, so he gets the runtime, executes a command and reads /etc/passwd back. Run that container as root and an attacker can read and write a lot more.

## Build big, ship small

Multi-stage builds separate the factory from the car: build with a Maven and JDK image, then copy only the jar into a JRE-on-Alpine image. His example went from 631 MB to 132 MB. It also keeps build-time secrets out of production; a registry token used during a node 12 build stays in the build stage instead of lingering in the layer history.

## Who should watch

Developers who write Dockerfiles and have never tried attacking their own images. The demos make the case better than any checklist. Snyk is his employer and the scanner on screen, and he notes the tooling shown can be used for free.

## Related Conf42 talks

- Mofizur Rahman's [Kubernetes security jumpstart](https://www.conf42.com/Cloud_Native_2021_Mofizur_Rahman_kubernetes_security_jumpstart) at the same event.
- Matt Jarvis on [continuous security pipelines](https://www.conf42.com/Cloud_Native_2021_Matt_Jarvis_conunuous_security_pipelines).
- Adam Gordon Bell on [compiling containers](https://www.conf42.com/Cloud_Native_2021_Adam_Gordon_Bell_compiling_containers).

[Watch the talk on YouTube](https://youtu.be/YVUDklRY9m4).

## Watch the talk

[Securing Containers by Breaking In](https://www.conf42.com/Cloud_Native_2021_Brian_Vermeer_containers_breaking_in) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
