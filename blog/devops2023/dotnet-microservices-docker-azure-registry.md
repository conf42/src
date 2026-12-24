# From dotnet new to Azure Container Registry, one Dockerfile at a time

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/dotnet-microservices-docker-azure-registry

In short: Hamida Rebai (Microsoft) at Conf42 DevOps 2023 on containerising .NET microservices with Docker and pushing images to Azure Container Registry

Microservices and containers get mentioned in the same breath so often that it is easy to forget they are separate decisions. At Conf42 DevOps 2023, Hamida Rebai, Microsoft MVP in Developer Technologies and a cloud application architect, makes the distinction explicit, then walks through containerising an ASP.NET Core Web API with Docker and publishing it to Azure Container Registry and Docker Hub, from both Visual Studio 2022 and Visual Studio Code.

It is a beginner-to-intermediate talk: a theory half on microservices and containers, then a long, click-by-click demo.

## What makes a service a microservice?

Her checklist: services are small, independent and loosely coupled; each is a separate code base a small team can manage; each deploys independently; each persists its own data rather than sharing a data layer; they talk through well-defined APIs and hide their internals; and they do not need to share a technology stack. Around them sit management (placing services on nodes, detecting failures, rebalancing), service discovery, an identity provider and an API gateway.

The gateway gets the most attention. Without one, clients call front-end services directly, which couples them to how the back end is decomposed and makes refactoring harder. With one, you get a single entry point that can also handle authentication, logging, SSL termination, rate limiting and load balancing. And a caveat she is careful to state: "The microservices architectures offer tremendous benefits, but it's not a silver bullet," Rebai said at Conf42 DevOps 2023.

## Containers are not only for microservices

A container packages an app with its configuration and dependencies into one deployable unit, with a much smaller footprint than a VM image. An image is the immutable snapshot a container runs from; it can be duplicated, shared or deleted, never changed. Her practical point for .NET shops: you can containerise a monolith just to get isolated test environments and kill missing-dependency surprises in production, even on the traditional .NET Framework with Windows containers, without migrating to .NET 6 or 7 first. For new services, she recommends the latest .NET.

## A multi-stage Dockerfile, line by line

The demo starts from the ASP.NET Core Web API template with Docker support enabled (or added later via Add, then Docker Support). She explains the generated file:

- A build stage based on the official .NET 7 SDK image, so all build tooling comes from Microsoft's image.
- `WORKDIR` so later commands can use relative paths.
- Copy only the `.csproj` files and run `dotnet restore` first. Each command creates a cached layer, and project files change rarely, so restores are reused.
- Copy the rest of the source and run `dotnet publish`.
- A runtime stage with its own working directory, port 80 exposed, and an `ENTRYPOINT` running the published DLL.
- A `.dockerignore` to keep the build context small.

In VS Code she does the same with the Docker extension's add-Dockerfile command, builds with `docker build -t`, and runs the container from the terminal.

## Tags, registries and where to run it

"Docker tags are just an alias for an image id," she says, comparing them to Git commits: several tags can point at the same image. She adds a second tag through the Docker extension, then creates an Azure Container Registry in the portal (Basic, Standard or Premium SKU, optional private networking and customer-managed keys) and again with `az acr create` in Azure Cloud Shell. Publishing works from Visual Studio's Publish dialog or by pushing from VS Code; the same flow targets Docker Hub for public images.

Her closing map of Azure options: Container Registry for private images, Docker Hub for public ones, Azure Container Instances or App Service for a single container, and Azure Kubernetes Service for full orchestration with autoscaling and service discovery. For the in-between, she points to Azure Container Apps, because, in her words, "The problem is Kubernetes is extremely difficult to use".

## Who should watch

.NET developers containerising their first service, or teams on the classic .NET Framework wondering whether Docker is worth it before a migration. Experienced container users can skip to the Dockerfile walkthrough.

## Related Conf42 talks

- JJ Asghar on [deploying a simple Python app to Kubernetes and OpenShift](https://www.conf42.com/Python_2022_JJ_Asghar_deploying_simple_app_kubernetes_openshift) at Conf42 Python 2022.
- Justin Dearing on [Docker and devcontainers on Windows without Docker Desktop](https://www.conf42.com/Python_2025_Justin_Dearing_docker_windows_devcontainers) at Conf42 Python 2025.
- Mary Grygleski on [stateful microservices with Open Liberty in Kubernetes](https://www.conf42.com/Cloud_Native_2021_Mary_Grygleski_stateful_microservices_open_liberty_kubernetes) at Conf42 Cloud Native 2021.

[Watch Hamida Rebai's talk](https://www.conf42.com/DevOps_2023_Hamida_Rebai_net_microservices_docker_ecosystem)

[Watch the talk on YouTube](https://youtu.be/rhUwyieqdi8).

## Watch the talk

[Architecting .NET Microservices in a Docker Ecosystem](https://www.conf42.com/DevOps_2023_Hamida_Rebai_net_microservices_docker_ecosystem) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
