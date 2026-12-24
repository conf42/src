# Rust has no Lambda runtime, so ship your own inside the binary

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/rust-lambda-cargo-lambda-sam

In short: Luciano Mammino (fourTheorem) at Conf42 Cloud Native 2023 on writing AWS Lambda functions in Rust with Cargo Lambda, SAM and power tuning

AWS Lambda bills you for memory multiplied by time, and Rust is very good at using less of both. At Conf42 Cloud Native 2023, Luciano Mammino, Senior Architect at fourTheorem, AWS Serverless Hero and co-author of Node.js Design Patterns, shows how to run Rust on Lambda even though AWS has no managed Rust runtime: you compile the runtime and your handler into one binary, and Cargo Lambda makes that nearly painless. Then he pairs it with AWS SAM for the rest of the infrastructure and with Lambda Power Tuning to find the cheapest memory setting.

## Why Rust on Lambda at all?

His argument starts with the pricing model. You pick memory, you pay memory times milliseconds, and CPU is not a separate knob: it scales with memory up to six vCPUs. His worked example, 512 MB running for the full 15-minute maximum, comes out at less than a cent. So the two dimensions you pay for are exactly the two Rust is good at, raw performance and a small memory footprint.

He also likes Rust for reasons beyond the bill: no null, an error-handling system that makes you deal with the missing value, a modern toolchain with Cargo built in, and an ecosystem he found surprisingly mature for a language first released in 2015. He has no hard benchmark for it, but in his own measurements cold starts are very good. The case is strongest for functions that run thousands or hundreds of thousands of times a day.

## How do you run Rust without a Rust runtime?

Lambda's managed runtimes cover Node.js, Python, Java, .NET, Go and Ruby. Rust goes through a custom runtime, built with the AWS Lambda Rust Runtime library. Your `main` calls `lambda_runtime::run` with your handler, so the runtime and your code end up in one process and one binary.

He is fair about the trade-off. With a managed runtime AWS patches security for you; with a custom one, applying updates means recompiling and shipping a new version yourself. In exchange you get better performance (less message passing between runtime and handler) and more control: middlewares, generic services, even a web framework embedded in the function.

## Cargo Lambda, from new to deployed

Cargo Lambda is a Cargo subcommand for creating, testing and deploying Rust functions, and its best trick is cross-compiling for Linux on ARM from Windows, macOS or Linux. ARM is generally cheaper on Lambda and can be faster. The commands map to the lifecycle: `cargo lambda new`, `watch` (a local emulator that restarts on every change), `invoke`, `build --release` and `deploy`.

The live demo scaffolds an SQS-triggered function with the event types already wired in (lambda_events, lambda_runtime, Tokio, tracing), loops over the records, logs each message ID and body as structured logs, and returns the number of messages processed. The first `invoke` with an empty payload fails to deserialise, which is Rust being Rust in the best way. A copy-pasted JSON event with curly quotes fails too, which is the web being the web. After the fix the function reports two messages processed locally, gets deployed with its role and log group created for it, and gives the same answer in the AWS console.

## SAM for everything that is not the function

Real projects need buckets, tables, permissions and more than one function, so he reaches for AWS SAM: YAML templates that transform into CloudFormation, so you keep rollbacks and change sets. With experimental features enabled, recent SAM versions build Rust functions through Cargo Lambda, so you get SAM's infrastructure and Cargo Lambda's emulator and cross-compilation together.

His full example is personal. He is from Sicily, near Mount Etna, and built a Lambda that runs every hour, pulls earthquake data for Italy and nearby, filters by distance and magnitude, and on a match emits an EventBridge event that logs it and emails him through SNS, so he can call his family straight away. The repository is public.

## Where is the memory sweet spot?

Because CPU follows memory, more memory can be cheaper if it makes the function finish much faster. You cannot work it out in advance, he says; you measure. AWS Lambda Power Tuning is a Step Functions workflow that runs your function across memory configurations and plots time against cost. In his example the sweet spot sits around 1024 MB, where execution time has dropped sharply and cost is only starting to climb.

## Is learning Rust worth it?

He does not pretend it is easy, especially coming from JavaScript or Python, and he has been learning it in his spare time for about three and a half years. His answer is still yes: "learning rust on its own, it's a good investment," Luciano Mammino said at Conf42 Cloud Native 2023, because it also changed how he writes Python and Node.js.

## Who should watch

Serverless developers with a hot, expensive function, and Rust developers curious about Lambda. Some of the tooling was marked experimental at the time, so check current docs before copying commands.

## Related Conf42 talks

- Yan Cui on [patterns for efficient serverless](https://www.conf42.com/Cloud_Native_2024_Yan_Cui_patterns_efficient_serverless).
- Sam Williams on [a serverless-first SaaS startup in 30 days](https://www.conf42.com/Cloud_Native_2023_Sam_Williams_serverless_first_saas_startup_in_30_days) at the same event.
- Moshe Zadka on [PyO3 and Rust for Python developers](https://www.conf42.com/Python_2023_Moshe_Zadka_pyo3_rust).

[Watch Luciano Mammino's talk](https://www.conf42.com/Cloud_Native_2023_Luciano_Mammino_lambdas_rust)

[Watch the talk on YouTube](https://youtu.be/jJjdKJHqKkI).

## Watch the talk

[Your Lambdas, In Rust!](https://www.conf42.com/Cloud_Native_2023_Luciano_Mammino_lambdas_rust) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
