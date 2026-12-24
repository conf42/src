# Wire MobSF into Jenkins and every mobile build gets a security scan

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/mobsf-mobile-security-scans-in-jenkins

In short: Sheshananda Reddy Kandula of Adobe at Conf42 DevOps 2025 demos automating mobile app security scans with open source MobSF and a Jenkins pipeline.

Mobile teams now ship monthly, and security reviews didn't speed up to match. At Conf42 DevOps 2025, Sheshananda Reddy Kandula, senior security engineer at Adobe with 15 years in application security, showed a pragmatic fix: run the open source Mobile Security Framework (MobSF) in Docker and drive it from a Jenkins pipeline, so every APK or IPA gets a static scan, a scorecard and a PDF report without a human starting it.

It's a hands-on demo with a short intro to mobile risks. The goal, in his framing, is catching the low-hanging fruit early, not replacing a full manual assessment.

## Why mobile needs its own pipeline step

Sheshananda's context is familiar. Users carry 80 to 100 or more apps and actively use maybe half of them in a month, often without updates. Features used to launch on the web first and reach mobile once proven; now they must land on web, Android and iOS at once, with releases every month. And unlike a web app, a mobile app ships part of its logic to the device, where anyone can unpack the binary and read it.

He points to the OWASP Mobile Top 10 for 2024, highlighting improper credential usage and inadequate supply chain security. The supply chain point lands: app binaries that used to be 30 to 40 MB can now reach 300 to 400 MB, and most of that is bundled dependencies you didn't write.

## SAST, DAST and where MobSF fits

The two testing approaches get a quick definition. SAST analyses source or binary; DAST runs the app, exercises features and watches how it talks to the server and where it stores files, local storage or an external SD card. MobSF does static analysis out of the box and dynamic analysis if you set up a real device or emulator, which he leaves out of this demo.

The setup advice is simple: use the Docker image. Installing from source used to mean fighting Python and Java versions; the image comes ready. There's also a hosted MobSF Live if you're fine uploading your binary to someone else's server.

## The demo, step by step

Sheshananda uploads a sample Android APK in the MobSF web UI and follows the terminal as it hashes, extracts, parses and analyses the file. The report shows findings like an exported activity and a manifest explorer, and can be printed or downloaded.

The automation uses MobSF's REST API, and the Jenkins pipeline is short:

1. Store the MobSF API key in Jenkins credentials and set the MobSF URL as an environment variable.
2. Download the APK or IPA into the Jenkins workspace from wherever your builds land.
3. Upload it to MobSF and capture the hash in the response, which identifies the file.
4. Start the scan with that hash.
5. Fetch the scorecard, then download the PDF report.

The first run in the demo fails, for a reason anyone who has run a live demo will appreciate: the server hosting the APK hadn't been started. Once it was, the pipeline went green. Emailing the report is a configuration step he left for viewers to finish, and the script is attached to his slides.

## Where to take it next

From there, the pipeline can trigger on every new build, fail the job when results breach a policy you define, and notify the right people automatically. That's the DevSecOps payoff: efficiency and scale across many apps, and issues found before release instead of after.

## Who should watch

Mobile and DevOps engineers who own a Jenkins pipeline and have no mobile security step yet, and AppSec engineers who need to cover more apps than they have hours. If you already run MobSF in CI, the intro will be familiar.

## Related Conf42 talks

- Ashwin Kumar's [Securing Real Time Mobile Analytics: Identity Binding and Low Latency Authorization for Distributed Enterprise Data](https://www.conf42.com/DevSecOps_2026_Ashwin_Kumar_mobile_authorization_identity) looks at mobile security from the identity side.
- Mert Coskuner and Cenk Kalpakoglu's [Securing CI/CD runners through eBPF agent](https://www.conf42.com/Cloud_Native_2024_Mert_Coskuner_Cenk_Kalpakoglu_securing_ci_cd_runners) secures the pipeline that runs the scan.
- Sandeep Panghal and Juan Antonio Conde's [Automated DevSecOps maturity Assessment using Next-gen Technologies](https://www.conf42.com/DevOps_2023_Sandeep_Panghal_Juan_Antonio_Conde_automated_devsecops_maturity_assessment_nextgen) measures how far your DevSecOps practice has come.

[Watch Sheshananda Reddy Kandula's talk](https://www.conf42.com/DevOps_2025_Sheshananda_Reddy_Kandula_mobile_security_automation)

[Watch the talk on YouTube](https://youtu.be/_-lzjTcFi0M).

## Watch the talk

[Mobile Application Security Assessments Automation with MobSF and Jenkins pipeline](https://www.conf42.com/DevOps_2025_Sheshananda_Reddy_Kandula_mobile_security_automation) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
