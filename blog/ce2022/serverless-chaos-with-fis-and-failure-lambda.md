# Chaos on serverless means breaking config and code, not hosts

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/ce2022/serverless-chaos-with-fis-and-failure-lambda

In short: Gunnar Grosch (AWS) at Conf42 Chaos Engineering 2022 on serverless chaos via config and code faults, with AWS FIS as the stop button

You can't SSH into a Lambda function to kill a process, so how do you run chaos experiments on it? At Conf42 Chaos Engineering 2022, Gunnar Grosch, Senior Developer Advocate at AWS, answers with two live demos: break the configuration around your functions and break the code inside them, and let AWS Fault Injection Simulator (FIS) roll everything back when an alarm fires.

The method stays the same as on servers. Gunnar Grosch said at Conf42 Chaos Engineering 2022 that "the chaos engineering part is the same no matter if it's serverless or if it's say, server full". What changes is where you're allowed to put your hands.

## What do you lose when there's no server?

Serverless removes the undifferentiated heavy lifting of running servers, and with it your access to the environment. On EC2 or containers, environment manipulation (stressing CPU, killing processes) is often where teams start. On Lambda, DynamoDB, API Gateway, S3, SQS and SNS that door is closed.

That leaves three fault-injection techniques:

- **Configuration manipulation**: throttling, concurrency limits, denying access with IAM or resource policies, VPC attachments, CORS mistakes.
- **Network manipulation**: packet loss, bandwidth limits, latency, blocked connectivity via security groups, NACLs, network firewalls, HTTP proxies or NAT instances.
- **Code manipulation**: different API responses, disk exhaustion, corrupted messages, injected latency.

The hypotheses come from a list of serverless weak spots he walks through: error handling (are your dead-letter queues actually catching anything?), timeout values that are only right in steady state, events and messages that go missing when something fails, and third-party dependencies you simply trust to be there.

## Latency is the Swiss Army knife

His favourite single experiment is adding latency to a function. One fault simulates several failures at once: slow runtime or code, slow upstream and downstream integrations, timeouts that are set too tight, and cold starts.

## Demo one: set Lambda concurrency to zero, then undo it

The example app is deliberately plain: API Gateway in front of a Lambda reading from DynamoDB, plus an SQS queue drained by another Lambda into a DynamoDB table. The questions: what if SQS can't invoke the function because it's throttled, what if that invocation stops entirely, what if the function loses its DynamoDB permissions?

You could flip reserved concurrency to zero in the console and remember to flip it back. Instead he runs an FIS experiment template that uses the SSM start-automation-execution action. An SSM document sets the function's concurrency to zero, sleeps, then rolls back. In the demo the function shows as throttled for a one-minute experiment, then returns to its original setting without anyone touching it.

The point of using a managed service rather than CLI commands is the safeguards. He describes them as a blast-radius guard, saying "they act as this automated stop button".

## Demo two: failure-lambda behind a parameter

For code faults he shows failure-lambda, an npm package for Node.js functions (there is chaos-lambda for Python). You install it, import it, and wrap your handler. Its behaviour lives in a JSON parameter in Parameter Store or AWS AppConfig: enabled or not, a failure mode, a rate, and mode-specific settings.

On a small demo site with three identical functions loading images from DynamoDB, normal invocations take roughly 150 to 200 milliseconds. He then turns on:

- **latency** between 100 and 400 milliseconds on function one, which visibly slows down next to the other two;
- **status code** 404 at a rate of 0.5 on function two, so about half the requests fail to load a new image;
- **deny list** for S3 and DynamoDB on function three, which then stops loading images entirely.

Doing that by editing parameters by hand is, as he admits, very manual. So he moves it into FIS too: one route is an SSM document that writes a new parameter value and a rollback value, the other was an experimental put-parameter action AWS was trying out at the time. Finally he adds a CloudWatch alarm as the stop condition, forces the alarm state from the CLI, and FIS halts the experiment and restores the parameter on its own. That last trick, testing the stop button by pressing it on purpose, is worth stealing.

## Who should watch

Teams running Lambda-heavy, event-driven systems who have read the chaos engineering principles and wondered how any of it applies without hosts. It's a practical, demo-driven half hour, and it is AWS-specific: FIS, SSM, Parameter Store and CloudWatch all appear by name.

## Related Conf42 talks

- Samuel Baruffi on [AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2023_Samuel_Baruffi_cloud_aws_fault_injection_simulator_fis) at Conf42 Chaos Engineering 2023.
- Gunnar Grosch returns with [hypothesis development and resilience modeling](https://www.conf42.com/Chaos_Engineering_2024_Gunnar_Grosch_hypothesis_development_resilience_modeling) at Conf42 Chaos Engineering 2024.
- Sakshyam Shah on [steady states and developing hypotheses](https://www.conf42.com/Chaos_Engineering_2022_Sakshyam_Shah_steady_states_developing_hypotheses), from the same event.

[Watch Gunnar Grosch's talk](https://www.conf42.com/Chaos_Engineering_2022_Gunnar_Grosch_serverless_aws_fault_injection_simulator)

[Watch the talk on YouTube](https://youtu.be/xNhWZkBslUQ).

## Watch the talk

[Chaos engineering for serverless with AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2022_Gunnar_Grosch_serverless_aws_fault_injection_simulator) at Conf42 Chaos Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
