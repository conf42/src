# Rust on AWS Lambda answered in 4 ms where Node took 60

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/rustlang2022/rust-lambda-cold-starts-versus-node

In short: Luca Bianchi (Neosperience) at Conf42 Rustlang 2022 on why Rust cuts Lambda cold starts and run time, and how to start with AWS SAM

On AWS Lambda you pay per millisecond and wait on every cold start, so the runtime you pick shows up on the bill. Luca Bianchi, CTO at Neosperience and an AWS Hero, makes the case at Conf42 Rustlang 2022 that Rust is the unfair advantage among Lambda runtimes: in his comparison it was at least twice as fast as equivalent Node.js code, and in the best case 4 ms against 60 ms.

A note on scope: the abstract describes a Kinesis churn-prediction pipeline and a Python comparison. The talk as recorded is shorter and simpler, a serverless primer, a DynamoDB example scaffolded with AWS SAM, and a Rust versus Node benchmark. Treat it as a first talk on Rust for Lambda.

## What does serverless remove from your plate?

Bianchi peels the stack layer by layer: no servers to buy, no VMs to size (so no paying for idle and no VM disaster recovery), no operating system to patch, no schedulers or containers to manage. What remains is your code, invoked by the platform. Borrowing Patrick Debois's term, he goes one step further. Bianchi said at Conf42 Rustlang 2022 that "serverless is serviceful because you can focus directly on what is providing added value for your customers."

In practice that means configuring managed services rather than writing them: Amazon API Gateway for REST and websockets, AWS AppSync for GraphQL, with scaling, firewalls and monitoring that come with them, and business logic in Lambda functions.

## Where does the time go in a Lambda?

Each invocation runs in a micro virtual machine that Lambda builds on demand: start the container, the runtime, any extensions, then your initialisation code, then the handler. The first part is the cold start. You hit it in two ways: a function nobody has called for a while (he puts it at roughly 30 minutes), and, more worryingly, scaling out. On Black Friday every new concurrent request can mean a new unit of compute and a new cold start, sometimes costing seconds.

You cannot pick CPUs on Lambda, only memory, and CPU scales with it. Across configurations from 128 MB up to 1 GB, his chart shows Java slowest and Ruby, Node.js and Python in between, with Rust ahead at every step.

## Why Rust, beyond raw speed?

Static typing matters more in serverless than people expect, he argues, because the development loop bounces between your laptop and the cloud. Every error the compiler catches is a deploy you did not have to make. Add good tooling and a busy crate ecosystem and Rust is a comfortable fit.

## How do you start?

AWS SAM has a Rust template. Run sam init, pick the template and the architecture (Lambda supports x86_64 and arm64), and SAM writes the template file it later turns into CloudFormation, plus a project skeleton. His example takes an HTTP request and writes an item to DynamoDB:

- the lambda_http crate for the request handler and runtime, the AWS SDK for DynamoDB, and Tokio to make main async;
- clients and environment variables set up in main, so they persist across warm invocations until the runtime is torn down;
- the runtime started with a closure that passes the DynamoDB client, the table name and the request to the handler;
- a handler that parses the body, builds a PutItem request with the builder pattern, matches the result and returns a 200 or a 500 for API Gateway.

## The numbers

On that sample, his Rust versus Node comparison shows Rust at least twice as fast in the worst case. Bianchi said at Conf42 Rustlang 2022: "But in the best case scenario rust is more than 1000% faster than node so it is four milliseconds compared to 60 milliseconds". He adds that Node cold starts can stretch towards a second. With per-millisecond billing, that gap is money once functions run at scale.

## Who should watch

Developers already on Lambda with Node or Python who want a quick, practical argument for trying Rust, and Rust developers looking for the shortest path to a deployed function. Experienced serverless engineers will know the first half.

## Related Conf42 talks

- Luciano Mammino on [your Lambdas, in Rust](https://www.conf42.com/Cloud_Native_2023_Luciano_Mammino_lambdas_rust) at Conf42 Cloud Native 2023.
- Roman Boiko on [why to use Rust for serverless workloads](https://www.conf42.com/Rustlang_2023_Roman_Boiko_serverless_workloads) at Conf42 Rustlang 2023.
- Dmitry Kudryavtsev on [speeding up Node.js with Rust](https://www.conf42.com/Rustlang_2022_Dmitry_Kudryavtsev_supercharge_nodejs), if you would rather keep Node and swap out the hot path.

[Watch Luca Bianchi's talk](https://www.conf42.com/Rustlang_2022_Luca_Bianchi_blazing_fast_serverless)

[Watch the talk on YouTube](https://youtu.be/HS-BSZcyZIA).

## Watch the talk

[Blazing fast serverless with Rust](https://www.conf42.com/Rustlang_2022_Luca_Bianchi_blazing_fast_serverless) at Conf42 Rustlang 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
