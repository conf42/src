# Distributed sagas bolted onto Istio, without redeploying the app

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/ce2022/sagas-istio-envoy-filter-no-redeploy

In short: Alparslan Avci (Zapata Computing) at Conf42 Chaos Engineering 2022 on running distributed sagas from an Envoy Lua filter in Istio, backed by Hazelcast

Split a shop into microservices and the first failed checkout teaches you about the dual write problem. At Conf42 Chaos Engineering 2022, [Alparslan Avci](https://www.conf42.com/Chaos_Engineering_2022_Alparslan_Avci_distributed_transactions_in_service_mesh), Software Developer at Zapata Computing, shows a way to get saga-style compensation into an existing Istio deployment by putting the logic in the sidecar: an Envoy filter that tracks each transaction and calls the compensation endpoints when a service returns a 500.

It is a short, demo-heavy talk: one theory section on two-phase commit versus sagas, then a live Kubernetes cluster with Kiali open.

## What does the dual write problem look like live?

The demo is a toy e-commerce site: a front end service that calls a user service, a product service and a banking service, each with its own database. The banking service is rigged to fail. The product starts with 10 in stock and the user with 10,000 pounds of credit. He buys three, pays part from credits and the rest from the bank, and gets an internal server error.

Back on the main page, the stock reads seven and the credit reads 7,000. Nothing was bought, yet two services committed their half of the purchase. That is the whole problem in one screen, and a neat target for a chaos experiment too: kill one hop and see what your data looks like afterwards.

## Two-phase commit or sagas?

He walks through both. Two-phase commit runs a prepare phase and a commit phase through a coordinator, which buys strong consistency and read-write isolation. The price: it blocks, it needs XA-compatible data sources, and the coordinator becomes a scaling limit and a single point of failure.

Sagas give each service its own local transaction. When one step fails, the services that already succeeded run compensation actions, which are new code that semantically undoes the work rather than a database rollback. His analogy is booking a trip: meeting, flight, hotel, transport. If the hotel fails, it cancels itself, then calls the flight's cancellation, which cancels the meeting. Sagas come as orchestration (one component drives the flow) or choreography (services react to events). You get asynchronous, scalable, heterogeneous-friendly transactions, and you pay with eventual consistency, stale reads and compensations that can fail themselves.

## Where does the saga logic live?

This is the interesting bit. In Istio every pod gets an Envoy sidecar, and all east-west traffic goes through those proxies. Envoy supports filter chains, so he writes an EnvoyFilter custom resource, an HTTP filter in Lua that runs before every operation on the pods.

The filter has two functions. On each request it reads the transaction ID from a header and records the call with a small companion service, which keeps transaction state in a three-replica Hazelcast cluster. On each response it checks the HTTP status. On a failure it looks up the transaction in Hazelcast and calls the compensation action on every endpoint that took part.

Then he reruns the purchase on the same running application.

Alparslan Avci said at Conf42 Chaos Engineering 2022: "we haven't redeployed our application. We have just applied filter."

This time he buys four, the banking service fails again, and stock stays at seven and credit at 7,000. Kiali's graph shows the banking service failing, then the user and product services getting their compensation calls.

## What the demo leaves to you

The filter coordinates; it does not write your compensations. Each service still needs an undo endpoint that knows what undo means for its data, and the eventual-consistency window is still there. Keying everything off a status code also means a 500 from a timeout behind an already-committed write deserves some thought before production. As a pattern, though, moving saga plumbing into the mesh is a clever way to retrofit it onto services you'd rather not touch.

## Who should watch

Engineers running Istio who keep hitting partial writes across services, and anyone who wants a quick, concrete refresher on two-phase commit versus sagas. If you want production-grade saga frameworks, this is a proof of concept, not a library tour.

## Related Conf42 talks

- Dmitry Khorev on [the saga pattern for distributed transactions](https://www.conf42.com/Cloud_Native_2023_Dmitry_Khorev_saga_pattern_distributed_transactions) at Conf42 Cloud Native 2023.
- Rosemary Wang's [introduction to service mesh](https://www.conf42.com/Cloud_Native_2022_Rosemary_Wang_introduction_service_mesh) at Conf42 Cloud Native 2022.
- Gufran Mirza on [securing Kubernetes with the Istio service mesh](https://www.conf42.com/DevSecOps_2023_Gufran_Mirza_securing_kubernetes_istio_service_mesh) at Conf42 DevSecOps 2023.

[Watch the talk on YouTube](https://youtu.be/dMhSaIjOTRA).

## Watch the talk

[Distributed Transactions in Service Mesh](https://www.conf42.com/Chaos_Engineering_2022_Alparslan_Avci_distributed_transactions_in_service_mesh) at Conf42 Chaos Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
