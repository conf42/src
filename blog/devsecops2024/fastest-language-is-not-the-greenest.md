# The fastest language is not the greenest, and idle servers are the reason

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/fastest-language-is-not-the-greenest

In short: Clifton Reddy (American National) at Conf42 DevSecOps 2024 on measuring software carbon with SCI and cutting idle waste with serverless, Wasm and GraalVM

Rewriting everything in C will not save the planet if the server spends the rest of the hour idling at 60% of peak power. At Conf42 DevSecOps 2024, Clifton Reddy, Web Consultant and Manager at American National, argues for treating carbon like any other architectural concern, next to performance, security and cost, and walks through how to measure it with the Green Software Foundation's Software Carbon Intensity specification and where the real waste sits.

His framing device: code red means a security problem, so code green should mean a carbon one.

## How do you put a number on software carbon?

Reddy starts with a map of grid carbon intensity, the greenhouse gas emitted per unit of electricity, and points at Electricity Maps for real-time data. If you run workloads in several clouds and regions, he suggests a pet project: check how much the same job emits depending on where and when it runs.

For the software itself he uses SCI, the Green Software Foundation's Software Carbon Intensity specification, which is also an ISO standard. SCI is carbon per functional unit: ((E × L) + M) / R, where E is the energy the software consumes, L the location-based marginal carbon intensity of the grid, M the embodied emissions of the hardware, and R the functional unit, such as one API call or one batch job. The functional unit is the useful bit. It turns a vague claim of being green into a number you can track per request, and compare between releases.

He is in the leadership group of a Green Software Foundation chapter, and lists the foundation's Impact Framework and Carbon Aware SDK among the tools to measure with.

## Is the fastest language the most efficient?

He leans on a research paper that ran the same benchmarks across many languages on the same hardware and measured energy with Intel's RAPL (Running Average Power Limit). He picks two benchmarks: binary-trees, where C used the least energy, and regex-redux, where TypeScript did. No single language wins everything.

Then the twist: even fast code doesn't help if the machine idles afterwards. He cites the PowerNap research, which found typical server utilisation below 30% while idle servers still draw 60% of their peak power. Containers don't automatically fix it either; a CAST AI study found that only 13% of provisioned CPUs and 20% of memory are actually used in cloud computing. Clifton Reddy said at Conf42 DevSecOps 2024: "The fastest language is not always the most energy efficient."

## So where does the waste go?

Into idle capacity. His answer is resource density, packing more useful compute into the same power and cooling, and he walks through three ways to get it:

- **Serverless**: functions scale with demand, terminate when done and run in micro VMs or containers packed densely on shared hardware. The catch is cold starts, functions that are rarely invoked but kept running, vendor lock-in and weak local development and CI/CD support.
- **WebAssembly with WASI**: a portable binary format that runs at near-native speed in a sandbox, with WASI giving it standard access to files, network and time outside the browser. He compares a Wasm app starting in 52 milliseconds with 250 milliseconds for an AWS serverless function, says Wasm has no concept of a cold start, and quotes Docker founder Solomon Hykes saying that Docker would not have been needed if Wasm and WASI had existed in 2008.
- **GraalVM**: ahead-of-time compilation of Java into native executables that start instantly, skip JIT warm-up and use less CPU and memory.

## What can a DevOps team change on Monday?

The operations list is practical. Monitor resource use constantly. Schedule builds and deploys for the hours when your cloud provider's grid is greener. Track and report emissions automatically. Use autoscaling and load balancing to stop over-provisioning. Consider a provider with renewable energy and efficient data centres. And his best idea: check the SCI score during build and deploy and suggest changes when it rises, the same way a pipeline fails on a test coverage drop.

He closes honestly: no language, runtime or operational style gets you to zero carbon. A combination of them gets the number down.

## Who should watch?

Engineers and managers who want a starting point on green software that goes beyond turning off unused instances, and anyone looking for a measurement model to put in a pipeline. The SCI formula and the idle-power numbers are the parts to take away.

## Related Conf42 talks

- Neel Shah on [green, sustainable software](https://www.conf42.com/DevOps_2024_Neel_Shah_green_sustainable_software) at Conf42 DevOps 2024.
- Sohan Maheshwar on [the future of the cloud with WebAssembly](https://www.conf42.com/Cloud_Native_2024_Sohan_Maheshwar_future_cloud_webassembly) at Conf42 Cloud Native 2024.
- Thorsten Hans on [serverless WebAssembly](https://www.conf42.com/Golang_2024_Thorsten_Hans_serverless_webassembly) at Conf42 Golang 2024.

[Watch Clifton Reddy's talk](https://www.conf42.com/DevSecOps_2024_Clifton_Reddy_green_code_sustainable)

[Watch the talk on YouTube](https://youtu.be/dELeVv-ibKM).

## Watch the talk

[Green Code: Transforming DevOps for a Sustainable Future](https://www.conf42.com/DevSecOps_2024_Clifton_Reddy_green_code_sustainable) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
