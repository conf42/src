# Conf42 DevSecOps 2021 - security moves into the pull request

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/devsecops2021/conf42-devsecops-2021-roundup

In short: Conf42 DevSecOps 2021 roundup - the first edition, on scanning code and containers, policy as code, IaC done safely, secrets, and governance teams can live with

Conf42 DevSecOps 2021 was the first DevSecOps edition of Conf42, held online on December 2, 2021, with 25 talks. Its running argument: security that lives in a separate ticket queue doesn't happen. The talks that landed best moved the check to where engineers already work - the pull request, the CI pipeline, the Terraform plan - and made it fast enough that nobody tries to route around it.

Every talk is on the [Conf42 DevSecOps 2021 event page](https://www.conf42.com/devsecops2021) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrA6gwy1iBfYlq0NN75lQwsF).

## Can compliance live in Git instead of Jira?

Two gold sponsors opened with the same instinct. [Travis Gary](https://www.conf42.com/DevSecOps_2021_Travis_Gary_Infraascode_Jira_tickets), IT Director at Teleport, explained how the company passes SOC 2 Type II audits with Terraform and GitHub instead of change tickets: no amount of Jira tickets improves security, he argued, but reviewed, automated change in the developers' own tool does, and auditors can read the history. [Adelina Simion and Ross McFarlane](https://www.conf42.com/DevSecOps_2021_Adelina_Simion_Ross_McFarlane_custom_Code_Insight_tool_Form3) of Form3 showed Code Insight, the scanner they built as a GitHub app for 500-plus repositories in Go, Java, Terraform and YAML, so that even the quietest repo is scanned every 24 hours.

The bank version came from [Manuel Schuller](https://www.conf42.com/DevSecOps_2021_Manuel_Schuller_controlled_software_as_a_Transversal_Matter): a security pipeline of stages that every application pipeline must call, plus a bill of materials for each release, so controlled software stops being a manual sign-off. [Peter Maddison](https://www.conf42.com/DevSecOps_2021_Peter_Maddison_securing_your_pipes_TACO) of Xodiac proposed TACO, a straw man that gets architecture, compliance, security and development to agree on their minimum viable bureaucracy before the auditors arrive.

## Policy as code, from YAML to OPA

[Ismael Hommani and Tanguy Combe](https://www.conf42.com/DevSecOps_2021_Ismael_Hommani_Tanguy_Combe_compliance_as_code_cloud_custodian) of WeScale walked through Cloud Custodian, the Capital One rule engine that writes compliance as YAML filters and actions across AWS, Azure and Google Cloud. Datree supplied two talks: [Noaa Barki and Shimon Tolts](https://www.conf42.com/DevSecOps_2021_Noaa_Barki_Shimon_Tolts_centralized_policy_management_at_scale) on centralised policy management with OPA and their open source CLI, and [Eyar Zilberman](https://www.conf42.com/DevSecOps_2021_Eyar_Zilberman_kubernetes_schema_validation) on Kubernetes schema validation - what kubectl checks by default, what it doesn't in client mode, and how tools like kubeconform fill the gap, CRDs being the awkward part.

From the research side, [Radoslaw Piliszek](https://www.conf42.com/DevSecOps_2021_Radoslaw_Piliszek_Piacere_DevSecOps_automated) of 7bulls.com presented PIACERE, an EU Horizon 2020 project with twelve consortium members building tooling to write, verify and deploy trustworthy infrastructure as code.

## Infrastructure as code: fast, programmable, and wrong at scale

Terraform got the most stage time, mostly as a source of misconfigurations. [Pawel Piwosz](https://www.conf42.com/DevSecOps_2021_Pawel_Piwosz_security_testing_terraform_templates) of EPAM Systems compared three Terraform scanners - Checkov, Terrascan and tfsec - and reminded everyone that the average breach takes 280 days to identify and contain. [Eran Bibi](https://www.conf42.com/DevSecOps_2021_Eran_Bibi_Writing_Thousands_of_Lines_of_IaC) of Firefly shared lessons from thousands of lines of Terraform: embrace immutability, keep state files safe, read the cloud through data blocks, and never bypass the IaC pipeline. [Adarsh Shah](https://www.conf42.com/DevSecOps_2021_Adarsh_Shah_From_IaC_to_Environment_as_Code) of CompuZest argued that once you split IaC into many small runs, you need an environment-as-code layer over them to manage dependencies and drift.

[Josh Stella](https://www.conf42.com/DevSecOps_2021_Josh_Stella_Minimizing_the_Blast_Radius_of_a_Cloud_Breach) of Fugue skipped slides for a whiteboard and a real breach: cloud attacks chain several misconfigurations, and IAM is effectively the network, so it is where blast radius is decided. [Ryder Damen](https://www.conf42.com/DevSecOps_2021_Ryder_Damen_keep_your_startups_cloud_secure_solo) of Indeni Cloudrail covered the realistic case - the startup whose entire security team is one DevOps engineer - with the tools worth adding first.

## What's inside the artefact?

Supply chain was the other big thread, a year after SolarWinds. [Sven Ruppert](https://www.conf42.com/DevSecOps_2021_Sven_Ruppert_Quick_Wins_DevSecOps) of JFrog used that attack to argue for build metadata and scanning binaries as the quickest win. [Magno Logan](https://www.conf42.com/DevSecOps_2021_Magno_Logan_software_composition_analysis_101) of Trend Micro gave a software composition analysis 101 on knowing which open source components you ship. [Rob Richardson](https://www.conf42.com/DevSecOps_2021_Rob_Richardson_container_scanning_run_fast_stay_safe) of Cyral added container scanning to a pipeline and to production, noting that by default every container can talk to every other one. [Filipi Pires](https://www.conf42.com/DevSecOps_2021_Filipi_Pires_identification_of_vulnerabilities_in_your_project) of Senhasegura demonstrated SAST on source, bytecode and binaries, and [Mathieu Tortuyaux and Sayan Chowdhury](https://www.conf42.com/DevSecOps_2021_Mathieu_Tortuyaux_Sayan_Chowdhury_securing_hardening_containers_hosts) of Microsoft went one layer down, to hardening the container host OS itself. [Tal Melamed](https://www.conf42.com/DevSecOps_2021_Tal_Melamed_serverless_security_testing_secure_apps) of Contrast Security made the case that serverless needs its own security testing, because the function's permissions are where most of the risk sits.

## Secrets, data and devices

[Jeroen Willemsen](https://www.conf42.com/DevSecOps_2021_Jeroen_Willemsen_secretsmanagement) of Xebia toured every place secrets end up, from hard-coded strings to cloud vaults, using OWASP WrongSecrets as the example app. [Jhonnatan Gil Chaves](https://www.conf42.com/DevSecOps_2021_Jhonnatan_Gil_Chaves_secrets_cloud_kuberentes) of AppGate demoed the External Secrets Operator, pulling from AWS, Azure, GCP and Vault into Kubernetes. [Senthil Raja Chermapandian](https://www.conf42.com/DevSecOps_2021_Senthil_Raja_Chermapandian_Encrypting_Data_Rest_cloudnative_apps) of Ericsson laid out patterns for encrypting data at rest in cloud-native apps, and [Jonathan Williams](https://www.conf42.com/DevSecOps_2021_Jonathan_Williams_IoT_Security_Threats) of Twilio IoT brought the scariest number of the day: 1.51 billion IoT devices breached in the first half of 2021.

## Culture, automation, and a hunt

[Christopher Van Der Made](https://www.conf42.com/DevSecOps_2021_Christopher_Van_Der_Made_automate_threat_hunting_workflows) of Cisco automated threat hunting, because there is too much telemetry for a human to read. And [Matty Stratton](https://www.conf42.com/DevSecOps_2021_Matty_Stratton_From_DevOps_to_Cloud_Engineering) of Pulumi zoomed out, from the first DevOpsDays in Ghent in 2009 to cloud engineering, with a reminder that you can't change culture directly, only the behaviour around it.

## Sponsors

Thanks to gold sponsors [Form3](https://www.form3.tech/) and [Teleport](https://goteleport.com/), and silver sponsors [CompuZest](https://compuzest.com/), [Datree](https://www.datree.io/), [EPAM](https://careers.epam-poland.pl), [Fugue](https://www.fugue.co/conf42), [Opsera](https://www.opsera.io/), [Practical DevSecOps](https://www.practical-devsecops.com/), [Senhasegura](https://senhasegura.com/), [Trend Micro](https://www.trendmicro.com/en_gb/business.html), [WeScale](https://www.wescale.fr/) and [Xebia](https://xebia.com/). Several of them also put engineers on stage.

The series came back as [Conf42 DevSecOps 2022](https://www.conf42.com/devsecops2022) and has run every year since, still trying to make the secure path the fast one.
