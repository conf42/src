# On AWS Lambda you pay for memory times milliseconds, which is why Rust fits

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/rustlang2023/rust-lambda-pays-for-less-memory

In short: Roman Boiko (AWS) at Conf42 Rustlang 2023 on why Rust suits AWS Lambda pricing, rewriting only hot functions, cargo lambda and Rust Lambda extensions

AWS Lambda bills you for memory multiplied by time, so a language that needs less of both pays twice. At Conf42 Rustlang 2023, [Roman Boiko](https://www.conf42.com/Rustlang_2023_Roman_Boiko_serverless_workloads), Senior Specialist Solutions Architect for Serverless at AWS, makes the case that Rust is the best fit for Lambda functions, shows how to start one with cargo lambda, and points to a second, less obvious use: Lambda extensions.

He admits he started out sceptical about using Rust as his main language for Lambda, and changed his mind because of how the Lambda runtime runs your code.

## How does Lambda pricing reward Rust?

The only hardware knob on a Lambda function is memory, up to 10 GB, and CPU is allocated in proportion to it. At about 1,800 MB you get the equivalent of one full vCPU, and at the maximum you get six. Billing has two parts: the number of requests and duration in GB-seconds, metered per millisecond. So 100 ms at 2 GB costs the same as 200 ms at 1 GB. If a function runs faster and in less memory, you pay less on both axes, and that is where Rust comes in.

As evidence he points to public comparisons: a Hello World benchmark across runtimes and head-to-heads of Python and Node.js against Rust, plus a quote from Alan Ning of Tenable.io: a 75% reduction in CPU usage and a 95% reduction in memory usage in production after moving to Rust.

## Do you have to rewrite everything?

No, and his customer stories are the most useful part of the talk. One customer ran mostly on Node.js until certain workloads needed lower latency. After rebuilding some of them in Rust, they got the same or better performance at lower memory settings than on Node or Go, and the bill fell with it.

Another team had a Node.js serverless app with hundreds of functions but found that "almost every request coming into their system hit those two or three lambda functions." They rewrote only those three in Rust, got large latency and cost gains because those were the hottest paths, and kept Node.js everywhere else. His advice: if you've already invested in serverless, find the most critical functions and rewrite those first.

He adds a sustainability angle. Serverless already avoids running idle resources around the clock, and more efficient code helps further. The slides quote AWS's Shane Miller and Carl Lerche estimating that broad adoption of C and Rust could cut compute energy use by 50%. And even if you never write Rust yourself, Lambda isolates workloads in Firecracker microVMs, which are written in Rust.

## What does a Rust Lambda look like?

Rust on Lambda runs as a custom runtime, but you don't build one yourself. The open source Rust runtime for AWS Lambda handles the protocol, and `lambda_http` adds a layer for API Gateway events. His sample is the classic API Gateway to Lambda to DynamoDB app, using the AWS SDK for Rust.

- Bootstrap with cargo lambda (`cargo lambda new`), which also builds, tests locally, cross-compiles for x86 and Arm, and deploys. It doesn't care whether you use Terraform, SAM or CDK.
- The handler gets the event, can log to CloudWatch with `println!` or the tracing crate, use the ephemeral `/tmp` file system and call other services, and returns a `Result`.
- `main` is annotated with `#[tokio::main]`. Create SDK clients and load configuration there, during the init phase, so later invocations reuse them.
- Package as a zip (his suggested default) or a container image.

## Extensions are where Rust is hard to argue with

Lambda extensions are companion processes in the same execution environment: they capture diagnostics, instrument code, fetch configuration or secrets, or add security guardrails. External extensions run as a separate process and can be in a different language from the function. The catch is that they share memory, CPU and disk I/O with your function, so a heavy extension slows it down. That's why he sees many extensions now written in Rust. cargo lambda can bootstrap one too, with handlers for invoke and shutdown events.

His favourite example is the Lambda Web Adapter, written by a colleague: a Rust extension that turns API Gateway events back into ordinary HTTP calls to a port inside the sandbox, so Express.js, Flask or PHP apps can run on Lambda without code changes.

## Who should watch

Teams already on Lambda looking at cost or latency, and Rust developers curious about serverless. It's a clear AWS-focused introduction rather than a benchmark study.

## Related Conf42 talks

- Luciano Mammino on [writing Lambdas in Rust](https://www.conf42.com/Cloud_Native_2023_Luciano_Mammino_lambdas_rust) at Conf42 Cloud Native 2023.
- Luca Bianchi on [blazing fast serverless](https://www.conf42.com/Rustlang_2022_Luca_Bianchi_blazing_fast_serverless) at Conf42 Rustlang 2022.
- Peter Kehl on [Deta.Space and Shuttle.rs for Rust apps](https://www.conf42.com/Rustlang_2023_Peter_Kehl_detaspace_shuttlers), also at Conf42 Rustlang 2023.

[Watch Roman Boiko's talk](https://www.conf42.com/Rustlang_2023_Roman_Boiko_serverless_workloads)

[Watch the talk on YouTube](https://youtu.be/CAnNj-cBGxY).

## Watch the talk

[Why should you use Rust for Serverless workloads?](https://www.conf42.com/Rustlang_2023_Roman_Boiko_serverless_workloads) at Conf42 Rustlang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
