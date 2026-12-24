# How Analog Devices runs CI on real ARM and FPGA boards

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/hardware-test-harness-arm-fpga-jenkins

In short: Stefan Raus of Analog Devices at Conf42 DevOps 2025 on a hardware test harness with Jenkins, Artifactory, NetBox, golden boot files and results on GitHub PRs.

Software CI gets to throw away a broken container. Hardware CI has a board stuck mid-boot on a desk somewhere. At Conf42 DevOps 2025, [Stefan Raus](https://www.conf42.com/DevOps_2025_Stefan_Raus_arm_fpga_testing), DevOps Engineer at Analog Devices, walked through the Hardware Test Harness his team built to test software on ARM and FPGA platforms automatically, including how it recovers boards from bad states without a human.

This is a real system description with architecture and lessons learned, not a vendor pitch.

## The thing under test: Kuiper Linux

The target is Analog Devices Kuiper, a free, open-source Linux distribution customised for Analog Devices signal chains, shipping device drivers, prebuilt boot files for FPGA and Raspberry Pi-based solutions, libraries and examples. It runs on AMD and Intel FPGA platforms, Raspberry Pi and NXP, and has its own package repository. Commercial test frameworks were either built for application-level testing or tied to a single hardware platform, so the team wrote their own.

## From pull request to physical board

The flow starts with a push or pull request to one of many monitored repositories (HDL, Linux, libraries, applications). After the build, binaries go to JFrog Artifactory, and a main Jenkins job downloads them, writes them to the boards attached to each agent, and runs tests in parallel. Tests are mostly Python, tagged by hardware compatibility.

Two design choices are explained well. Artifactory sits in the middle because the harness spans multiple physical locations, it buffers concurrency across many repos, and it versions binaries. Jenkins agents are physical machines because they control the hardware directly: power, UART, Ethernet and sometimes JTAG. Some build servers are physical too, for compute or paid licences like Xilinx and MATLAB.

## Nebula, NetBox and shared libraries

The supporting tools are where it gets interesting. Nebula, built in-house, is a set of Python scripts that manage hardware connections: UART commands, Ethernet IPs, file transfers over SSH, plus power distribution units and USB SD card muxes for physical reboots. NetBox, originally for documenting network racks, tracks every device under test and generates Nebula's YAML configuration (platform, attached board, addresses, PDU outlet, USB). Jenkins shared libraries hold common Groovy steps reused across pipelines.

Behind the combined diagram are over 100 CI pipelines in Azure, GitHub Actions or Jenkins and about 15 physical build servers.

## Closing the loop on GitHub

Results visualisation went through stages: raw Jenkins status, Blue Ocean, JUnit XML, then Logstash, Elasticsearch and Kibana dashboards. Each still needed a developer to go and look. The fix was posting hardware results back to the GitHub pull request without leaking internal IPs or Jenkins links, using result parsing, SSH tunnelling and summaries via Gist. That let them enable required status checks, so only changes that build and pass tests can merge. His colleague [Bianca Popu covered that integration in her own talk](https://www.conf42.com/DevOps_2025_Bianca_Popu_github_infrastructure_testing), and [Andreea Andrisan covered the Kuiper release strategy](https://www.conf42.com/DevOps_2025_Andreea_Andrisan_linux_distro_release), both at the same event.

## Golden files bring boards back

The final piece is recovery. Faulty boot files from CI can hang a board during boot. The harness detects that and restores a set of golden files, the last boot files that passed, so the board is ready for the next run. Only physical damage still needs a person. Agents run in Docker so one machine can host several setups, and boards are locked only while tests run, leaving them available for remote debugging the rest of the time.

## Who should watch

Embedded, FPGA and silicon teams trying to move beyond a bench of manually flashed boards, and DevOps engineers asked to bring CI to hardware for the first time.

## Related Conf42 talks

- [Jena Abraham of Intel on machine learning in hardware verification for high-speed protocol testing](https://www.conf42.com/Machine_Learning_2025_Jena_Abraham_hardware_verification_innovations) at Conf42 Machine Learning 2025
- [Sumaiyya Fatima of General Motors on scalable HIL architecture for software-defined vehicles](https://www.conf42.com/Observability_2026_Sumaiyya_Fatima_automotive_embedded_simulation) at Conf42 Observability 2026
- [Tilda Udufo on what CI/CD can't catch](https://www.conf42.com/DevOps_2026_Tilda_Udufo_cicd_quality_testing) at Conf42 DevOps 2026

[Watch Stefan Raus's talk](https://www.conf42.com/DevOps_2025_Stefan_Raus_arm_fpga_testing)

[Watch the talk on YouTube](https://youtu.be/Ic-dToqBe_8).

## Watch the talk

[Advanced Test Harness Infrastructure for Validating ARM and FPGA-based Systems](https://www.conf42.com/DevOps_2025_Stefan_Raus_arm_fpga_testing) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
