# Your remote debug port is an open door, and breakpoints break prod

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/kubectl-debug-jdwp-developer-observability

In short: Shai Almog (debugagent.com) at Conf42 Cloud Native 2023 on debugging Kubernetes in production with kubectl debug, port-forwarded JDWP and developer observability

Production bugs are rarely crashes. They are the bug that only hits one user, on a Tuesday, when the moonlight meets the water at 37.5 degrees. At Conf42 Cloud Native 2023, Shai Almog, founder of debugagent.com and author of Practical Debugging at Scale, walks the ladder of Kubernetes debugging: from `kubectl exec`, to ephemeral containers with `kubectl debug`, to JDWP over a port-forward, and finally to developer observability tools that give you breakpoints that never stop the app.

His starting point is cultural. Too many developers treat production as somebody else's problem, the ops team's universe. His view is that the product is not perfectly running unit tests; it is the thing running in production, and R&D needs to be there.

## Why not just exec into the container?

`kubectl exec` feels like a local shell, and that is the trouble. Even on staging, which he treats as the dress rehearsal for production, you should not disrupt other people. The tool you want is usually not in the image, and installing it pulls dependencies that might break the running process. Minimal images may have nothing at all, which is great for resources and miserable for "an old Unix guy" who wants strace. And when the container has crashed, there is nothing to exec into.

## Ephemeral containers: debug next to the pod, not in it

`kubectl debug` opens a prompt much like `exec`, but in an ephemeral container beside your pod, which he calls the Keyser Söze of containers. Ephemeral containers existed before, but were painful to use. You can preinstall anything, it is gone when the pod goes, and you can share the process namespace and filesystem, so you can look into a crashed container without touching it. You can also pick your own base image: debug an Alpine container from Ubuntu, or use KoolKits, the batteries-included debug image he helped launch while at Lightrun.

## The problem with JDWP

For a JVM app, the classic next step is a debugger. That means restarting the process with debugging enabled, which you may not be able to do, and then working in the command-line JDB. He has written Java since the first beta and had never used JDB before; he likes GUIs.

So he exposes JDWP the safer way: `kubectl port-forward` to tunnel the remote debug port to localhost (the Kubernetes equivalent of an SSH tunnel), then a stock IntelliJ IDEA remote-debug configuration on port 5005. It feels exactly like a local debugger. And it is still not fit for production:

- You need that restart, and you cannot leave JDWP running. "If we open the server to remote access with JDWP, we might as well hand the keys to the office to hackers," Shai Almog said at Conf42 Cloud Native 2023.
- Breakpoints stop threads, which no cloud workload likes. He retells a story, possibly an urban legend, of a rail system that fell into the ocean while its engineer sat on a breakpoint.
- Stability: an expensive or wrong breakpoint condition, or even loading a watch variable, can take down the app.
- Privacy: a breakpoint on the login path can read user credentials, and because everything is writable you can raise your own permissions by setting a variable.

Then multiply it by Kubernetes scale, where your code is a tiny box in a huge architecture running in places you cannot name.

## Observability is the new debugging, mostly

Observability fills the gap, with two caveats. Cost: he says logs alone can be 30% or more of total cloud spend, which is not what the cloud promised. And most of it is built for ops. It tells you an endpoint is unhappy, not which line of code or why one specific user sees stale data after a cache flush. His fix is organisational too: vertical teams with SREs embedded, developers reading production logs, and shifting both left and right.

## Breakpoints that don't break

Developer observability tools work in developer terms, source files and line numbers. He demos Lightrun, his former employer, saying he no longer works there and that other tools exist. From IntelliJ he adds a log line to a running prime-counting service without a restart; it lands in order with the existing logs and can be shipped to Elastic. Tags apply actions to groups of servers (500 of 1,000 tagged production), and developers never get direct access to the production machine because everything goes through a management server. Expressions are read-only, and when a log eats too much CPU the agent throttles it for a while.

Snapshots are breakpoints that do not stop: stack and variables, with conditions. His best example is a conditional snapshot on one user ID, set with a one-week timeout, so you can go home and come back when that user reproduces the bug. Counter metrics count how often a line runs, which is the number you want before deprecating an API.

## Who should watch

Java and Kubernetes developers who still SSH in to debug, and SREs who want developers sharing the production load. It is a broad tour, and the last third is a product demo.

## Related Conf42 talks

- Elinor Sapir on [why we must approach debugging differently](https://www.conf42.com/Cloud_Native_2023_Elinor_Sapir_debugging_debugging_differently) at the same event.
- Shai Almog's earlier [kubectl debug and KoolKits talk](https://www.conf42.com/Cloud_Native_2022_Shai_Almog_debugging_containers_kubectl_debug_koolkits) at Conf42 Cloud Native 2022.
- Michael Schilonka on [debugging containers with Gefyra](https://www.conf42.com/Cloud_Native_2022_Michael_Schilonka_debugging_container_sidecar_kubernetes_gefyra).

[Watch Shai Almog's talk](https://www.conf42.com/Cloud_Native_2023_Shai_Almog_debugging_containers_kubectl_debug_observabilit)

[Watch the talk on YouTube](https://youtu.be/8ACXRaa0TVs).

## Watch the talk

[Debugging at Scale in Production - Deep into your Containers with kubectl debug and observability](https://www.conf42.com/Cloud_Native_2023_Shai_Almog_debugging_containers_kubectl_debug_observabilit) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
