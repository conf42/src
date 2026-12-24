# Give every domain its own state machine and let errors climb the tree

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/state-machines-per-domain-kubernetes

In short: Ilya Kaznacheev (MTS Cloud) at Conf42 Golang 2021 on running managed Kubernetes cluster creation as DDD aggregates with one state machine per domain

Creating a Kubernetes cluster for a customer is one long process made of dozens of small ones that fail independently. At Conf42 Golang 2021, Ilya Kaznacheev, Technical Lead of the managed Kubernetes service at MTS Cloud, showed [how his team rebuilt that process](https://www.conf42.com/Golang_2021_Ilya_Kaznacheev_ddd_fsm_state_machine) around a domain-driven design aggregate in which every entity (cluster, node group, node) has its own finite state machine, and events and errors move up and down the tree.

He promised a minimum of theory and kept the promise: one definition, then the architecture they actually ran, and the four problems they hit on the way.

## Why weren't steps and a pipeline enough?

The MVP created a cluster in three steps separated by Kafka messages, and a crash or restart killed the whole process with no way to resume. As a cloud provider they could not just call Terraform; they wanted low-level control for speed and resilience, which meant many granular operations.

Version two split creation into a pipeline of steps sequenced over Kafka, so a crashed instance's work could be picked up by another. It looked good in theory. In practice some steps were sets of parallel operations, others were chains that depended on several components, and the more complex the logic got, the worse it fit.

A worker node shows why. It is created in four stages (virtual machine, operating system, environment and application configuration, running), and each can fail differently: an OS start failure means a restart or deleting the VM, a configuration error means retrying setup. Those failures can happen at once across many nodes, which you cannot manage from one place.

## What does one state machine per domain look like?

The aggregate root is the cluster, addressed by cluster id, holding load balancers, masters and node groups of workers. His example is a real cluster with three masters and five workers in two groups. Each domain gets its own state machine and a state column in the database, so every entity has a clearly defined state between events.

Success propagates upwards. A node that reaches running escalates the change to its node group; the group moves to running only once all its nodes have, then escalates to the cluster, which moves once all groups have.

Errors propagate the same way, and this is where the design earns its keep. A node can only decide about itself, so it runs the error transition for its current state and escalates. The node group can replace the broken node or roll back the group; if that is not enough, the decision goes to the cluster level, which sees everything. Decisions then travel back down as events.

Ilya Kaznacheev said at Conf42 Golang 2021: "However, unlike pipelines and sagas, the state machine allows you to solve one very important task, error handling."

## Which problems showed up in production?

Four, each with a fix you can lift:

- **Race conditions.** Parallel handlers fought over the same aggregate. The fix is a database lock on the root element, with every change in one ACID transaction. It costs parallel throughput, acceptable for them; if it isn't for you, lock a parent of the domain being changed, never a child, or you invite deadlocks.
- **Lost consistency between Postgres and Kafka.** A transition could send a Kafka message, then the transaction rolled back, and the world heard about a state the database never saved. The fix is the outbox pattern: messages go into a table in the same transaction, and a separate job ships them to Kafka.
- **One-at-a-time VM creation.** Dozens of VMs per cluster created individually hurt infrastructure availability. Batch events keep the logic in the domains but move message sending up to the list level, a small, deliberate leak in encapsulation.
- **Late or wrong error messages.** What he calls state-matched error processing: error handling always depends on the current state of the domain, so a late error from a slow queue, or a mislabelled one from a buggy sender, is ignored (and can be logged or traced) when the current state has no transition for it.

## How does it look in Go?

Refreshingly plain. The domains live inside hexagonal services with a CQRS model, synchronous queries and asynchronous commands. Ilya Kaznacheev said at Conf42 Golang 2021: "We just use long switch cases to describe each state machine."

Easy to read and easy to troubleshoot, in his words. Next on their list were distributed transactions built on these domain state machines, already working in parts of their infrastructure, and generating state diagrams from code instead of drawing them by hand in Mermaid.

## Who should watch

Backend engineers running long, failure-prone workflows: provisioning, payments, order pipelines, anything where saga diagrams have started to sprout exceptions. You will not get a library; you will get a design that holds up when ten things fail at once.

## Related Conf42 talks

- Frank Courville on [the power of state machines in Swift](https://www.conf42.com/Mobile_2022_Frank_Courville_swift_power_of_state_machines) at Conf42 Mobile 2022.
- Ilia Sergunin on [transaction management with the repository pattern](https://www.conf42.com/Golang_2023_Ilia_Sergunin_transaction_management_repository_pattern) at Conf42 Golang 2023.
- Bogdan Sucaciu on [event-driven architectures with Apache Kafka](https://www.conf42.com/Enterprise_Software_2021_Bogdan_Sucaciu_event_driven_architectures_apache_kafka) at Conf42 Enterprise Software 2021.

[Watch Ilya Kaznacheev's talk](https://www.conf42.com/Golang_2021_Ilya_Kaznacheev_ddd_fsm_state_machine)

[Watch the talk on YouTube](https://youtu.be/KJV6vspieSM).

## Watch the talk

[DDD and FSM: tackling complexity with state machines](https://www.conf42.com/Golang_2021_Ilya_Kaznacheev_ddd_fsm_state_machine) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
