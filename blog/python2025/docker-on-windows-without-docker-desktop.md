# Four ways to run containers on Windows without Docker Desktop

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/docker-on-windows-without-docker-desktop

In short: At Conf42 Python 2025, Justin Dearing of Neudesic shows free ways to run Linux and Windows containers on Windows 10/11 without a Docker Desktop licence.

If your company is too big to use Docker Desktop for free, you can still run containers on Windows. In a lightning talk at Conf42 Python 2025, Justin Dearing, Principal Consultant at Neudesic, walks through the free routes: Dev Containers on WSL, the Docker engine binaries for Windows containers, Podman, Rancher Desktop and containerd with nerdctl.

His motivation is practical. Neudesic gives him a Docker licence, but consultants often work on a client's laptop or virtual desktop where nobody bought one.

## The easiest path: let Dev Containers set up WSL for you

For a Python developer in Visual Studio Code, the shortest route is the Dev Containers extension. Create a dev container (he picks a Python image with zsh) and, if there is no Docker yet, VS Code offers to install a WSL distribution, installs Ubuntu, puts Docker inside it and wires VS Code up to use it.

The catch: that Docker lives inside the WSL distribution. Without extra socket configuration you can't reach it from Windows itself. For playing with Linux containers, Justin says, just open the Ubuntu shell and use it there.

Prerequisites matter here. You need WSL, Hyper-V and the Windows containers feature enabled, which needs an admin if you aren't one. After that, an unprivileged user can install WSL distributions freely.

## Windows containers: two binaries and some registry work

For Windows containers, Docker publishes the engine as a free download (the static binaries, which he finds by searching for Docker Community Edition). It is a zip with two files, `docker.exe` and `dockerd.exe`; version 27.5.1 at recording time. Justin unzips it from plain `cmd`, because Windows now ships curl and BSD tar, and BSD tar can extract zip files.

Then you add the folder to PATH, either per user under `HKEY_CURRENT_USER\Environment` or machine-wide under the session manager environment key, and run `dockerd --register-service`. Now Docker is a Windows service you can start and stop like IIS.

Two configuration notes in `ProgramData\docker\config\daemon.json` save pain. Create a `docker-users` group and set it there, because with UAC on even an admin can't run the docker command by default. And if you need older 2019-based Windows containers on a newer host, look at Hyper-V isolation instead of process isolation. Installing this route needs local admin rights.

## Podman, Rancher Desktop, containerd

Podman is the daemonless, open-source reimplementation sponsored by IBM (Neudesic is an IBM company, though he stresses he doesn't know the Podman team). It runs rootless, its CLI matches Docker's, and it comes with a desktop GUI. It only does Linux containers, and his caution is that Dev Containers with Podman can be awkward: renaming the binary to `docker` mostly works, except when it doesn't. He also runs his kid's Minecraft server on it, which he counts as "pretty close to production".

Rancher Desktop from SUSE wraps similar tools in a GUI and adds Kubernetes options; he has used it but doesn't demo it. Finally, containerd with nerdctl is a fully open-source pairing whose Windows container support is less mature. He suggests it mainly if containerd is already part of your Kubernetes setup.

## Who should watch

Windows developers and consultants who need containers without a licence conversation will get a working recipe in a few minutes. If you're on macOS or Linux, skip it.

## Related Conf42 talks

- [Yshay Yaacobi on using development containers for instant developer onboarding](https://www.conf42.com/Python_2022_Yshay_Yaacobi_instant_selfcontained_development_environments), the why behind the Dev Containers route.
- [Eti Ijeoma: Optimizing Cache Usage in Docker Builds](https://www.conf42.com/Cloud_Native_2025_Eti_Ijeoma_docker_cache_efficiency), for once the engine is running.
- [Hamida Rebai: Architecting .NET Microservices in a Docker Ecosystem](https://www.conf42.com/DevOps_2023_Hamida_Rebai_net_microservices_docker_ecosystem), another view from the Windows side of containers.

[Watch Justin Dearing's talk](https://www.conf42.com/Python_2025_Justin_Dearing_docker_windows_devcontainers)

[Watch the talk on YouTube](https://youtu.be/A7-bZPYk9_Q).

## Watch the talk

[Docker and Devcontainers on Windows Without Docker Desktop](https://www.conf42.com/Python_2025_Justin_Dearing_docker_windows_devcontainers) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
