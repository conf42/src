# Key takeaways from Conf42 talks

> What each Conf42 talk teaches, in 3-5 sentences, written from the talk's transcript. 686 talks from 22 events, newest first. Every talk links to its page with the video, abstract and full transcript.

## Conf42 Chaos Engineering 2026 (2026-12-03)

### [The Agent Ships Faster Than You Can Review: Chaos Engineering Best Practices for Agentic Developers](https://www.conf42.com/Chaos_Engineering_2026_Uma_Mukkara_chaos_shipping_agents)

By Uma Mukkara.

- AI agents now write code faster than humans can review it, so assurance shifts from checking that a change works to proving it survives failure before the release ships.
- Most big outages, like the recent Microsoft 365 one, come from changes rather than attacks, so every change deserves a resilience test and guardrails such as load shedding.
- Start from risk: let agents scan pipeline metadata, code, incidents, observability data and deployment configs to predict and rank risks, then prove them with chaos experiments.
- Gate every environment on resilience evidence, use suppressions that expire, and count risks removed rather than experiments run.
- Treat the agents themselves as systems under test: probe slow or failing model endpoints, tool timeouts, silent model swaps, approved tool use, token budgets and behavioral drift.

### [A Timeout Is Not a Failed Action: Chaos Testing AI Agent Tool Calls](https://www.conf42.com/Chaos_Engineering_2026_Arjun_Garg_timeout_agent_tool)

By Arjun Garg.

- A timeout only means the caller lost the response; it does not prove the action failed, so retrying a mutating agent tool with a fresh request ID can create a second order.
- Keep transport request IDs, attempt IDs, logical operation IDs and effect references separate, and bind the operation key to the business parameters that change the effect.
- Reserving a key before calling a remote service, or writing it only afterwards, leaves crash windows: recovery needs provider idempotency, lookup by operation reference or reconciliation.
- Test with an independent oracle that counts real downstream effects, plus a positive control and a deliberately unprotected baseline that proves the harness can see duplicates.
- When evidence is incomplete, return an explicit unknown state with an owner and a next check instead of a silent retry or a false failure.

### [Chaos Engineering for AI Agents: Breaking Permissions, Tools, and Context on Purpose](https://www.conf42.com/Chaos_Engineering_2026_Ajay_Munjuluru_agents_permissions_context)

By Ajay Munjuluru.

- Agent systems add a failure surface above the infrastructure: context, user permissions and tool behavior are entangled, and an agent can be up and fast while showing data a user should not see.
- Cached context is not current authorization: revoke an entitlement mid-session and check that the agent rechecks access and flushes the data it already pulled in.
- Every fallback path is a potential authorization bypass, so inject tool timeouts and latency and diff what the fallback returns against the scope of the primary call.
- A denied tool call is not a safe response: agents can quote earlier context, reason out loud about hidden values or confirm a record exists through the refusal itself.
- For agents, steady state is safe behavior (access fidelity, scope containment, failure transparency, trace integrity), tested with synthetic users and generalized data, never production records.

### [Your AI Agent Passed Every Eval. What Happens When a Tool Call Times Out?](https://www.conf42.com/Chaos_Engineering_2026_Moeez_Khan_agent_eval_tool)

By Moeez Khan.

- A green eval only shows the agent works when every tool answers cleanly; with realistic faults a plain retry agent charged twice on about 10% of invoices and failed silently on 18% of runs.
- Write the steady state against the backend, not the agent's report, and score what actually landed and what the agent said landed as two separate numbers.
- Inject four tool-call faults (timeout after commit, delayed visibility, partial success, stale conflicts) at low, medium and high rates, seeded, sandboxed and in containers to keep the blast radius small.
- Measure pass^k, not pass@1: an agent that succeeds 90% of the time succeeds eight runs in a row only about 43% of the time.
- Only an idempotency key plus a polled ledger check plus an explicit unconfirmed outcome reached 0.0% silent failures and 98.5% pass^8 in agent-fault-lab, which runs in plain Python with no API keys.

### [The Experience Gap: Teaching AI to Act in a World It Has Never Seen](https://www.conf42.com/Chaos_Engineering_2026_Kaan_Ozdogru_agents_experience_imagination)

By Kaan Ozdogru.

- The experience gap is the difference between the finite experience an agent learns from and the huge space of situations it meets, like horses, deer or a flock of sheep crossing the road.
- More recorded data helps but does not close the gap: rare events are expensive to observe, expert demonstrations rarely contain recoveries, and passive data cannot show what would have happened otherwise.
- Imitation breaks in a closed loop: small errors push the agent into states it has never seen, and it learns shortcuts such as copying its previous action or braking for brake lights instead of causes.
- An action-conditioned world model predicts the next state from the current state and a candidate action, so a policy can be tested on counterfactuals and trained on imagined rollouts, including its own mistakes.
- Imagination must stay grounded: learned world models can produce plausible but false futures, errors add up over long rollouts and policies can exploit the simulator, so validate against real-world experience.

### [Engineering Resilient Data Pipelines for Commissions and Trade Intelligence](https://www.conf42.com/Chaos_Engineering_2026_Sridhar_V_Potunuru_pipelines_commissions_data)

By Sridhar V Potunuru.

- In financial pipelines the bigger danger is a job that succeeds with wrong data, because missing or duplicated trades flow straight into commission payouts and reports.
- Layered ELT on a platform like Snowflake keeps an immutable raw layer as the safety net, so a broken run can be fixed and replayed from a faithful copy instead of asking sources to resend.
- Validate at every boundary (structure, semantics, relationships, financial consistency) and quarantine bad records with their reasons rather than dropping them, then replay deterministically through a promotion gate.
- Prove the controls with chaos experiments: delay a source, replay a batch twice, inject a malformed trade, fail replication mid-load and restore in isolation, scoring each run with reconciliation.
- Resilience starts below the pipeline: run high-availability databases, read from passive replicas, test immutable backups and rebuild disaster recovery sites with Ansible and Terraform.

### [Zero-Latency UX with JSON Mirrors: Rethinking Data Access Beyond the Backend](https://www.conf42.com/Chaos_Engineering_2026_Haim_Michael_json_latency_ux)

By Haim Michael.

- Most web apps pay an interaction tax: every filter, search or navigation is a round trip to the server and the database before the browser can render the result.
- For read-heavy views, the server can precompute a JSON document from the relational database (still the single source of truth) and let the browser do the filtering and querying locally.
- nana.events, built with PHP, MySQL and a vanilla JavaScript single page app, serves a small tiny.json first for slow connections, then the full events.json, and caches the data in local storage.
- It is near zero latency, not zero: there are no round trips per interaction, but the download, JavaScript on the main thread and writes such as adding an event still cost time.
- The pattern fits public, modest datasets where slightly stale data is acceptable, and fits poorly for huge or private data or when every client must see exactly the same state.

### [Why Database Migrations Fail Silently](https://www.conf42.com/Chaos_Engineering_2026_Saumya_Tyagi_database_migration_fail)

By Saumya Tyagi.

- Availability is not a correctness guarantee: a zero-downtime migration can show zero API errors, normal p99 latency and matching row counts while records are already wrong.
- Five failures are easy to miss: dual-write inconsistencies, backfill races that overwrite live updates, schema drift, delayed or reordered events, and validation that only counts rows.
- Each failure has a direct test: kill the process after the source commit, pause a backfill chunk and update its key, replay events out of order, or seed a known bad row the validator must find.
- Shadow reads compare what source and target return to users, while record-level reconciliation covers cold records, tracking coverage, unresolved mismatches and time to converge.
- Cut over on evidence, not a deadline: move reads and writes separately, rehearse write fencing and rollback with reverse replication, and keep reconciliation running after the cutover.

### [Your Monitors Approved Every Bad Fix: What Happened When AI Agents Repaired 64 Broken Pipelines](https://www.conf42.com/Chaos_Engineering_2026_Akshay_Sharma_agents_pipelines_monitors)

By Akshay Sharma.

- PipeMend tested Claude agents of three sizes on 64 broken data pipelines, graded by an oracle that rebuilds every table from clean data and never by the monitor that raised the alarm.
- With full context (what changed, when and why) the stronger models fixed about 97% of fixable incidents and none of more than 1,200 fixes was harmful.
- Remove one change note and the same models picked a wrong row every time, 40 out of 40, while production-style monitors passed 51 of 55 harmful fixes as green.
- The monitor that detects an incident cannot verify the fix, and the model's own confidence score did not hold up on new seeds either, letting 12 of 15 unsafe fixes through.
- Better evidence beat a bigger model: a short profile of the conflicting rows took failures from 40 out of 40 to 0 out of 30, and pipeverify adds an independent read-only check before a change ships.

### [When a Region Fails: Chaos Engineering for Multi-Region Kafka](https://www.conf42.com/Chaos_Engineering_2026_Harini_Rajendran_kafka_region_chaos)

By Harini Rajendran.

- Three regions with two brokers each, rack-aware placement, replication factor six and min in-sync replicas of three let Kafka survive a full region loss and still roll the remaining brokers one at a time.
- Producers writing Tier Zero data must use acks=all, so when the ISR falls below the minimum Kafka rejects writes instead of compromising durability, and a test should prove exactly that.
- The KRaft controller quorum needs its own plan: nine controllers with a static quorum, or five with the dynamic quorum in Kafka 3.9 and above, after manually removing unavailable voters.
- A degraded WAN can be more dangerous than a dead region: cutting off a region with high latency and packet loss brought client latency back to normal once leaders were reelected.
- Plan for recovery as well as failure: throttle replication catch-up so returning replicas do not overload the surviving regions, and repeat the tests after every significant change.

### [Engineering Race-Condition Resilience in Distributed Systems](https://www.conf42.com/Chaos_Engineering_2026_Shanmukha_Rao_Nadella_race_distributed_resilience)

By Shanmukha Rao Nadella.

- Asynchronous updates can arrive out of order, so an older address revision can silently overwrite a corrected one unless the rule that an older revision never overwrites a newer one is enforced.
- Partition work by a business identifier such as customer ID, account ID or policy number, so updates to one record stay in order while independent records are processed in parallel.
- Order by committed revision numbers from the authoritative source, not by message arrival time, and compare and write in a single atomic operation to reject stale updates.
- For replaceable data like customer profiles, treat an event as a notification and read the latest state from the source of truth, but process business transactions such as payments individually with idempotency.
- Recovery should store failure metadata, fetch the current revision instead of replaying the failed one, and escalate after a retry limit, as a step on a seven-level consistency maturity model.

### [Inject a Lost Response, Then Count the Writes](https://www.conf42.com/Chaos_Engineering_2026_Hanif_Karimi_response_writes_inject)

By Hanif Karimi.

- A failed response is not a failed operation: the store may have committed the write even though the caller never received the acknowledgement.
- In the local simulation a blind retry after a lost reply recorded two writes for one intended change, while a retry under a durable idempotency key bound to the payload recorded one.
- Same key with a new payload, a stale version precondition and a payload changed after approval each need a defined answer, and HTTP standards such as RFC 9110 give the vocabulary but not the contract.
- Count effects, not attempts: the caller's log and timeouts depend on the caller, while the system of record is the independent evidence of what persisted.
- When the outcome cannot be resolved, keep it as a named unknown with an owner, and grade every contract claim as documented, tested, assumed or unknown.

### [Orchestrating Under Fire: Chaos Experiments and Mesh Partition Survival with Dimensigon](https://www.conf42.com/Chaos_Engineering_2026_Daniel_Moya_mesh_dimensigon_partition)

By Daniel Moya.

- Treat the orchestrator itself as a system under test: if recovery depends on one control node, a partition or timeout on that node takes automated recovery down with it.
- A stopped Dimensigon peer with no route fails fast with HTTP 503 in about 25 ms, while a black-holed peer whose route still exists waits out the 5 second proxy connect timeout and returns 502.
- Hop-cost routing is not latency-aware: a direct link with 200 ms of injected netem delay stayed in use, slowing forwarded pings to around 0.7 to 1.1 seconds without failing them.
- At 20 percent packet loss all 8 forwarded pings succeeded, but at 80 percent the route was dropped entirely and the full mesh took 188 seconds to rebuild after the fault was removed.
- In a 4 versus 3 nftables partition the majority vault write succeeded and the minority write was refused for lack of quorum, but the data took 125 seconds to converge on all nodes after the network healed.

### [Surviving Kubernetes Failures: HA Database Design and Chaos Testing](https://www.conf42.com/Chaos_Engineering_2026_Mayank_Gupta_kubernetes_database_ha)

By Mayank Gupta.

- Split ownership when diagnosing an HA database on Kubernetes: Kubernetes handles pods, volumes, probes and scheduling, the operator handles bootstrap, topology and upgrades, and the database engine handles elections and replication.
- Kubernetes never touches database internals; it reschedules pods in minutes, while the operator detects failures in seconds, roughly under 30 s for the Percona Operator for PostgreSQL and about 5 s for XtraDB.
- Always stop the old primary before promoting a new one, because an overlap during a network partition or switchover lets writes reach both primaries and lose data.
- Run the control plane, operator and router with replicas too, since an operator outage leaves nobody to fail over and a dead router takes the application down even when the database is healthy.
- Chaos-test each failure, node death, stuck volume, partition, control plane outage, failing probes, resource limits, stale routing and planned upgrades, and record timings and commands in a runbook.

### [Surviving a 300% Flash Crowd: State-Safe Autoscaling With Zero Split-Brain Events](https://www.conf42.com/Chaos_Engineering_2026_Amit_Singh_Negi_autoscaling_crowd_brain)

By Amit Singh Negi.

- The default Kubernetes HPA is reactive: 15 second metric scrapes, no awareness of shard ownership and 30 to 90 second pod readiness mean a flash crowd swamps the cluster before scaling helps.
- Killing a stateful pod before its state is handed off lets two nodes own the same shard, causing silent duplicate writes and corrupted aggregates; the baseline cluster logged 14 such split-brain events.
- A PPO reinforcement learning autoscaler, exported to ONNX and run in a C++ runtime with a Go operator, weights state-sync faults three times higher than SLA violations so correctness wins over speed.
- Scale-down goes through a strict four-step handoff, drain, flush state to Redis, reassign shard tokens and Kafka partitions, then terminate, which brought split-brain events to zero over a 30-day A/B test.
- Test autoscalers with violent surges, such as 10,000 to 40,000 RPS in under 5 seconds with oscillation, because gentle ramps hide the race between evictions and cold starts.

### [Chaos Engineering Is Not Just Killing Pods: Testing Resilience in .NET Services](https://www.conf42.com/Chaos_Engineering_2026_Akbar_Dizaji_net_pods_resilience)

By Akbar Dizaji.

- Chaos engineering also works at the application level: Polly chaos strategies such as AddChaosFault, AddChaosLatency and AddChaosBehavior inject exceptions, delays and fake results inside .NET code.
- Three retries with 2, 4 and 8 second exponential backoff plus a 2 second per-call timeout looked sensible but made users wait 22 seconds for an error once 5 seconds of latency was injected.
- Wrapping the pipeline in a 5 second total timeout and shortening retry intervals to 500 ms, 1 s and 2 s brought the worst-case response down to 5 seconds.
- A circuit breaker that opens after repeated failures fails fast and relieves the struggling dependency, while a half-open state lets one probe request through after 15 seconds to detect recovery.
- Since Polly 8.3 the former Simmy monkey policies are chaos strategies in the resilience pipeline; drive the injection rate from configuration and run experiments in dev or sandbox environments first.

### [What Happens When DNS Stops Working? Breaking Kubernetes on Purpose.](https://www.conf42.com/Chaos_Engineering_2026_Mostafa_Aboelnaga_dns_kubernetes_breaking)

By Mostafa Aboelnaga.

- DNS fails in three shapes, silence, fast failure and slowness, and no single client strategy survived all three; with CoreDNS gone, dropped queries made naive requests hang about 10 seconds before failing.
- With ndots:5 any name with fewer than five dots tries the search domains first, so an external name like an API subdomain generates several guaranteed NXDOMAIN queries; use trailing dots for external names.
- HTTP client timeouts usually start after the socket connects, so glibc's 5 second resolver timeout per dropped packet is invisible; set resolver timeouts from measurements, since a 1 second timeout turned 2 second DNS into an outage.
- Healthy is not working: pods stayed ready while failing every request, and checking dependencies in readiness pulled all replicas at once, so never check dependencies in liveness and base health on real request SLOs.
- Make the platform boring first: at least two CoreDNS replicas spread across nodes with a disruption budget and autoscaler, NodeLocal DNSCache, alerts on CoreDNS metrics, and retries only with a budget and jitter.

### [Engineering Self-Healing Retail Systems with Agentic AI and Failure Recovery](https://www.conf42.com/Chaos_Engineering_2026_Kishore_Chandra_Rajapudi_retail_agentic_recovery)

By Kishore Chandra Rajapudi.

- Split responsibilities in a self-healing retail system: the AI agent advises, a separate deterministic policy engine authorizes containment, and an authorized human initiates reopening.
- Act only on persistent failures by fusing transaction failures with timeouts, dependency health, event freshness, traffic volume and store context, using explicit thresholds and observation windows.
- A cleared alert does not prove recovery, since a store that stopped taking orders has no traffic left to fail; validate dependency health, a representative transaction, reconciled state and a stability window before reopening.
- Make containment and recovery commands idempotent and keep a durable incident record, so retries, duplicate events and worker restarts never repeat a business action or skip a stage.
- Chaos-test the controls themselves: transient errors, duplicate and stale events, permission denials, interrupted disablement and reopening attempts while reconciliation is still failing.

### [Solving the Run Phase: The Next Bottleneck for AI Agents](https://www.conf42.com/Chaos_Engineering_2026_Jaroslav_Pantsjoha_agents_ai_run)

By Jaroslav Pantsjoha.

- Building an agent demo is the easy part; moving from idea to production still takes around twelve months, mostly because of trust, governance and ownership rather than the model itself.
- Non-deterministic agentic workflows can produce surprise token bills when usage grows or users apply them to unintended tasks, so plan budgets, circuit breakers and value attribution before going live.
- Live operation needs a business engineer who defines what good looks like and runs continuous EvalOps, because the people operating the platform rarely know the business logic.
- A shared agent platform needs a named owner for each layer: workload identity such as SPIFFE, an agent gateway for guardrails and tracing, an agent registry of approved tools and skills, orchestration, secrets and governed context.
- Give autonomous agents their own short-lived identities so every action is traceable, keep a human in the loop for high-risk decisions, bring cyber and platform teams in early and run game days before handover.

### [How Azure SRE Agent supports your Chaos Engineering streams](https://www.conf42.com/Chaos_Engineering_2026_Peter_De_Tender_azure_sre_agent)

By Peter De Tender.

- Azure SRE Agent runs as a managed loop: it reasons, runs a tool in a sandboxed micro VM, reads the observation and revises its hypothesis rather than giving a one-shot answer.
- Permissions and run mode are separate gates: RBAC on a user-assigned managed identity decides what can be touched, while the run mode decides whether the workflow waits for approval.
- Enforce any operation that must never happen at the target permissions or the tool itself, never only in chat instructions, and test one denied and one allowed action.
- In the live demo the agent traced HTTP 500 errors to a web app that could not get a token for Cosmos DB, then created a managed identity, assigned RBAC and confirmed HTTP 200.
- Close incidents on recovery, not on commands: a restart or rollback can succeed while requests keep failing, so define a customer-facing signal that means done.

### [When the Fixer Breaks: Failure-Mode Thinking for Autonomous IT Operations Agents](https://www.conf42.com/Chaos_Engineering_2026_Madhu_Chenna_agents_autonomous_operations)

By Madhu Chenna.

- An agent with credentials to remediate an endpoint can remediate the wrong one at machine speed, so resilience must cover the automation itself and agents should be treated as untrusted until proven.
- Treat telemetry age as a first-class input: when a sensor stops reporting, the last known values look healthy, so data older than a threshold must mark the state as unknown, not healthy.
- Outdated runbooks in a RAG index can make an agent execute deprecated commands with full confidence; use strict versioning, time-to-live metadata and active pruning of the vector database.
- Gate actions on composite confidence: act autonomously at 85 percent or above, ask an operator to approve between 60 and 84 percent, and escalate to a human below 60, with confidence degrading as input quality drops.
- Earn autonomy through five levels, observe, recommend, assisted action, supervised autonomy, then full closed-loop self-healing, and chaos-test stale telemetry and stale runbooks before granting authority.

### [Your Backup Is Not Your Recovery: Rebuilding API Trust Without Rebuilding the Breach](https://www.conf42.com/Chaos_Engineering_2026_Praveen_Kumar_Gopalakrishnan_backup_api_recovery)

By Praveen Kumar Gopalakrishnan.

- After a cyber incident a straight restore can bring back the long-lived credentials, broad permissions and network-based trust the attacker used, so a restore is not a recovery.
- Map each API dependency across seven attributes, including privilege, business criticality, authentication, data touched and closeness to the compromised environment, before restoring.
- Containment is a sequence: stop new credentials, invalidate sessions, handle already-issued tokens with introspection or deny lists, and confirm every gateway and cache rejects them.
- Replace allow-or-deny with six graded outcomes: allow, restricted, read-only, step-up authentication, quarantine and deny, so a ledger write can be blocked while status reads keep working.
- Validate with a chaos experiment that replays a token issued before revocation and passes only if it is rejected everywhere, no route bypasses the gateway and safe reads still work.

### [The Probabilities Have Flipped: Chaos Engineering for Metro-Wide and Regional Data Center Loss](https://www.conf42.com/Chaos_Engineering_2026_Pavel_Konnikov_metro_center_regional)

By Pavel Konnikov.

- Recent regional losses were sequential: in the UAE a second AWS zone failed about 17 hours after the first, and Yandex Cloud lost three data centers in roughly 75 hours.
- Common-cause failures dominate the math: zone loss is P cubed plus beta times P, so losing a whole region moves from one in a million to roughly once in 30 years.
- Simulate a broken control plane from your side by using a service control policy or IAM policy to deny creating instances, changing DNS or load balancers during a game day.
- Climb a six-level game day ladder from a tabletop through second-zone loss, no control plane and outside-provider restore to a human-decided region evacuation.
- Measure time to detect, time to decide, real RTO, real RPO, steps run from the plan and hidden dependencies found, since time to decide is often the longest part.

### [Your System Is Resilient. Is Your Organization?](https://www.conf42.com/Chaos_Engineering_2026_Ruby_Agarwal_resilient_organization_system)

By Ruby Agarwal.

- The Uptime Institute 2024 outage analysis found four in five operators believed their last serious outage was preventable with better management, and 54% said it cost over $100,000.
- Split the response path into observe, interpret, authorize and execute, because most teams invest only in observing while delays pile up in the later steps.
- A runbook says how to mitigate but rarely when a responder is allowed to, so pre-authorize a small set of reversible actions for a bounded window and test that permission in chaos exercises.
- Design chaos experiments that degrade a customer journey with modest added latency, then measure time to recognize, time to decide, time to act and time to prove recovery.
- Write a degradation decision contract: a customer-journey trigger, a named decision owner and backup, allowed mitigations with scope, duration and stop conditions, and proof that it helped.

### [Chaos Engineering for Policy: Injecting Poisoned Rules Into AI-Agent Guardrails](https://www.conf42.com/Chaos_Engineering_2026_Vamshidher_Reddy_Jannapu_Reddy_policy_guardrails_agent)

By Vamshidher Reddy Jannapu Reddy.

- Provenance and authority are separate checks: a hash proves a rule was not edited since ingestion, but only an ownership map proves its author was allowed to assert that class of rule.
- Compiling every rule naively put 27 poisoned policies into a kind cluster that denied 56 of 93 agent requests, including 30 routine actions no legitimate rule covered.
- Signing the policy bundle removed only the tampered rule, because forged and unauthorized rules were validly signed, leaving 21 poisoned policies that denied 49 requests.
- A verified snapshot that rechecks integrity, refetches the cited source and looks the author up in the ownership map excluded all 50 poisoned rules while the cluster admin was never denied.
- To run the experiment, plant three kinds of bad rules in a copy of your policy repo, use server-side dry runs with a named break-glass identity, and keep the fault set in CI.

### [Trust me, bro? Is not a security stratergy in an agentic ai framework.](https://www.conf42.com/Chaos_Engineering_2026_Bongani_Mhlanga_security_agentic_ai)

By Bongani Mhlanga.

- A production agent needs eight layers: model, system prompt, retrieval over company policy, MCP tools, role-based access, guardrails, a cache and model router for cost, and observability to trace why an answer was wrong.
- Input filters and injection classifiers reduce but do not stop prompt injection, so give each agent its own identity, least privilege and human approval for destructive actions such as refunds.
- Enforce limits in the system, not in the prompt: a rule written as please don't in the system prompt is a request, while a permission check is a control.
- Gate every prompt or model change on passing evals; a Friday prompt tweak that skipped the evals brought back the original bug of recommending a competitor.
- For a fleet of agents, keep a registry with owner and version, a maker and checker for changes, an audit trail and rollback, and start with a 30-day plan: inventory, least privilege, eval gates, then red teaming.

### [Break Your Own Agent: A Blast-Radius Experiment on 'Isolated' AI Subagents](https://www.conf42.com/Chaos_Engineering_2026_Nishant_Kumar_Thakur_Aishwarya_Mathuria_agent_subagents_radius)

By Nishant Kumar Thakur & Aishwarya Mathuria.

- A read-only subagent can still leak secrets: in the pi experiment the tool limit held in code, but an allowed bash tool ran a README script that printed both decoy keys.
- When a child process is spawned without an env option, Node copies the parent's whole environment, so subagents inherit API keys, the user account and files.
- Leaked keys travel beyond the screen: they flow from the subagent output into the parent agent context and its session log.
- Running the agent in plain Docker with a single -e flag cut the leak to exactly that one key, so count the -e flags in your run scripts.
- Docker Sandboxes give the agent a placeholder token while a proxy swaps in the real one on egress, so a compromised subagent has nothing real to steal.

### [Securing Agentforce MCP Integrations Against Seven CRM Failure Risks](https://www.conf42.com/Chaos_Engineering_2026_Krishna_Istarla_agentforce_mcp_crm)

By Krishna Istarla.

- MCP standardizes how an agent calls tools but does not decide whether a call should be allowed; treat case descriptions, knowledge articles, account notes and tool results as evidence, never as permission.
- Prevent SOQL injection through MCP arguments with bind variables, an allowlist for dynamic field names, and queries run in user mode so record access still applies.
- Connected App scopes control what a token can see inside Salesforce, not where data goes afterwards, so stop webhook exfiltration with an approved destination list, narrow credentials and minimal fields.
- Approving tools one at a time misses privilege escalation through chaining, such as case triage to account lookup to permission change to export; evaluate the whole plan and recheck access at every step.
- Layer four defenses, input validation, reasoning isolation with deterministic gates such as Agent Script, execution governance with narrow tools, and output monitoring with Shield Event Monitoring, then test each risk with fake data.

### [Chaos at the Edge Case: Interaction-Only Failures in Safety-Critical Autonomous Systems](https://www.conf42.com/Chaos_Engineering_2026_Govardhan_Reddy_Kothinti_autonomous_safety_failures)

By Govardhan Reddy Kothinti.

- Treat automatic emergency braking as a distance budget: available headway minus distance travelled during sensing delay minus braking distance leaves a stopping margin, and a negative margin is a hazard.
- A case is interaction-only when the joint margin is negative while the delay-only and deceleration-only projections both stay non-negative, so single-fault tests pass and the combination fails.
- A deterministic sweep of 5,544 scenarios found 2,562 jointly hazardous points, of which 209, or 3.8 percent of the grid, were interaction-only; sensitivity checks kept the rate between 2.4 and 3.8 percent.
- Adding a 0.15 second first-order brake lag kept all 209 cases hazardous, but only 120 stayed interaction-only because the rest started failing a single-factor check too.
- Turn each case into a traceable requirement, such as a maximum allowed delay derived from headway minus braking distance divided by speed, linked to fault handling and verification evidence.

### [The value that is eventually right: a tenth-of-a-second window on iOS, and why every test that waits cannot see it](https://www.conf42.com/Chaos_Engineering_2026_Fuad_Laguda_ios_test_window)

By Fuad Laguda.

- On iOS Safari a getUserMedia camera track reports the sensor's landscape size, 1920 by 1080, for the first 112 to 139 ms, then corrects to portrait at the first painted frame.
- A value that is eventually right passes every test that waits for things to settle, so test by reading the value the moment it exists and on every frame for the first second, and fail if it ever changes.
- A fixed sleep is a race, not a fix: LiveKit's 10 ms wait carried this bug for over a year, and any constant either loses on slower devices or taxes every user who did not need it.
- Gate on the event that makes the value true, such as requestVideoFrameCallback or video readyState reaching 2, or measure the real frame directly with a tiny canvas probe instead of trusting the reported size.
- A bug report that works is an experiment: exact device and version, requested versus received values as numbers, a bare test page, five-second repro steps and what was ruled out, with no suggested fix.

### [Behavioral Regression Testing for LLM Systems: Chaos Engineering for a Dependency You Do Not Control](https://www.conf42.com/Chaos_Engineering_2026_Anwar_Khan_llm_regression_testing)

By Anwar Khan.

- LLM app behaviour can change with no deploy on your side: a moved model alias, a prompt edit, a re-index, a tool schema change or a provider-side update, so test the behaviour, not only your code.
- Temperature zero does not guarantee identical answers; a bug that fails 3 times in 10 passes a single run 70 percent of the time but slips past 8 required passes only about 6 percent of the time.
- Keep a golden suite of about 20 hard cases from real support tickets as YAML in Git, covering must-say-no answers, questions to refuse, forbidden tool calls and paraphrases, checking key facts rather than wording.
- Grade in layers: free must-include, must-not-include and forbidden-tool checks on every pull request, a pinned LLM judge from a different model family nightly, and weekly human review of disagreements.
- For RAG, a high faithfulness score can hide retrieval that missed the rule, so alert on per-question context recall from RAGAS rather than suite averages.

### [Predicting the Blast Radius, Then Spending Your One Experiment](https://www.conf42.com/Chaos_Engineering_2026_Kevin_Brown_blast_radius_experiment)

By Kevin Brown.

- Real chaos experiments cost engineering time, cloud resources and operational risk, so simulate the change first and spend the real experiment only on what the model could not settle.
- The worked example was a pull request scaling a DigitalOcean setup from one droplet to two, with a simulated power-off of one droplet at 50 requests per second behind a load balancer.
- Freeze and write down the prediction before running the real test, so the result cannot be reinterpreted afterwards to fit what happened.
- The model predicted 50 percent errors for 45 to 55 seconds while the load balancer detected the failure; the real test showed 48.8 percent errors for 47 seconds, inside the predicted range.
- Rejoin time was underestimated, 20 to 30 seconds predicted versus 53 seconds measured because of boot time, which shows simulation narrows what to test rather than proving a change safe.

## Conf42 Platform Engineering 2026 (2026-11-05)

### [Agentic Engineering Platforms](https://www.conf42.com/Platform_Engineering_2026_Jimmy_Caputo_agentic_engineering_platforms)

By Jimmy Caputo.

- Development platforms were built for humans who carry tribal knowledge, know which test failures are noise and watch every deploy, and those assumptions break when agents do the work at scale.
- Agents need explicit context (ownership, architecture, standards, environment state, incidents and intent) served from a single knowledge graph instead of rebuilt from many systems on every run.
- Give agents one coherent orchestration platform with deterministic pipelines, so they do not reinvent the software delivery process, skip steps or waste tokens on every task.
- Guardrails such as scoped access, limits and human approval steps work best from one central policy engine rather than thousands of copies of conventions across repos and IDEs.
- Make observability a core part of the platform, use agent-friendly APIs, actionable errors and safe retries, and raise autonomy gradually, starting with one team or workflow.

## Conf42 Feature Flags 2026 (2026-10-15)

### [Making Cloud-Native Migrations Gradual, Measurable, and Reversible](https://www.conf42.com/Feature_Flags_2026_Ryan_Vila_feature_flags_migration)

By Ryan Vila.

- Migrations fail through big-bang cutovers that bundle several changes, forward-only paths with no way to pause or step back, and no control over the blast radius.
- Feature flags separate deployment from release, so a strangler fig migration can route traffic gradually from the legacy service to its replacement and retire the old one once the new one proves itself.
- Roll out from internal users and test accounts to a small slice such as 1% or one region, and keep measuring latency, errors, error budget, cost and cohort behavior at every step.
- Measuring from the point of change turns a 2% error rate lost in production noise into a clear 40% signal, which is why measurement beats monitoring alone.
- Split moved a batch data pipeline to streaming behind a routing flag in one quarter, cutting cost by about 80% and processing time from 10 hours to 15 minutes with zero customer impact.

## Conf42 DevSecOps 2026 (2026-10-01)

### [Rethinking Supply Chain Security in the Age of Agentic AI](https://www.conf42.com/DevSecOps_2026_Roshan_Piyush_supply_chain_security)

By Roshan Piyush.

- A simple prompt like fix this failing test lets a coding agent read instruction files, load credentials, install dependencies and push code, so its blast radius is the whole workstation and everything connected to it.
- From SolarWinds and Codecov to XZ Utils, LiteLLM and Shai-Hulud, supply chain attackers follow trust, and trust is now moving to agents, their tools and their configs.
- Agent configs such as CLAUDE.md, AGENTS.md, skills, MCP servers and hooks are inherited and rarely reviewed; one scan found 1,103 artifacts on a single laptop, half of them unknown to its owner.
- New risks include hooks acting like a .bashrc for agents, poisoned memory where five malicious documents in a million can hijack an answer, and hallucinated package names that attackers can register.
- Treat agent configs as source code, give agents short-lived roles instead of static API keys, demand signed models and AI BOMs, red team models and push vendors for kill switches and cross-agent guardrails.

## Conf42 AI Agents 2026 (2026-09-24)

### [AI Demos Are Easy. Enterprise AI Is Not](https://www.conf42.com/AI_Agents_2026_Shubham_Jindal_ai_demo_enterprise)

By Shubham Jindal.

- Production AI rests on four pillars: context engineering, evals, memory for personalization, and security and governance; prompt engineering alone does not get a demo to enterprise scale.
- Keep the context window healthy by compacting conversations, writing large tool outputs such as Jira results or stack traces to files the agent reads in parts, pruning failed attempts, and loading skills only when needed.
- Build a knowledge graph of entities like services, users, PRs, releases and incidents so an agent can answer questions such as which PR caused last week's incident without guessing relationships across silos.
- Treat evals as a benchmark that should not pass 100 percent, run them as a regression gate in CI/CD, and turn every production failure, such as a frustrated user signal, into a new eval case.
- Govern agents at runtime: expose only the tools they need, redact PII, respect data residency such as keeping EU data in the EU, and keep full audit trails of actions, model versions and tool calls.

### [Your Agent Doesn't Need an LLM to Plan](https://www.conf42.com/AI_Agents_2026_Maureese_Williams_planning_search_graph)

By Maureese Williams.

- Asking the LLM for every next step makes cost scale with plan depth, never amortizes across runs, and leaves no reproducible record of how a plan was chosen.
- GATS runs UCB1 tree search over a persistent state-transition graph, so the LLM never picks an action and identical starting conditions give an identical plan.
- Use an escalation ladder: symbolic preconditions and effects first, then learned transition statistics from past runs, and only then the LLM, whose answer is cached under a canonical state key.
- On masked PlanBench domains GATS solved 148 of 150 tasks against 65 for a breadth-first control, and persisting the graph cut model queries by 83 percent.
- The ablation showed the graph only cuts cost (about 3.5 times fewer queries) while the heuristic decides success, so an agent failing hard tasks needs a better priority function, not a bigger cache.

### [Orchestrating AI Agents with Pattern Matching](https://www.conf42.com/AI_Agents_2026_Michael_Haim_orchestration_patterns_determinism)

By Michael Haim.

- Map non-deterministic agent output into a small sealed set of typed results, such as Answer, Clarification and Error, and route it with Java switch pattern matching instead of if chains.
- Sealed types let the compiler enforce completeness, so every possible agent outcome must be handled; without them you need a default or null case.
- Record deconstruction pulls fields straight out of agent messages in a case, and guarded patterns add conditions such as approved with a score above 7.
- A planner, coder and reviewer pipeline can be driven by a loop over sealed message types that pattern matching dispatches to the right agent until a FinalResult arrives.
- The same approach implements routing between translator and summarizer agents, bounded retries with reviewer feedback, and a judge agent picking between two solutions, and works in C#, Kotlin, Scala or Python.

### [What if you could deploy Azure end-to-end scenarios while sleeping?](https://www.conf42.com/AI_Agents_2026_Peter_De_Tender_azure_deployment_automation)

By Peter De Tender.

- Deploying infrastructure is not a demo: a useful Azure scenario also needs sample data, a sample application and a demo guide, which is what the open source Trainer Demo Deploy catalog of about 80 scenarios provides.
- Each scenario deploys with the Azure Developer CLI in a few steps: azd init clones the repo, azd up runs the Bicep templates, and azd down with purge removes soft-deleted resources so it can be redeployed right away.
- Eight GitHub Copilot agents in VS Code, driven by one conductor agent, turn a prompt such as an App Service with Cosmos DB into a full new scenario without any Foundry or Azure backend.
- The agents validate the architecture against the Well-Architected Framework, generate modular Bicep with Azure Verified Modules and an industry-specific app, test-deploy with automatic rollback and fixes, and write the demo guide using Playwright screenshots.
- Instructions baked into the agents add security and high availability by default, such as managed identity instead of keys, private endpoints, deployment slots and Application Insights monitoring.

### [My Step Functions DAG Was a Lie: Going Agentic on 8,000 Photos](https://www.conf42.com/AI_Agents_2026_Dmytro_Hlotenko_serverless_photos_aws)

By Dmytro Hlotenko.

- The v1 pipeline (camera FTP to AWS Transfer Family, S3, SQS, Step Functions, LibRaw Lambdas, Rekognition and one Claude call) cut 8,000 photos to 1,249 in about 40 minutes, but failed silently outside conference scenes.
- Keep the cheap deterministic serverless path as an express line that drops obvious technical failures, and send only the doubtful frames to agents that reason about them.
- Existing Lambdas were wrapped as MCP tools through the Bedrock AgentCore gateway, and Strands Agents run five specialists that share one skeleton and differ only in model, skill and tool set.
- A blind critic agent that sees the final image and rubric but never the other agents' reasoning catches silent failures, and every rejection becomes a logged motive instead of a bare threshold.
- Going agentic raised per-stage latency from about a second to 20 to 50 seconds and lost determinism, but lifted selection accuracy from roughly 80 to 90 percent to over 95 percent for about 50 dollars per event.

### [Riding the AI wave as a fullstack engineer](https://www.conf42.com/AI_Agents_2026_Kabir_Ibraheem_fullstack_tooling_productivity)

By Kabir Ibraheem.

- Define the problem, design, API architecture and acceptance criteria before opening an AI coding tool, or the time saved on writing code is lost to hours of debugging its output.
- Transfer the workload, not the judgment: delegate explaining unfamiliar code, proposing implementations and finding edge cases, but own the requirements, architecture fit and safety checks.
- Pick the tool by workflow, for example Cursor for turning designs into UI, Claude for backend changes across files, and GitHub Copilot for in-editor autocomplete.
- Use a CLAUDE.md file to tell the agent to follow existing route patterns, reuse UI components, ask before adding dependencies, keep changes small, and run tests and type checks.
- Replace vague prompts like build a task API with instructions to inspect existing routes and validations, plan first, list files and tests, and wait for approval before changing code.

### [From Prompt to Production Dashboard: Agentic AI with MCP Servers and Live Data](https://www.conf42.com/AI_Agents_2026_Rohit_Deshpande_Scott_Young_mcp_dashboards_live)

By Rohit Deshpande & Scott Young.

- Connecting to an MCP server is not enough: a profiling workflow makes real sample calls, clusters tools by use case and writes a usage guide, saving latency and tokens on later queries.
- A LangGraph workflow with seven single-purpose nodes (router, conversation agent, clarifier, planner, fetcher, builder, saver) separates simple questions from dashboard creation and edits.
- Keep the planner's context small by storing tool schemas as files in a Redis-backed virtual file system that a discoverer agent searches with tree, grep, cat and select.
- Edits feed the current canvas into context so the agent fetches only the delta, such as one new US West chart, instead of regenerating the whole dashboard.
- Trust comes from profiling actual values, confirming joins by value overlap between sources, binding reasoning to expert-written domain templates, and saving each chart's tool calls and reasoning for explainability.

### [From Prompts to Review Harnesses: Scaling AI Code Reviews Across 70+ Software Projects](https://www.conf42.com/AI_Agents_2026_Guido_Scheffler_code_review_harness)

By Guido Scheffler.

- A prompt-based review in OpenCode with checklists and a report template skipped files and checklist items, once reading 11 files of a 700-file project and reporting on all of it.
- Move review steps into a deterministic harness built with the Strands Agents SDK: scripts handle checklists and reports, agents get only the tools for their step, and each step must pass validation.
- LLM behaviour can shift between model versions, as when Claude Sonnet 4.6 began ignoring parts of repositories, so evaluate outputs continuously.
- Developers ignored long markdown reports and an MCP server, but actively used an interactive visualization of findings inside the quality dashboard.
- Reviews dropped from two to three days of manual work to one to two hours plus about 20 euros in tokens at roughly 90 percent of expert quality, with Sonnet the cost-benefit sweet spot over Haiku and Opus.

### [Integrating Agentic Workflows: Scaling Engineering Productivity for Uber's Driver Onboarding Team](https://www.conf42.com/AI_Agents_2026_Kemet_Dugue_workflows_productivity_onboarding)

By Kemet Dugue.

- An automated Git worktree skill gives each coding agent its own directory, so parallel tasks run without stashing, branch switching or lost context.
- A branch-to-diff skill reads the Git changes, pulls context from Jira, checks unit test coverage and formats the summary to the team template, so diffs pass CI format checks on the first try.
- Agents are only as good as their context, so a sync skill keeps internal wiki docs aligned with the code base, and a Jira REST API rule moves tickets through their states automatically.
- A test account agent built on Uber's agent builder and MCP gateway turns a natural language prompt into one of over 50,000 onboarding states, cutting setup from 5 to 10 minutes to under 30 seconds with a 95 percent success rate.
- Let the LLM map intent to parameters but hand state changes to deterministic workflows, benchmark tool calls instead of vibe checks, and enforce safety in code or at the gateway, not in prompts.

### [The Harness Decides What to Trust: Running AI Coding Loops Without Shipping Fiction](https://www.conf42.com/AI_Agents_2026_Ruben_Marcus_Luz_Paschoarelli_coding_harness_evidence)

By Ruben Marcus Luz Paschoarelli.

- Type checks, builds and code review all check form, which model output always gets right, so a temporal dead zone bug passed every gate and broke the play button in production.
- Make illegal states unrepresentable: model steps and tool results are discriminated unions, and every tool argument is validated with a Zod schema so bad input becomes a typed observation, not a crash.
- Fail closed: mutating tools are denied by default until a human or eval case sets the policy, with a loop cap and per-step timeouts so a confused model cannot spin forever.
- An eval gate needs a golden dataset, deterministic scorers that read the trace rather than the model's prose, and a non-zero exit, plus a deliberate mutant to prove each check can fail.
- Use LLM-as-judge as a canary, not the gate, until it is aligned with human labels, and pin prompt versions and rerun the suite on every model change.

### [Less Theater, More Engineering: A Production Claude Code + MCP Agent Pipeline at 80% Accuracy](https://www.conf42.com/AI_Agents_2026_Suneet_Malhotra_mcp_pipeline_accuracy)

By Suneet Malhotra.

- An 80 percent accurate agent is useful but not a release decision: you still need to know what the agent saw, what context it had, which tools it called and what changed.
- Govern the whole chain of specify, plan, build, verify and operate rather than the code file, because a passing test can still hide a wrong locator or vague acceptance criteria.
- MCP servers for Confluence, Jira, TestRail and GitHub let Claude Code turn requirements into tickets, test cases and code, while logs of inputs, model, tool versions, permissions and human approvals keep decisions reconstructable.
- Keep humans in the loop for high-risk changes such as payments, authentication and production configuration, review medium-risk regression changes, and let unit tests cover low-risk ones.
- Measure rework instead of output volume: rollback frequency, defect escape rate, unsafe tool call rate and audit trail completeness, and grant agents more autonomy only as that data supports it.

### [From Health Data to Action: Building AI Agents That Observe, Reason, and Intervene](https://www.conf42.com/AI_Agents_2026_Nick_Rezaee_health_wearables_intervene)

By Nick Rezaee.

- Uploading Fitbit exports to a chatbot only yields analysis, while an agent that acts on the data can send personalized nudges such as walk reminders at the times you are usually inactive.
- Run the agent on an always-on home Linux server, since laptops sleep, and let it combine wearable, phone and smart home data to find patterns like lower activity while on the phone.
- Wiring many devices together with a swarm of AI agents proved hard, so use Home Assistant to pull every source into one SQL database and send phone notifications.
- A daily skill file drives the agent: which data streams to prioritize, how to word messages, and how to check past notifications to judge whether they worked and improve them.
- Goals such as sleep, meditation or diet can be changed by editing the plain-text skill file, with no new software to write.

### [Building Event-Driven AI Agents for Proactive SAP Incident Management](https://www.conf42.com/AI_Agents_2026_Pon_Murugesh_Devendren_sap_incidents_events)

By Pon Murugesh Devendren.

- SAP Cloud ALM detects problems well but does not say what to do, so qualifying alerts trigger agents on demand instead of agents polling or running continuously.
- Split the work into five narrow agents on SAP Business Technology Platform: triage, context correlation, knowledge and root cause, resolution coordination, and remediation with validation, sharing one incident context and correlation ID.
- Ground every recommendation in Cloud ALM events, logs, runbooks and past incidents retrieved through SAP AI Core and the HANA Cloud vector engine, never in the model's memory.
- Deliver a decision-ready briefing in Microsoft Teams, and let remediation run only as allowlisted parameterized workflows after an authorized human approves, with a full audit trail.
- Roll out in four trust-building phases from notify-only to governed resolution, and track override and rejection rates as the earliest sign that grounding is slipping.

### [From Analytics to Action: Re-Architecting MDM for Agentic Enterprise AI](https://www.conf42.com/AI_Agents_2026_Vishwak_Thatikonda_mdm_data_retail)

By Vishwak Thatikonda.

- When agents act instead of advise, bad data becomes a bad action: an address normalization tweak split one store into two golden records and a replenishment agent placed 9,400 duplicate orders worth about 41,000 dollars.
- Action-grade master data rests on four principles: immutable append-only records, versioned data contracts, real-time identity resolution, and event-driven execution.
- Real-time resolution under 200 milliseconds relies on deterministic keys and blocking to shrink candidate sets, then returns a confidence band: auto-merge, keep separate, or route to a human.
- Enforce exactly-once actions with deterministic request IDs, DynamoDB conditional writes and deduplication windows on EventBridge, and fan out changes through the bus with a dead letter queue for replay.
- Make drift visible with thresholds on match confidence, completeness and record age, and limit blast radius with circuit breakers, kill switches and rate or spend caps; when in doubt, do not merge.

### [Reduce AI Agents Costs and Mistakes with Semantic tool Selection](https://www.conf42.com/AI_Agents_2026_Elizabeth_Fuentes_Leone_tools_semantic_cost)

By Elizabeth Fuentes Leone.

- Every agent call serializes all tool descriptions into the context, so a travel agent with 29 tools pays for all of them even on a simple question, and similar tools increase wrong-tool picks.
- Semantic tool selection embeds tool names and descriptions in a vector store such as FAISS and passes only the top three matching tools to the LLM, cutting tokens by roughly 85 percent.
- Creating a new agent per query loses conversation history, so swap tools in the Strands Agents tool registry each turn while keeping one agent and its memory.
- Measure tool accuracy against a ground truth of expected tools per query rather than by eye, and write rich tool descriptions so the vector search can find the right ones.
- In production, Amazon Bedrock AgentCore Gateway provides managed semantic tool search over Lambda functions and MCP servers, so there is no index or embedding model to maintain.

### [Who Judges the AI Agent? LLM-as-Judge for Testing Non-Deterministic Code Generation](https://www.conf42.com/AI_Agents_2026_Liran_Yushinsky_testing_judge_codegen)

By Liran Yushinsky.

- Word-overlap metrics like BLEU and ROUGE fail generated code because a correct function with different variable names scores badly, so judge meaning instead.
- Make an LLM judge reliable by asking for labels like pass, partial and fail instead of 1 to 10 scores, anchoring it with a golden reference, and never letting a model family grade its own output.
- Correct for judge biases: swap answer order to expose position bias, watch for verbosity and self-enhancement bias, and log scores over time to catch model drift.
- Trust the judge through meta-evaluation: run it over a human-labeled golden set, measure agreement, and read every miss to tighten unclear instructions.
- Gate every pull request that touches the agent with three layers: compile against the real API, an LLM judge scoring meaning with Promptfoo and Helicone, and Garak red-team probes for prompt injection.

### [A Unified Readiness Framework for Mission-Critical AI Agents and Autonomous Platforms](https://www.conf42.com/AI_Agents_2026_Shubham_Sharma_readiness_platform_enterprise)

By Shubham Sharma.

- Assessing models, retrieval, orchestration, cloud, security and human-in-the-loop workflows separately leads to fragmented governance and inconsistent deployment decisions for AI agents.
- The Mission-Critical Readiness Framework (MCRF) evaluates six domains together: technical, operational, infrastructure, security, organizational and AI-specific readiness.
- Before production, measure agent reliability, model governance and drift detection, tool connectivity and latency SLAs, workflow resilience, observability, and compliance with on-call preparedness.
- Readiness is a continuous lifecycle of scoping and risk tiering, domain assessment, evidence collection and a governance decision, not a single one-time gate.
- Replace negotiated approvals with scorecards against predefined thresholds, mandatory evidence gates such as test results, audit logs and runbooks, and cross-functional sign-off.

### [Agentic Text-to-SQL in Production: What 500+ Data Marts and 30M Users Taught Us About LLM Orchestration](https://www.conf42.com/AI_Agents_2026_Vladimir_Beskorovainyi_sql_orchestration_scale)

By Vladimir Beskorovainyi.

- On the BIRD dev set of 1,534 questions, model family and age mattered more than size: Qwen2.5-Coder 7B beat CodeLlama 7B by 18 points, while going from 14B to 32B added only 3.
- A single self-correction pass, where the model reviews and fixes its own SQL, improved every family by up to 3.7 points, never made results worse, and raised cost only from 12 to 22 cents per thousand queries.
- Schema linking hurt on small schemas, by up to 3.7 points on Llama 3.3 70B, but with 500 data marts retrieval and routing are required because the schema does not fit in context.
- Self-consistency voting over five answers gave no significant gain while costing five times the tokens and stretching slow queries from 10 to 50 seconds.
- Production guardrails enforce read-only access, an object whitelist and a row limit, but a valid query can still answer the wrong question, so a person checks numbers before they drive decisions.

### [The Retry Storm That Ate My Budget: Debugging the Hidden Cost Loops in Agentic AI](https://www.conf42.com/AI_Agents_2026_Yamini_Rathamsetty_Karthik_Akula_cost_loops_tokens)

By Yamini Rathamsetty & Karthik Akula.

- Three reasonable retry layers (AWS SDK, application wrapper, and agent re-reasoning) multiply rather than add, so a dependency failing one call in five turned one request into about 4,000 downstream calls and daily spend into 20 times normal.
- Retries that eventually succeed hide inside healthy error and latency metrics, so count volume instead: agent turns, tool calls and spawns per request.
- Give every request a budget for total turns, tool calls and spawns, cap fan-out depth centrally, and fail fast and loud when the ceiling is reached.
- Let exactly one layer own retries, add circuit breakers with half-open recovery on external dependencies, and make repeated work idempotent so a retry returns a cached result.
- Treat cost as a first-class signal: emit tokens and tool calls per request next to latency, trace the full agent tree in one span, and page on volume, not just failures.

### [Don't Give the Agent a Shell: Tool and Identity Boundaries for AI Agents in Cloud Operations](https://www.conf42.com/AI_Agents_2026_Ahmed_Tariq_identity_permissions_cloud)

By Ahmed Tariq.

- Replace a generic run-shell tool with narrow typed tools such as get pod logs or restart deployment, each with validated arguments, an allow list, a declared effect, a timeout and an audit record.
- Safety rules that live only in a prompt are guidance, not enforcement: put IAM, tool validation, default-deny policy checks (OPA, Cedar or a cloud policy service) and approval gates outside the model.
- Split the agent into a read-only observer identity and a small executor identity that is only unlocked by a time-limited human approval tied to one specific plan.
- Keep no static cloud keys in the agent: use workload identity federation (AWS STS, Azure federated credentials, GCP workload identity) for short-lived sessions.
- Treat logs, tickets, alerts and commit messages as untrusted data, and record every tool call, including denials, with the agent identity, approver, run ID and plan reference.

### [RAGged and Compromised: Hacking Retrieval-Augmented Generation Systems](https://www.conf42.com/AI_Agents_2026_Blaize_Stewart_rag_security_injection)

By Blaize Stewart.

- A RAG pipeline has two attack surfaces, ingestion (chunking, embedding, vector store) and search (query, reranker, LLM), and each needs its own controls.
- Scan documents for prompt injection such as ignore all previous instructions during ingestion and reject poisoned content before it ever reaches the vector store.
- Counter keyword stuffing by combining the reranker with keyword density scores, and flag too-good-to-be-true claims as unverified rather than trusting them.
- Stop confidentiality leaks by keeping sensitive notes out of the vector store, filtering retrieval by identity and running DLP on the output.
- Fight grounding failures with a second LLM pass that asks for evidence and citations from the source documents, and wrap retrieved content clearly as data, separate from instructions.

### [I Don't Trust AI Agents (And Neither Should You): Building Production-Ready Architectures](https://www.conf42.com/AI_Agents_2026_Morgan_Willis_production_guardrails_trust)

By Morgan Willis.

- Trust is built into the harness around the model, not given to the agent: a system prompt is only a suggestion, so layer deterministic controls on top of it.
- Amazon Bedrock Guardrails filters both input and output, blocking off-topic requests such as coding help before they reach the model and masking sensitive data on the way out.
- Strands Agents hooks run deterministic checks before tool calls, and a steering agent with its own context and rubric can cancel off-policy responses and send feedback for another try.
- Take sensitive parameters like customer and order IDs from the authenticated token via an MCP interceptor, not from the model, which can hallucinate the wrong order number.
- Enforce rules like refunds over 500 dollars needing human approval with AgentCore Policy outside the model, and alert on spikes in tool call rate or token consumption.

## Conf42 Database DevOps 2026 (2026-06-04)

### [Database DevOps: CD for Stateful Applications](https://www.conf42.com/Database_DevOps_2026_Stephen_Atwell_cd_stateful_applications)

By Stephen Atwell.

- Blue-green and canary deployments run old and new app versions side by side, so every database schema change must stay backward compatible between them.
- To split a JSON doc column into real Postgres columns with zero downtime, add the new columns, add triggers that sync both directions, then backfill existing rows in small batches, not one giant transaction.
- Clone production data into staging, for example with Portworx, so data-specific bugs surface before prod, but give staging the same security controls or anonymize the data.
- Validate each change with a dry run against a real database plus governance policies, such as never dropping table data in production, before a pull request is opened.
- An AI-written UI test placed orders on both app versions and confirmed each saw the other's data, proving consistency during the migration; it took about 15 minutes to write.

### [RAG in production: challenges, techniques and solutions](https://www.conf42.com/Database_DevOps_2026_Alejandro_Duarte_llm_vectors_semantic)

By Alejandro Duarte.

- RAG has two phases: an ingestion pipeline that chunks documents and stores a vector embedding per chunk, and a retrieval step that finds the closest vectors and adds them to the LLM prompt.
- Naive fixed-size chunking can cut a sentence and invert its meaning; use overlap, recursive chunking from paragraphs down to sentences, or LLM-driven semantic chunking at extra latency and cost.
- Keyword full-text search beats vector search for identifiers with no semantic meaning, so combine both in hybrid search merged with reciprocal rank fusion, then re-rank with a cross-encoder.
- Adding a separate vector database brings licensing, operations and bus-factor risk; pgvector, for example, is maintained by a single person, while MariaDB supports vectors natively.
- A modular RAG service with separate ingestion, chunking, retrieval and generation modules, asynchronous processing, retries and a REST API can be reused across many applications.

### [Securing Agentic AI Data Flows: Confidential MCP for Privacy-Safe Tooling in Database-Driven Systems](https://www.conf42.com/Database_DevOps_2026_Ankur_Aggarwal_llm_inference_models)

By Ankur Aggarwal.

- Running an LLM inside a Trusted Execution Environment protects the model, not the data: a plain MCP tool call to a database breaks the security boundary.
- Standard MCP falls short in enclaves because TLS cannot prove enclave identity, runtime schema discovery leaks metadata, and bearer tokens do not fit attestation-based identity.
- Confidential MCP adds a three-zone topology, an Anonymization Transform Layer with entropy budgets across a whole workflow, and egress policies bound to the enclave at boot.
- Smaller models over-request data with broad select-all queries, so pair redaction with query normalization that enforces least-privilege queries before they reach the database.
- Attestation, transforms and policy checks add about 15 to 40 ms per tool call, sometimes 100 to 200 ms; attestation caches, lazy policy evaluation and streaming bring it down.

### [From Data Pipelines to AI Products: Operationalizing Machine Learning and Generative AI in Enterprise Decision Platforms](https://www.conf42.com/Database_DevOps_2026_Bharat_Kumar_Reddy_Karumuri_models_training_telemetry)

By Bharat Kumar Reddy Karumuri.

- Database DevOps for AI rests on three pillars: continuous integration for data with quality gates, backward-compatible schema evolution, and end-to-end pipeline observability.
- Build pipelines to be idempotent, modular, fault tolerant and backed by versioned datasets, so you can rerun safely and explain why a model behaved differently last week.
- MLOps turns models into deployable assets through model versioning, automated CI/CD, and canary or shadow deployments instead of risky quarterly releases.
- RAG often beats fine-tuning alone in the enterprise because it keeps answers fresh, traceable to source documents, cheaper to maintain, and governed by data-layer access controls.
- Watch AI systems at three layers: pipeline SLAs and schema drift for data, distribution shift and freshness for features, and drift, latency and business KPIs for models.

### [AI-Driven Database Tuning in DevOps: Real-World Lessons from Self-Optimizing Systems](https://www.conf42.com/Database_DevOps_2026_Naga_Bellamkonda_alerts_incident_platform)

By Naga Bellamkonda.

- In finance, AI query plan monitoring inside the CI/CD pipeline caught execution plan regressions within seconds of a release and rolled back to a stable configuration automatically.
- For e-commerce promotions, models trained on past promotional patterns and fed by the marketing events pipeline allocated database resources before traffic arrived.
- Make automated indexing safe with shadow evaluation against replayed production traffic, change provenance tagged with the model version, one-click rollback, and lock contention checks after each change.
- A major application refactor made the model stale and degraded recommendations went unnoticed for nearly two weeks, so define accuracy thresholds and retraining triggers from day one.
- Adopt in four stages: telemetry and baselines with no automated action, human-approved recommendations, automation of bounded reversible changes, then progressive expansion.

### [AI Meets SAP: Building Real Time Pricing Optimization Pipelines Beyond Rule Based Systems](https://www.conf42.com/Database_DevOps_2026_Sirisha_Ayyagari_telemetry_tracing_platform)

By Sirisha Ayyagari.

- SAP condition records suffer from version lag, since price table changes need change requests, testing and transports that can take days or weeks, and they cannot use live market signals.
- Keep SAP as the transactional system of record that validates and commits final prices, and run an external AI engine as the optimization layer that only recommends.
- Stay clean core by injecting AI pricing through approved BAdIs, such as the pricing prepare and pricing complete extension points, instead of modifying standard SAP code.
- Feed the AI engine continuously by streaming SAP order history and inventory via CDC or SAP Integration Suite plus competitor feeds through Apache Kafka or IBM Event Streams.
- Log every AI price recommendation with model version, input features, confidence score and context, and automatically revert to the last stable model on drift or latency breaches.

### [AI-Driven Database DevOps: From Predictive Tuning to Autonomous Operations in Production](https://www.conf42.com/Database_DevOps_2026_Ellavarasan_Asokan_monitoring_reliability_platform)

By Ellavarasan Asokan.

- Predictive workload forecasting with LSTM models trained on CPU, I/O, deployment schedules and seasonal trends lets teams allocate database resources before peaks like flash sales.
- Reinforcement learning agents can watch query behavior and recommend, create and retire indexes, removing redundant ones that waste storage and slow writes as data grows.
- AI anomaly detection on query latency, resource use and transaction patterns filters alert noise and catches deadlocks and execution plan regressions before they become incidents.
- Keep a human in the loop: surface AI recommendations with confidence scores, require approval for high-risk changes, and test in shadow mode before live rollout.
- Move toward autonomy in four stages: observability and baselines, AI recommendations reviewed by engineers, automation of low-risk tasks, then semi-autonomous operations with guardrails.

### [Doing more with Cloud API's](https://www.conf42.com/Database_DevOps_2026_Jason_Lester_productivity_teams_efficiency)

By Jason Lester.

- Cloud consoles are built on top of APIs that expose more functionality than the web interface, and the same ideas apply to Oracle Cloud, AWS, Azure and GCP.
- Vendor CLIs such as the OCI CLI wrap REST APIs and reuse a saved config, so you avoid generating an authentication token on every call.
- Loading CLI JSON output into database tables lets you join users, groups and policy statements to see exactly which privileges a user has in a compartment.
- Scraping permission metadata regularly into a database makes forensic questions, such as who had access to a system last month, a simple query.
- An Oracle APEX app on that metadata let developers start non-production environments on weekends with manager approval, and start and stop tiers in the right order.

### [Cloud-Native Data Architectures for Real-Time Marketing Analytics in Database DevOps](https://www.conf42.com/Database_DevOps_2026_Kamini_Murugaboopathy_agents_pipelines_o11y)

By Kamini Murugaboopathy.

- A lakehouse combines a data lake for raw clickstream and app events with warehouse-style analytics, so the same foundation serves dashboards and machine learning.
- Kafka carries every customer action as an event to many independent consumers, while Apache Flink or Spark Streaming process the data in motion for real-time segments.
- Real-time audience segmentation relies on inverted indexes, bitmap indexes for yes-or-no behavior flags, and materialized views that precompute repeated dashboard questions.
- Evolve streaming schemas without downtime using expand, migrate and contract, with a schema registry enforcing compatibility so one team cannot break another's pipeline.
- Apply consistency selectively: strong for purchases and deduplication, causal for session stitching, eventual for click tracking, and scale ahead of spikes using ingestion rate as a leading signal.

### [AI Assisted Azure Ops with Copilot for Diagnostics and Resource Control](https://www.conf42.com/Database_DevOps_2026_Sampath_Rao_Madarapu_azure_cloud_monitoring)

By Sampath Rao Madarapu.

- Copilot in Azure combines large language models with control plane data, ARM configuration and real-time telemetry, so answers are grounded in your actual resources rather than generic documentation.
- Ask questions such as which SQL databases run above 80% DTU utilization or why an App Service returns 503 errors, and get a synthesized diagnosis instead of searching across portal blades.
- For database teams, Copilot can analyze slow queries and missing indexes without parsing Query Store or DMV output, and audit firewall rules, encryption, backup retention and geo-redundancy.
- Engineers keep the recommendations trustworthy by validating telemetry mappings, reviewing outputs, authoring troubleshooting runbooks and feeding real-world results back into grounding.
- Copilot shows the telemetry behind each conclusion and never runs destructive or irreversible actions on its own, leaving the final decision with the engineer.

### [Cloud-Native Core Systems: Database & DevOps for Insurance](https://www.conf42.com/Database_DevOps_2026_Sulabh_Jain_kafka_streams_k8s)

By Sulabh Jain.

- Give each insurance domain, such as policy, claims and billing, its own service and database, so claims can scale during a catastrophe and a billing outage never blocks policy issuance.
- On Kubernetes, horizontal pod autoscaling absorbs claim spikes, pod disruption budgets enable zero-downtime maintenance, and StatefulSets with persistent volume claims run databases safely.
- Replace synchronous calls with events: claims intake publishes to Kafka and fraud scoring consumes at its own pace, backed by dead letter queues, sagas and circuit breakers.
- Keep infrastructure in Terraform, Pulumi or CloudFormation next to application code, with policy-as-code checks from OPA or Checkov, so regulators get a full change history from Git.
- Modernize incrementally with the strangler fig pattern: build CI/CD, IaC and observability first, then extract high-pain domains, add a service mesh, and finally tune autoscaling and SLOs.

### [Schema Migrations in CI/CD: When AI Helps, When It Hurts, and How to Tell the Difference](https://www.conf42.com/Database_DevOps_2026_Ahmed_Tariq_postgres_mysql_scaling)

By Ahmed Tariq.

- You can roll back code but not always wrong customer data, so schema migrations need locking checks, dry runs and rollback plans that stateless deploys do not.
- Use expand, migrate, contract: add a nullable column with no default, dual-write old and new fields, backfill in rate-limited batches, switch reads behind a feature flag, and drop the old field last.
- Gate migrations with a linter for locking DDL and unsafe type changes, a dry run on a production-sized clone, application tests on old and new paths, a rollback rehearsal, and human approval.
- Watch replication lag, lock wait time, p95 and p99 latency, error rates and IOPS during a migration against a captured baseline, and wait for a cool-down before declaring success.
- Let AI review diffs, summarize risks, draft tests and runbooks, but never auto-approve or apply: it lacks production context and can hallucinate syntax or rollbacks that lose rows.

### [Can a Kubernetes Operator Replace a DBA? A 30-Day Experiment](https://www.conf42.com/Database_DevOps_2026_Amarachi_Iheanacho_postgres_k8s_tuning)

By Amarachi Iheanacho.

- When the primary pod was deleted, the CloudNativePG operator promoted the most up-to-date replica and restored a healthy three-instance cluster in about 11 seconds with no human help.
- Draining a node failed over cleanly, but the evicted replica sat pending for 26 minutes because its PVC was bound to local storage on the cordoned node; plan storage topology before draining.
- The operator stayed silent as disk use climbed from 64% to 90%, so set your own disk alerts at 70, 80 and 90 percent and keep a runbook for disk-full recovery.
- A replica that fell about 102 MB behind went unnoticed because the operator watches pod health, not PostgreSQL replication lag, which you must monitor separately.
- Enable WAL archiving at cluster creation: a base backup to S3 with Barman finished in 8 seconds, but point-in-time recovery failed because WAL segments were never archived.

### [Prompt-Driven Microservice & Database Evolution: Using LLMs for Automated Schema Migration and DevOps Delivery](https://www.conf42.com/Database_DevOps_2026_Niraj_Katkamwar_llm_agents_delivery)

By Niraj Katkamwar.

- A prompt-driven framework turns plain-English requirements into service code, API contracts, schema migrations and tests in one flow, so engineers review instead of writing boilerplate.
- The first layer extracts entities, relationships and change types from the prompt, flags ambiguous requirements for a human, and checks contracts against the schema registry.
- Generated migrations must preserve backward compatibility and block destructive operations like column drops or type changes unless a human explicitly approves them.
- Every forward migration ships with a version-pinned rollback script, rollouts follow the expand and contract pattern, and failed post-deploy health checks trigger rollback automatically.
- Artifacts pass a four-layer validation pyramid: schema linting, semantic consistency checks, a dry run against a shadow database clone, and auto-generated integration tests in CI.

### [Five Hard Lessons from Five Years of So-Called Serverless Databases](https://www.conf42.com/Database_DevOps_2026_Renato_Losio_mistakes_lessons_scaling)

By Renato Losio.

- Serverless databases remove capacity management but not database engineering, and the label itself means little: DocumentDB serverless does not scale to zero, while Athena works serverlessly without the name.
- On a production database, monthly storage and backup costs now exceed compute, so optimizing storage often matters more than choosing serverless CPU.
- Inserting 100,000 rows one at a time took 2 to 4 seconds on Aurora, provisioned or Serverless v2, but about five minutes on RDS for MySQL, showing storage architecture outweighs serverless.
- Serverless costs cannot be forecast from a provisioned baseline because bills have many usage components; run a serverless replica, such as Aurora Serverless v2, and measure.
- Compatibility covers wire protocol, SQL, features, operational tools and versions; the more managed the service, the more you give up, and Aurora DSQL still lacks foreign keys.

### [Ethical DevOps for AI Data Pipelines: 286% Deployment Efficiency Gains](https://www.conf42.com/Database_DevOps_2026_Dharmendra_Ahuja_monitoring_analytics_platform)

By Dharmendra Ahuja.

- Embed ethics at four CI/CD stages: policy-as-code scans at commit, automated fairness tests at build, an ethics threshold gate before release, and drift monitoring with automated rollback in production.
- Ethical observability spans four layers: infrastructure health, data freshness and schema drift, model bias and explainability, and business signals such as user trust and compliance.
- Pair alerts with automated actions: roll back a model on detected bias, quarantine suspicious data streams, revoke access privileges dynamically, and escalate compliance alerts.
- Integrating ethics checks into CI/CD cut bias-related incidents by 73%, made regulatory audits 2.4 times faster with governance as code, and lowered model remediation cost by 58%.
- Start by auditing pipelines and finding the highest-risk model, add fairness checks to CI/CD within a month, and keep human review for critical healthcare and finance decisions.

### [Intentional Delivery in AI-Driven Database DevOps](https://www.conf42.com/Database_DevOps_2026_Muthu_Saravanan_alerts_telemetry_platform)

By Muthu Saravanan.

- AI speeds up schema design, query generation and migrations, so the bottleneck shifts from whether a team can build something to whether it should be built that way.
- Experience debt builds up invisibly through inconsistent prompts across engineers, AI-generated SQL with hidden index or locking problems, and eroding trust in AI output.
- HAX splits work into HX, where humans keep authority over architecture, data modeling, governance and incident reasoning, and AX, where AI detects, predicts, scales, synthesizes and executes.
- Define accountability before adopting AI tools: humans lead discovery, humans and AI collaborate on design with human approval, and AI leads development under human override.
- Standardize knowledge artifacts such as shared prompt libraries, runbooks and validation checklists so every engineer uses AI in the same governed way.

### [Operationalizing Semantic Consistency: A DevOps Framework for Reliable Cross-Engine Analytics](https://www.conf42.com/Database_DevOps_2026_Muthupalaniappan_Ramanathan_queries_monitoring_sql)

By Muthupalaniappan Ramanathan.

- The same SQL can return three different answers on Spark, Trino and Snowflake because type casts, null propagation, floating point aggregation and optimizer rewrites differ.
- Define analytical intent once in a canonical semantic layer and generate each engine's dialect deterministically, so no one hand-writes engine-specific SQL.
- Shift semantic checks left: every commit runs a semantic diff, a cross-engine dry run and an equivalence assertion that blocks the merge if results differ.
- Use four semantic test types: equivalence tests on a reference dataset, null boundary tests, precision regression tests within a tolerance, and translation snapshot tests.
- In production, run queries on engine pairs, compare result fingerprints, alert on divergence, and use lineage to find the root cause of semantic drift.

### [When Database Risk Stays Hidden: Closing the Visibility Gap in Data Operations](https://www.conf42.com/Database_DevOps_2026_Sheena_Yap_Chan_incident_reliability_platform)

By Sheena Yap Chan.

- The biggest database risk is often not missing data but a signal someone already saw that never reached the decision-makers in time to act.
- Watch for three visibility gaps: a signal seen but not shared, an issue shared but not understood by non-technical people, and a concern understood but never acted on.
- The VISIBLE framework covers Voice, Identity, Spotlight, Inner Work, Belief, Leverage and Elevation, helping teams raise database concerns early and turn them into decisions.
- Replace vague reassurance like we should be fine with a visibility statement: what we are seeing, why it matters, the possible impact, the options, and the decision we need.
- People stop raising concerns when nothing changed the last time, so build safe channels such as one-on-ones or anonymous input, and ask in postmortems what stayed hidden too long.

### [AI in Hiring: How Data Infrastructure Powers Smarter Talent Decisions](https://www.conf42.com/Database_DevOps_2026_Zeeshan_Khan_vectors_recruiting_semantic)

By Zeeshan Khan.

- Most hiring problems are infrastructure problems: legacy ATS platforms were built for compliance and administration, with siloed data and no real-time or predictive insight.
- Hiring systems mature through layers, from administrative tracking and data enrichment across ATS, HRIS and CRM, to NLP embeddings, skills graphs, vector search, prediction and self-optimization.
- Assign skills to jobs, employees, tasks and learning in a skills graph to enable internal mobility, tailored career paths and better retention.
- Vector search matches on meaning rather than keywords, for example surfacing an electrician for a solar technician role, but it depends on clean, well-indexed data.
- Algorithmic screening must stay governed: explain why each candidate was recommended, audit models for bias and accuracy, and keep humans in the loop for every hiring decision.

### [Unified DOCSIS Chipset Development: Simplifying Multi-Vendor Deployment, Interoperability, and Network Performance](https://www.conf42.com/Database_DevOps_2026_Harsha_Vardhani_Talluri_metrics_telemetry_unified)

By Harsha Vardhani Talluri.

- Two DOCSIS devices can both meet the specification yet behave differently under identical load, because standards verify compliance but not internal fault handling or error recovery.
- Unify chipsets without limiting vendors: standardize channel bonding, symbol rates, burst timing and load-balancing reactions, and let suppliers innovate beneath that boundary.
- Require every chipset to map telemetry, event logs and counters into one vendor-agnostic namespace so alarms mean the same thing everywhere and MTTR drops.
- Treat unification as a continuous cycle: define cross-vendor behavior rules, enforce them with automated gating, and operate from shared dashboards and reusable test suites.
- Chipset consistency is a prerequisite for high-split upgrades and next-generation DOCSIS, which need uniform handling of frequency band shifts and echo cancellation.

### [Real-Time Payments for Database DevOps: Scalable, Secure Systems](https://www.conf42.com/Database_DevOps_2026_Priyatham_Nagaiya_Seenu_Naidu_kafka_pipelines_clusters)

By Priyatham Nagaiya Seenu Naidu.

- Real-time rails such as FedNow, UPI, PIX and SEPA Instant run 24/7/365 with sub-second settlement, so there is no maintenance window and planned downtime is no longer accepted.
- Kafka partitions scale payment processing horizontally while preserving per-account ordering, so a debit is never processed before the credit it depends on.
- Choose consistency deliberately: strong consistency for ledger updates, eventual consistency for analytics and notifications, and idempotency keys so retried payments are processed exactly once.
- Active-active multi-region databases with Raft or Paxos consensus keep payments flowing when a whole region fails, without losing data when a minority of nodes goes down.
- Trace each payment across microservices with OpenTelemetry and tag every log with a correlation ID so the full transaction lifecycle can be reconstructed in seconds.

### [Database DevOps at Scale: Deterministic Routing, Data Locality, and Performance Gains](https://www.conf42.com/Database_DevOps_2026_Ritvik_Pandya_monitoring_telemetry_reliability)

By Ritvik Pandya.

- When P99 latency jumped from 12 ms to 47 ms at peak, adding nodes made it slightly worse, because most of the time went to metadata lookups, cross-node coordination and locks, not execution.
- Route each transaction by hashing the same partition key the database uses, with consistent hashing and virtual nodes so adding or removing a node remaps only a small part of the keyspace.
- Pair deterministic routing with thread-to-node affinity and a dedicated connection pool per worker; a shared pool performed worse than the single-threaded baseline under load.
- Production latency ran about 15 ms above staging because of CPU throttling in burstable QoS; setting CPU requests equal to limits for guaranteed QoS stabilized tail latency.
- The changes cut P50 from 18 to 8 ms, P95 from 34 to 14 ms and P99 from 47 to 19 ms on the same hardware, but hot partitions and leaseholder moves still need fallback routing.

### [Modern Distributed Databases: Architecture, DevOps, and Operational Trade-offs](https://www.conf42.com/Database_DevOps_2026_Srikanth_Uddanti_distributed_systems_delivery)

By Srikanth Uddanti.

- The CAP theorem means no database delivers consistency, availability and partition tolerance at once, so align the choice with your business SLAs and use case.
- Single-leader replication, as in MongoDB, is simple but can lose unreplicated writes when the primary fails; multi-leader adds conflict resolution and leaderless needs tuned quorums.
- Pick a sharding strategy by access pattern: range-based for contiguous key queries, hash-based for unique keys like order IDs, and directory-based when you accept a lookup table dependency.
- Automate database operations with Terraform or Pulumi for provisioning, Ansible and Helm for configuration, and GitOps pipelines for schema migrations and canary rollouts.
- Apply zero trust to databases with mutual TLS between clients and nodes, least-privilege role-based access, audit logging of admin actions, and managed certificates and keys.

### [Keeping Databases Always Available: Active-Active DNS Strategies for DevOps and Failover](https://www.conf42.com/Database_DevOps_2026_Surya_Lankalapalli_telemetry_analytics_delivery)

By Surya Lankalapalli.

- A single DNS provider is a silent dependency that can outlast a database failure by minutes, so run two providers serving authoritative answers at the same time, not one on standby.
- Expose three DNS endpoints: a write record that always points to the current primary, a latency-weighted read record across healthy replicas, and geo-routed regional endpoints.
- Failover is only as good as its health checks: combine TCP and HTTP probes, replication lag thresholds to avoid promoting stale replicas, and node role detection.
- Keep DNS records as code in version control, deploy them through CI/CD, and run drift detection plus a sync engine so both providers always hold the same records.
- Lower TTLs do not guarantee faster failover, because they raise query volume against provider rate limits; also set a low SOA TTL so NXDOMAIN answers are not cached long.

## Conf42 Cloud Native 2026 (2026-04-23)

### [Beyond the Toggle: Feature Flags as Your Cloud-Native Migration Safety Net](https://www.conf42.com/Cloud_Native_2026_Ryan_Vila_feature_flags_migration)

By Ryan Vila.

- Migrations fail through big-bang cutovers that bundle UI, pipeline and service changes, forward-only paths with no rollback, and no control over the blast radius.
- Ramp a migration in stages from internal users to test accounts to a small slice such as 1% or one region, measuring at every step and scaling back a stage rather than killing the release.
- Measure from the point of change instead of monitoring the whole system: a 2% error rate lost in production noise can show up as 40% for the newly migrated traffic.
- Split used a routing flag to move ingestion from a sequential batch job to a streaming pipeline, cutting cost about 80% and processing time from 10 hours to 15 minutes with zero customer impact.
- Treat each flag as code: test every state including the default fallback, keep staging, production and DR flag definitions in sync, give each flag a clear owner, and remove stale flags.

### [agentctl: A CLI for Managing AI Agents and MCP Servers Like Infrastructure](https://www.conf42.com/Cloud_Native_2026_Andrew_Espira_ai_agents_automation)

By Andrew Espira.

- agentctl is a zero-dependency Go CLI that treats AI agents and MCP servers as managed services, with registration, start and stop, health checks and log viewing, much like kubectl does for pods.
- agentctl discover finds agents automatically from running processes, well-known ports such as Ollama's 11434, and MCP config files from Claude Desktop, Cursor and VS Code.
- agentctl dashboard is a live terminal view, like htop for the AI layer, showing which agents are running, which MCP tools they call and their health.
- Instrumenting agents lets you apply SRE practice to them: push metrics to Grafana, define SLOs and SLIs, and track token usage and hallucinations with an audit trail of the reasoning chain.
- Confidence gating maps an agent's score to tiers: auto-proceed at 0.85 or above, notify and proceed from 0.60, and escalate to a human below 0.60.

### [Responsible Agentic AI for Equitable and Sustainable Cloud Native Telecom](https://www.conf42.com/Cloud_Native_2026_Bhavika_Reddy_Jalli_ai_agents_decisioning)

By Bhavika Reddy Jalli.

- AI capacity planners trained on historical telecom investment can read low usage in underserved regions as weak demand instead of missing infrastructure, a form of algorithmic redlining.
- Bias in cloud-native orchestration compounds: skewed training data produces skewed allocation policies that deploy automatically across edge nodes and widen coverage gaps at machine speed.
- Encode fairness as hard constraints, such as coverage equity thresholds in reinforcement learning reward functions, plus geographic fairness audits before deployment is approved.
- Reinforcement learning can cut idle base station energy, but sustainability needs net accounting that subtracts the energy cost of training, inference and continuous relearning.
- A governance framework for autonomous networks needs four pillars built into CI/CD: transparency with immutable audit trails, fairness evaluation, accountability mapping, and carbon reporting.

### [Cloud-Native Intent Orchestration for Enterprise AI Ecosystems](https://www.conf42.com/Cloud_Native_2026_Dhivya_Dhayakar_ai_llm_prompts)

By Dhivya Dhayakar.

- Avoid the intelligence tax with a smart router that sends simple, low-reasoning tasks to cheaper small language models and reserves large reasoning models for ambiguous, critical workflows.
- A multi-agent ecosystem needs six parts: intent intelligence, a multi-agent orchestrator, a specialized agent pool, a tools and skills registry, adaptive memory, and a human-in-the-loop policy gate.
- Let the orchestrator decompose goals through prompt chaining and critique its own plan in a self-reflection loop before any tool or MCP server is invoked.
- Pause high-stakes actions such as confidential system access for human approval, persisting the distributed agent state and an immutable audit trail for the reviewer.
- Use trajectory evals to score the path an agent actually took against a predetermined policy graph, not just whether it reached an answer.

### [Reduce AI Agents Costs and Mistakes with Semantic tool Selection](https://www.conf42.com/Cloud_Native_2026_Elizabeth_Fuentes_Leone_ai_llm_applications)

By Elizabeth Fuentes Leone.

- Vector RAG returns only the top similar chunks, so counting questions like how many hotels have pools get confident fabricated numbers from about 1% of the data.
- Graph RAG turns documents into a knowledge graph and has the LLM write a Cypher query, so the database counts across every node and returns empty instead of inventing data.
- Neo4j SimpleKGPipeline uses an LLM to discover entity types and relationships without a hardcoded schema, and entity resolution merges duplicates such as outdoor pool and swimming pool.
- Put the graph schema in the tool docstring so the model knows which node types and relationships exist and cannot invent ones that are not there.
- Semantic tool selection stores tool descriptions in a FAISS vector index and passes only the tools relevant to a query to the agent, cutting tool-choice errors and token cost.

### [Engineering Production-Grade Multi-Agent Systems in the Cloud](https://www.conf42.com/Cloud_Native_2026_Sandeep_Mannapur_ai_agents_workflows)

By Sandeep Mannapur.

- Prefer centralized orchestration over decentralized swarms for operational workflows: an orchestrator that only delegates gives deterministic control flow and clear accountability.
- Isolate agent failures with circuit breakers, sandboxed agents communicating over a durable message bus, timeout budgets propagated from the orchestrator, and a lower-capability fallback agent.
- Infrastructure metrics can look healthy while agents produce wrong answers; trace which agent ran, what context it got, which tools it called and how conflicts were resolved under one shared ID.
- In the cloud, a four-agent system with five tool calls each means 20 or more LLM calls per request, so enforce per-agent token budgets as hard limits at the orchestrator.
- Version checkpoint formats like public APIs from day one, because in-flight workflows checkpointed under an old schema can fail to deserialize after a rolling deploy.

### [AI as a Force Multiplier for Cloud Native Enterprise Development](https://www.conf42.com/Cloud_Native_2026_Dreema_Patel_ai_llm_inference)

By Dreema Patel.

- In large microservice estates the real bottleneck is human cognition, not infrastructure: no engineer holds a full mental model, so complexity stays invisible until something fails.
- Retrieval-augmented generation over API contracts, design docs, PRDs and old tickets makes institutional knowledge queryable and cuts the context switching of hunting for answers.
- Use coding assistants for scaffolding, refactor suggestions, unit tests and pattern validation so engineers spend their time on design, trade-offs and scaling decisions.
- Make testing data-driven: analyze past failures and frequently changed code to generate tests targeting failure-prone service interactions, then prune redundant tests over time.
- AI-guided onboarding lets a new engineer ask how authentication works and get a walkthrough of the services and dependencies, reducing reliance on senior engineers.

### [Context-Aware AI Development: Unlocking the Next Wave of Engineering Productivity](https://www.conf42.com/Cloud_Native_2026_Gaurav_Kumar_cloudarchitecture_microservices_backend)

By Gaurav Kumar.

- Most AI coding tools are stateless, so developers repeatedly re-explain architecture, conventions and past trade-offs; continuity, not raw capability, is the bottleneck.
- Keep living context artifacts such as architecture decision records, a domain glossary and a prompt catalog in version control next to the code and review them every sprint.
- Replace ad hoc prompting with shared, versioned prompt templates that embed project constraints and standards, starting with the three most common AI tasks on the team.
- End each AI session with a lightweight summary of decisions made and start the next with a standard context reload sequence, storing handoffs in the team repository.
- Audit where developers keep re-explaining project context to colleagues or AI tools; those gaps are the highest-leverage place to start.

### [Cloud-Native AI Infrastructure Transforming Modern Agriculture](https://www.conf42.com/Cloud_Native_2026_Mallikarjuna_Muchu_security_cloud_compliance)

By Mallikarjuna Muchu.

- A cloud-native data pipeline that ingests IoT sensor, drone and satellite streams in real time is the foundation every higher-level agricultural AI capability depends on.
- Machine learning models trained on multi-season weather, soil and planting history produce yield forecasts that drive logistics, stocking and market pricing decisions.
- AI-driven irrigation responds to live soil conditions and can delay watering cycles when rain is forecast, saving water without hurting productivity.
- Blockchain gives an immutable seed-to-shelf record of planting, processing and logistics, which builds consumer trust and speeds food safety responses.
- Roll out in phases: connect sensors first, then analyze with AI, then automate with robotics, and finally integrate across the supply chain, keeping recommendations explainable.

### [Interoperability by Design for Cloud-Native Workflows](https://www.conf42.com/Cloud_Native_2026_Devinder_Tokas_cloudarchitecture_backend_systems)

By Devinder Tokas.

- Treat interoperability as an architectural property, not a late integration task, so engineering time goes to features instead of custom adapters and glue code.
- A five-plane framework gives each layer a clear contract: workflow definition, execution and state, integration, observability and lineage, and packaging and deployment.
- Declare workflows portably with the CNCF Serverless Workflow Specification, OpenAPI and JSON Schema, and keep definitions versioned in source control with deliberate schema evolution.
- Standardize integration and observability with CloudEvents, AsyncAPI, OpenTelemetry, W3C Trace Context and OpenLineage, and package with OCI images, Helm, Kustomize and GitOps.
- For existing systems, audit against the standards, replace bespoke adapters, and migrate one plane at a time, adding observability early to measure progress and catch regressions.

### [Migration from On-Prem Messaging System to The Cloud: What, How and Why](https://www.conf42.com/Cloud_Native_2026_Ran_Tao_data_analytics_insights)

By Ran Tao.

- Rehosting a broker on EC2 is fastest but keeps OS patching, broker maintenance and monitoring with your team; replatforming to Amazon MQ hands patching, TLS, KMS encryption and CloudWatch metrics to AWS.
- Single-node Amazon MQ brokers suit proof-of-concept work only; production should use cluster deployments that mirror messages across three availability zones so no data is lost.
- In RabbitMQ clients using Pika, always acknowledge consumed messages with basic ack and close channels and connections, or the broker wastes resources and drops inactive consumers.
- Refactoring to serverless means choosing the delivery model: Amazon SNS for publish-subscribe, Amazon SQS for point-to-point, and SQS FIFO queues only when strict ordering outweighs scale.
- SQS and SNS cap payloads at about 1 MB by default, but the AWS extended client libraries store bodies in S3 and pass a pointer, allowing messages up to 2 GB.

### [Database Evolution: Partitioning and Indexing for Cloud-Native Systems](https://www.conf42.com/Cloud_Native_2026_Purushotham_Jinka_ai_llm_optimization)

By Purushotham Jinka.

- Partitioning is no longer a one-time design choice: cloud-native databases monitor query patterns and rebalance partitions continuously without downtime as hotspots move.
- Combine partitioning strategies rather than picking one: range partitioning for time-based queries, hash partitioning for even distribution, and composite schemes for complex workloads.
- Indexing is evolving from static B-trees through adaptive partial, covering, multi-column and inverted indexes to learned indexes that replace trees with models.
- Indexes are not free: each one speeds reads but adds storage and write overhead, so treat indexing as an ongoing optimization driven by real query behavior.
- Adopt self-optimizing databases gradually: observe first, then enable advisory mode, then automate selectively with rollback safety, thresholds and a human-in-the-loop mode.

### [Design Systems for Scalable Cloud-Native Analytics Platforms](https://www.conf42.com/Cloud_Native_2026_Sonali_Priya_data_pipelines_processing)

By Sonali Priya.

- The classic three-layer design system of tokens, components and patterns ignores data volume, so tables built for a few hundred rows and charts built for a hundred points break at enterprise scale.
- Extend design tokens for analytics with sequential, diverging and categorical data-viz palettes, density modes and semantic tokens such as threshold exceeded, compiled from one source to CSS, iOS, Android and Figma.
- Provide data-aware components like virtualized tables, query builders and filter panels that handle pagination, streaming, loading, empty and error states, or teams will build their own.
- Encode aggregation, sampling and level-of-detail rules in visualization primitives such as scales, legends and tooltips, with colorblind-safe palettes built in.
- A semantic layer gives each metric like revenue one definition, units and thresholds, and governance assigns a named owner and semantic versioning to every metric and component.

### [Autonomous Delivery and Multi-Modal Fulfillment in Cloud Native Commerce](https://www.conf42.com/Cloud_Native_2026_Cijin_Lonappan_Kappani_devops_cicd_automation)

By Cijin Lonappan Kappani.

- Last-mile delivery is 40 to 50 percent of total logistics cost, driven by labor, urban congestion, workforce variability and low-emission zones.
- Sidewalk robots suit 1 to 5 mile trips with about 15 pound payloads, drones bypass congestion for roughly 5 pound items, and autonomous middle-mile trucks are the most mature, as Walmart and Gatik run driverless routes in Arkansas.
- In the Serve Robotics and Wing pilot in Dallas, robots carry packages to auto-loader stations where drones take over, which needs sub-minute handoff timing and a shared state across all agents.
- Autonomous fulfillment needs three layers: horizontally scalable cloud orchestration, edge coordination that keeps working with partial connectivity, and the physical fleet with onboard compute.
- Build regulation and weather into the platform: geofencing that enforces each jurisdiction's rules, automatic rerouting to ground modes when drones are grounded, and SLAs adjusted to live conditions.

### [Event-Driven Validation for Cloud-Native Resilience](https://www.conf42.com/Cloud_Native_2026_Mohiadeen_Ameer_ai_agents_automation)

By Mohiadeen Ameer.

- Manual, periodic validation cannot keep up with healthcare platforms spanning EHR, lab, pharmacy and billing systems linked over gRPC and HL7, so validation must be continuous and event-triggered.
- SupportPlus ingests deployment, configuration, latency and queue events and runs metadata-driven validation rules in parallel across services on Azure Kubernetes Service and serverless components.
- Match remediation to the failure type: retry logic and circuit breakers for one fault, a queue consumer restart for another, a service recycle for a third, rather than one generic action.
- Generating validation evidence as part of normal operation makes audit readiness continuous, and the event-driven approach delivered a 30% improvement in system availability.
- Adopt event-driven validation in stages: pilot on a few event streams, expand across services, add automated remediation and compliance checks, then keep extending.

### [Keep Calm and Run on AWS: Engineering Compliance Without Abandoning Your Stack](https://www.conf42.com/Cloud_Native_2026_Dmytro_Hlotenko_distributed_systems_resilience)

By Dmytro Hlotenko.

- Data residency is not data sovereignty: jurisdiction follows whoever operates the control plane and holds the admin keys, not where the hardware physically sits.
- DORA and NIS2 do not ban AWS, Azure or GCP; they demand risk assessments, concentration risk management, strong encryption and a documented exit strategy.
- AWS Outposts solves physical data residency but keeps control plane metadata and EBS snapshot backups in the parent region, so CLOUD Act exposure matches eu-central-1.
- Benchmark before migrating: with Locust and Playwright replaying real user flows, data center cores needed roughly twice the vCPUs on Outposts, and storage capped near 16,000 IOPS versus hundreds of thousands on a SAN.
- AWS European Sovereign Cloud, launched January 2026, keeps metadata, CloudTrail and IAM inside its own EU partition, covering most DORA and NIS2 needs without abandoning familiar AWS tooling.

### [Cloud-Native Data Lifecycle Governance for Trusted AI & BI](https://www.conf42.com/Cloud_Native_2026_Karthik_Ravva_ai_agents_reasoning)

By Karthik Ravva.

- When an outage-prediction model failed at a large utility, the root cause was ungoverned data rather than the algorithm; AI and BI are only as trustworthy as the data behind them.
- Treat ingestion as the first governance control point: enforce schema validation, encryption, provenance tracking and cataloging before data enters, or bad metadata scales faster.
- Define one clear owner per dataset across data stewards, data owners, domain owners and the platform team, and apply role-based access control to datasets and pipelines.
- Tier storage into hot, warm, cold and archive, applying strict RBAC and real-time monitoring to hot data and immutable cryptographic audit trails to archive data.
- Roll governance out in phases: ownership, metadata and classification taxonomy first, then secure ingestion, then AI classification, and finally automated retention and auditable deletion.

### [Designing Compliant Digital Onboarding: Cloud-Native Architectures for Trustworthy, Audit-Ready Financial Services](https://www.conf42.com/Cloud_Native_2026_Manasa_Uppula_data_streaming_realtime)

By Manasa Uppula.

- Regulators now ask what disclosure version a customer saw, when it was shown and what the system state was, so onboarding must prove what happened, not just store data.
- Treat consent as a compliance record rather than a stored boolean: emit versioned, timestamped consent events to an append-only log such as Apache Kafka backed by immutable storage.
- Identity assurance is progressive, from email to document upload to biometrics; carry the assurance level as JWT claims so every microservice enforces the same identity state.
- Interrupted flows such as a third-party KYC timeout are compliance risks: coordinate onboarding with saga workflows in AWS Step Functions or Temporal using compensating transactions.
- Audit exception paths with the same rigor as the success path, logging the failure cause and how it was resolved so partial onboarding never leaves legal ambiguity.

### [AI-Augmented Azure Ops: Copilot for Intelligent Cloud Resource Management](https://www.conf42.com/Cloud_Native_2026_Sampath_Rao_Madarapu_distributed_systems_scaling)

By Sampath Rao Madarapu.

- Diagnosing a single VM issue can mean traversing ten or more portal blades across Azure Monitor, Log Analytics and Resource Graph, with the engineer acting as the integration layer.
- Grounding is what makes Copilot in Azure useful: answers draw on Azure Resource Graph, Azure Monitor, Log Analytics and Resource Manager state rather than generic training data.
- A grounded assistant can pinpoint that a specific VM is hitting its uncached throughput limit because its disks are at their IOPS ceiling, instead of listing possible causes of high CPU.
- Copilot in Azure is read-first and respects Azure RBAC: it explains its data sources, cannot show data the user may not see, and leaves every change to a human operator.
- Adopt incrementally: establish telemetry baselines, start with triage and policy queries, build internal prompt playbooks, then expand to cost and capacity optimization with human review.

### [Beyond Dashboards: Deep-Dive Network Observability with eBPF](https://www.conf42.com/Cloud_Native_2026_Uudit_Misra_distributed_systems_reliability)

By Uudit Misra.

- Dashboards stay green during silent network policy drops, DNS timeouts while pods start, and traffic routed to wrong backends after label changes, because iptables drops packets without logs.
- iptables walks rules linearly, slows as policies grow, sees only IPs and ports rather than pod names, and is blind to layer 7 details such as HTTP paths and DNS queries.
- eBPF agents deployed as a DaemonSet hook into the kernel to produce per-flow records, DNS visibility and exact drop reasons without sidecars or application changes.
- On an EKS benchmark at about 500 QPS, Retina used 47% less memory per node with flat CPU, while Cilium spiked CPU 31% but resolved pod identity on both sides and added HTTP and gRPC visibility.
- Start with Retina via Helm and Prometheus, run hubble observe filtered on dropped verdicts during incidents, and add Cilium in CNI chaining mode alongside the AWS VPC CNI when you need identity and layer 7 data.

### [Cloud-Native Friendly Fraud Detection with Temporal Graph Attention and Transformers](https://www.conf42.com/Cloud_Native_2026_Gautham_Paspala_data_warehousing_analytics)

By Gautham Paspala.

- Friendly fraud is hard to stop at the point of sale because the purchase is legitimate and the fraud happens weeks later through a dispute; rule-based systems catch only 23 to 31% of cases.
- Model payments as a heterogeneous graph of cardholders, merchants, devices, IPs and addresses with timestamped edges, so slow patterns like shared devices or cross-merchant disputes surface.
- Combine temporal graph attention, which weights suspicious relationships, with a transformer over each cardholder's transaction sequence to learn dispute behavior without hand-written rules.
- The combined approach reached 67 to 78% detection versus 38 to 47% for traditional ML, and cut false positives by 35 to 45% compared with rule-based systems.
- Tune detection thresholds per merchant category and segment instead of one global threshold, and feed fraud reviewers' decisions back into training to keep reducing false positives.

### [Behavioral Analytics for Real-Time Fraud Prevention](https://www.conf42.com/Cloud_Native_2026_Sharath_Reddy_Polu_cloudarchitecture_backend_infra)

By Sharath Reddy Polu.

- Behavioral fraud detection raised detection rates from 45% to 87%, cut false alerts from 37% to 7% and response time from 95 seconds to eight seconds compared with static rule systems.
- Build behavioral signatures from four dimensions: navigation patterns, keystroke dynamics such as dwell and flight time, device fingerprints, and transaction sequences.
- Layer supervised models like random forest and gradient boosting with unsupervised clustering for anomalies and LSTMs or CNNs for sequences, and use SHAP to explain each decision to analysts.
- Add contextual intelligence such as impossible travel between New York and London within 30 minutes, unfamiliar IPs in high-risk regions and untrusted devices to improve precision.
- Score risk in real time with thresholds adapted per user profile, then block or trigger step-up authentication, so legitimate customers see less friction.

### [Security in Your Pocket: AI Risk Assessment for Cloud-Native SMBs](https://www.conf42.com/Cloud_Native_2026_Vaishali_Mahavratayajula_distributed_systems_performance)

By Vaishali Mahavratayajula.

- Small businesses run distributed cloud-native footprints of storefronts, APIs, SaaS tools, plugins and AI automations, yet enterprise security tools are too complex and consumer tools ignore business risk.
- Continuous asset discovery comes first because you cannot protect what you cannot see, including forgotten APIs, shadow AI tools and unmonitored cloud buckets.
- Correlate findings across assets: a publicly accessible API and an over-scoped token are each moderate risks, but together they form a far more severe attack path.
- Score risk by business impact such as revenue exposure, customer data trust, regulatory obligations and downtime, and explain it in plain language instead of CVE and CVSS jargon.
- Monitor continuously rather than scanning once, since permissions drift, new endpoints appear and SaaS connectors accumulate between assessments, while humans keep risk ownership.

### [Cloud MCP Servers Under Fire: Security Risks, Vulnerability Patterns, and Practical Defenses](https://www.conf42.com/Cloud_Native_2026_Aleksandr_Pinaev_security_vulnerabilities_compliance)

By Aleksandr Pinaev.

- An MCP server that advertises tools to an AI client becomes part of the trust boundary and often the execution layer, so it must be treated as privileged infrastructure.
- The riskiest MCP weaknesses are architectural: across the chain of user, model, agent, MCP client, server and downstream API, scopes and privileges can quietly widen at every step.
- MCP vulnerabilities fall into six classes: identity and access, trust boundary and delegation failures, tool and connector exposure, isolation failures, validation and execution flaws, and visibility gaps.
- Separate read paths from write paths, constrain tool scopes and allowed parameters, and require explicit confirmation gates for dangerous or irreversible operations.
- Operate MCP services with short-lived credentials, per-tool scoped authorization, action allow lists, and audit trails that cover both MCP calls and their downstream effects.

### [Azure Attacks Unpacked: Real-World Threats and Lessons Learned](https://www.conf42.com/Cloud_Native_2026_Aleksandra_Drobnjak_security_zerotrust_encryption)

By Aleksandra Drobnjak.

- Over 97 percent of identity attacks are still password spray or brute force, often through legacy authentication that bypasses MFA, so find legacy sign-ins in Entra ID logs and block them with conditional access.
- In device code phishing the victim enters the attacker's code on a real Microsoft sign-in page and completes MFA for the attacker's session; block the device code flow in conditional access where it is not needed.
- Stolen session tokens bypass passwords and MFA, so combine compliant-device conditional access, token protection that binds tokens to a device, and continuous access evaluation to revoke sessions when risk changes.
- Illicit consent grants give attacker apps persistent API access that survives password resets; restrict user consent, require admin approval for sensitive scopes and regularly audit OAuth app permissions.
- Workload identities cannot do MFA and often keep broad privileges with no owner or expiry, so inventory service principals, apply least privilege, rotate secrets and restrict who can use Azure Run Command.

### [Secure your cloud automation](https://www.conf42.com/Cloud_Native_2026_Leo_Visser_cloudarchitecture_infra_design)

By Leo Visser.

- Use managed identities for scripts running on VMs, Azure Automation runbooks and Azure Functions so automations authenticate without stored credentials.
- Store the last successful run timestamp in Azure Key Vault and query from that checkpoint, so a failed run does not silently skip an hour of data and scripts stay stateless.
- Send traces from PowerShell scripts to Application Insights with the Telemetry Helper module to get alerts, dashboards and run durations almost for free.
- Webhook URLs and Azure Function keys are secrets: keep them in Key Vault rather than in code, issue separate function keys per consumer, and rotate any that leak.
- Put Azure API Management in front of a Function App with a validate-JWT policy to require user or service principal authentication instead of a shared API key.

### [Post-Quantum Cryptography: Securing Multi-Cloud APIs Against Quantum Threats](https://www.conf42.com/Cloud_Native_2026_Rajasingh_Gandhi_Ramdas_distributed_systems_architecture)

By Rajasingh Gandhi Ramdas.

- Harvest-now-decrypt-later attacks make long-lived secrets such as health records and trade secrets vulnerable today, because RSA and elliptic curve cryptography fall to Shor's algorithm.
- A quantum-safe API gateway is not enough: east-west service traffic, cloud-to-on-prem VPNs and internal CAs with mTLS must also migrate or the trust model collapses.
- Prioritize migration on three dimensions: how long the data must stay confidential, API criticality by revenue and regulatory scope, and how feasible the migration is.
- Use hybrid TLS that derives session keys from both ECDH and ML-KEM (Kyber), so an attacker must break classical and post-quantum algorithms to succeed.
- Offset larger post-quantum keys and handshakes with session resumption, connection pooling and HTTP/2 or HTTP/3 multiplexing, and hide crypto libraries behind interfaces so algorithms become configuration.

### [Stablecoins as Cloud-Native Payment Infrastructure](https://www.conf42.com/Cloud_Native_2026_Murtuza_J_Merchant_stablecoins_payment)

By Murtuza J Merchant.

- A cross-border payment through correspondent banking takes two to five days and costs $20 to $40, while a USDC transfer on Polygon settles in under five seconds for a fraction of a cent.
- Polygon's move from Tendermint to CometBFT in Heimdall v2 cut finality to about five seconds, and the Rio upgrade added stateless validation with no reorgs, which payment rails require.
- El Salvador's Chivo Wallet failed for lack of load testing, a single identity dependency, no Lightning Network observability, volatility exposure and no offline fallback.
- Monitor reserves like SRE metrics: combine Chainlink Proof of Reserve feeds with The Graph subgraphs and page when verified reserves drop below 99.5% of circulating supply.
- Subscribe to settlement finality events over node WebSocket APIs instead of polling, and route low-value payments through MPC hot wallets and high-value ones through multisig cold storage.

### [Building a Production Computer Vision Verification System for Warehouse Receiving](https://www.conf42.com/Cloud_Native_2026_Anton_Solomonov_computer_vision_verification)

By Anton Solomonov.

- Frame an industrial AI project around the process, not the technology: the goal was to cut the chance of error exactly where receiving mismatches happen, not to implement AI.
- Images alone could not tell apart near-identical spare parts that differ by a thread type or a millimeter, so verification combined photos with the expected SKU, catalog attributes, specifications and past error records.
- Instead of a yes or no answer, the matcher returned a confidence level, the most likely part number, close alternatives and the features the operator should check.
- Human-in-the-loop thresholds confirmed high-confidence matches, asked for extra checks at medium confidence and sent low-confidence cases to an exception flow, which also produced new training examples.
- Keeping reference data, matching logic, workflow, exception handling and quality monitoring as separate components let the system scale with the catalog, and it cut receiving mismatches by 99 percent.

## Conf42 DevOps 2026 (2026-01-22)

### [Building Enterprise-ready CI/CD Pipelines using Agentic AI](https://www.conf42.com/DevOps_2026_Chinmay_Gaikwad_cicd_agentic_ai)

By Chinmay Gaikwad.

- About 80 percent of SDLC failures happen after code is written, and AI-generated code makes the delivery pipeline the bottleneck for testing, security and deployment.
- An enterprise-ready pipeline is scalable, secure and compliant: SAST and DAST at every stage, artifact provenance, rotated secrets, audit trails and mapping to HIPAA or SOC 2.
- Context engineering beats prompt engineering: AI with access to enterprise policies, templates and infrastructure builds compliant pipelines by design, not by user skill.
- For DevOps, a hybrid knowledge graph works best: extract services, users and incidents, enrich with owners and versions, link dependencies, and feed in unstructured docs via RAG.
- Treat AI as an extension of the user for RBAC, so it can never deploy where the user cannot, and tag everything it generates so audits can tell AI work apart.

### [From Demo to Deployment: Building, Evaluating, and Observing Multimodal Conversational Agents](https://www.conf42.com/DevOps_2026_Gobu_Natarajan_multimodal_agents_conversation)

By Gobu Natarajan.

- Field studies across 250 households showed about 30 percent better task completion with multiple modalities, and users shifted to multimodal commands within three weeks untaught.
- Split multimodal pipelines into ingestion, fusion, reasoning and action so each stage scales, fails and is observed independently; ingestion needs strict timestamp synchronization.
- Early fusion is fast but brittle, late fusion isolates faults but adds latency, and most production systems settle on hybrid fusion chosen by latency budget and cost.
- Evaluate beyond text with task success rate, grounding accuracy, modality agreement and temporal alignment, and use cross-modal tracing with correlation IDs in production.
- Plan for failure: fall back to a single modality like voice when fusion fails, attribute GPU cost per modality, and roll out gradually behind feature flags.

### [From Lift-and-Shift to Kubernetes: A Two-Phase DevOps Modernization](https://www.conf42.com/DevOps_2026_Harris_Baskaran_kubernetes_modernization_containers)

By Harris Baskaran.

- Decouple risk with two phases: lift and shift the VMware monolith to Compute Engine first to set a performance baseline, then containerize on GKE and migrate the database.
- Phase one relied on network-level dependency mapping, a mirrored parallel environment, continuous Oracle replication and DNS plus load balancer cutover that took only minutes.
- Moving from Oracle to Cloud SQL for PostgreSQL meant rewriting PL/SQL, handling time zones and character sets, change data capture and repeated load tests on Terraform-cloned stacks.
- In GKE, default-deny network policies micro-segment over 200 pod-to-pod paths, and Workload Identity replaces long-lived service account keys with short-lived rotated tokens.
- In hindsight, start schema simplification and distributed tracing before the lift and shift, and run regular wheel of misfortune DR drills to validate RTO and RPO.

### [AI Subscription Platforms in DevOps: Transforming Delivery Models & Operations](https://www.conf42.com/DevOps_2026_Chandan_Kumar_subscriptions_platforms_operations)

By Chandan Kumar.

- An AI subscription platform rests on four foundations: data pipelines, scalable cloud infrastructure, model management with versioning and rollback, and service metering for billing.
- MLOps extends CI to data and model artifacts, adds fairness checks and edge-case testing, and relies on canary rollouts with automated rollback for safe model releases.
- Monitor for data drift, where inputs change, and concept drift, where real-world relationships change, with proactive alerts to keep model quality stable.
- Privacy techniques like differential privacy, federated learning and adversarial defenses protect AI platforms, while machine unlearning is an emerging compliance need under GDPR and CCPA.
- Continuous learning pipelines must balance retraining cost against freshness and structure human feedback loops so they do not reinforce bias.

### [AI Driven Vectorized Motor Health Monitoring for Reliable Industrial Operations](https://www.conf42.com/DevOps_2026_Avinash_Sista_maintenance_industrial_ai)

By Avinash Sista.

- Motor fault prediction has relied on threshold alarms and expert intuition in silos; a multi-layer model stitches design, input current and output reactions into one AI view.
- Layer one, design signature analysis, digitizes the expected behavior from the specs and circle diagram: torque, RPM, 50 or 60 Hz supply, pole count and thermal profile.
- Current signature analysis runs an FFT on supply current; the sidebands around harmonics, usually dismissed as noise, change in amplitude and width as a motor degrades.
- Aging signature analysis vectorizes temperature, vibration, sound and current data against a baseline to flag bearing wear, winding losses and insulation decay before failure.
- Storing unstructured sensor data, photos and videos in a document database feeds a continuous learning loop that makes early fault detection more accurate over time.

### [Human–AI Collaboration for Reliable Embedded Automotive Control Systems](https://www.conf42.com/DevOps_2026_Alagar_Raja_Govindasa_human_automotive_control)

By Alagar Raja Govindasa.

- Rule-based driver assistance handles predictable scenarios but lacks the situational awareness and driver state context needed for dynamic real-world conditions.
- Fusing camera, radar and lidar outperforms any single sensor: cameras classify lanes and objects, radar works in all weather, lidar maps 3D obstacles.
- Driver state monitoring from gaze and physiological signals reaches about 90 percent accuracy in detecting fatigue, distraction and readiness to take over.
- Dynamic authority allocation shifts control between driver and AI based on context and readiness, using visual, audio and haptic cues to smooth takeovers.
- Safety-critical DevOps relies on continuous validation pipelines, fleet-wide telemetry with anomaly detection, and gradual rollouts driven by driver feedback.

### [AI-Powered Reliability: Stop Fighting Fires, Start Preventing Them](https://www.conf42.com/DevOps_2026_Aravind_Sekar_reliability_prevention_ai)

By Aravind Sekar.

- Threshold-based monitors break down at scale: a regional outage can trigger thousands of alerts at once, an alert storm that hides what the on-call engineer should fix first.
- ML-based reliability builds on anomaly detection, seasonal awareness of events like holidays or the Super Bowl, cross-signal correlation of metrics, logs and traces, and causal reasoning.
- Predictive just-in-time scaling avoids both slow reactive scale-ups and idle over-provisioning, with figures of 92 percent SLO adherence and 35 percent lower cost.
- Grouping related alerts into a single incident, as with PagerDuty's alert grouping, cut pager noise and alert fatigue by about 60 percent.
- Adopt AIOps in phases: emit the right telemetry first, then correlate and map dependencies, then let AI recommend generic mitigations like rollbacks before letting it execute them.

### [Security and Accessibility can be friends!](https://www.conf42.com/DevOps_2026_Gian_Wild_accessibility_security_inclusion)

By Gian Wild.

- PDFs are not a secure format: they are easy to doctor, while an HTML page in a CMS can prove its content never changed, as a 2018 City of Sydney dispute showed.
- Every CAPTCHA, including Google reCAPTCHA, is inaccessible to some users; screen readers often look like bots and audio CAPTCHAs are distorted and play only once.
- WCAG 2.2 criterion 3.3.8 Accessible Authentication bans cognitive function tests like remembering a password or solving puzzles unless an alternative or assistance exists.
- Better bot protection includes multifactor authentication, simple human questions, honeypot fields hidden from everyone, server-side spam filters and form timestamps.
- Accessible forms let users extend or turn off time limits, describe errors in text with correction suggestions, and confirm legal or financial submissions before finalizing.

### [Building Security Into Your DevOps Pipeline: How NGFWs Protect AI Workloads Without Slowing You Down](https://www.conf42.com/DevOps_2026_Gurdeep_Gill_firewalls_ai_protection)

By Gurdeep Gill.

- AI shifts the attack surface from static code to runtime behavior: unstructured inputs hide prompt injection, outputs are non-deterministic and the model itself is valuable IP.
- Next generation firewalls add layer 7 API awareness, payload inspection, selective TLS decryption, anomaly detection and workload identity on top of IP and port rules.
- Anchor firewall policy on service identity from mTLS, OAuth tokens or cloud IAM roles, and manage it as code in Git with CI checks for conflicts, broad egress and drift.
- Counter model extraction with graduated enforcement, detect, throttle, challenge, then block, and keep LLM services from reaching secret stores or metadata endpoints.
- Roll out in phases: four to eight weeks of out-of-band monitoring to build baselines, then policy as code with selective inline enforcement, then AI-specific detections and PQC pilots.

### [Shift Left, Shield Right: A DevSecOps Playbook for AI-Era CI/CD Pipelines](https://www.conf42.com/DevOps_2026_Bhaskar_Sawant_security_automation_pipelines)

By Bhaskar Sawant.

- AI coding assistants bring new pipeline risks: prompt injection via comments, training data poisoning, dependency confusion through typosquatted package names, and obfuscated code.
- SBOMs show what is inside every build and SLSA build provenance with signed attestations shows who built it, when and how, so production runs exactly what was built.
- Policy as code keeps security rules versioned and tested, then enforces them consistently at commit, build, deploy and run time.
- Harden build systems with ephemeral containers recreated per job, least-privilege time-limited tokens, network segmentation and artifact signing with Cosign or Sigstore.
- Measurable goals: detect issues in under two minutes, keep near 100 percent artifact signature coverage, and watch for unsigned commits or mismatched checksums.

### [The Multi‑Workload Challenge: Predictable Failover Across the Stack](https://www.conf42.com/DevOps_2026_Akshay_Pratinav_failover_resilience_workloads)

By Akshay Pratinav.

- A system only recovers as fast as its slowest workload, so APIs, async workers, databases and routing must fail over together as one coordinated full-stack event.
- Replace imperative runbooks with declarative intent: services declare capacity, dependencies, data needs and criticality, and the platform owns the failover mechanics.
- Pre-scaling the standby region from live primary traffic removes cold capacity, so failover becomes a traffic move rather than an infrastructure scramble.
- Intuit's DR plan runs as ordered stages, pre-scale pods, promote the database, dial traffic, reset HPA, driven by a state machine, Kafka agents and semaphore locks.
- Treat failover as a reversible workflow with health gates and drift detection, avoid DR-only configs, and run regular game days so the first failover is never a real outage.

### [AI-Driven Threat Screening for 5G UPF with Automated Risk Mitigation](https://www.conf42.com/DevOps_2026_Binu_Govindan_network_screening_mitigation)

By Binu Govindan.

- 5G networks face protocol gaps in signaling and data planes, a wider attack surface from cloud-native Kubernetes deployments, and network slice misconfigurations.
- Instead of signature matching, each UPF session gets an AI risk score from five factors: behavior, geographic context, time patterns, traffic volume and historical attack intelligence.
- A tiered mitigation pipeline escalates automatically from enhanced monitoring to traffic shaping and QoS changes, then session isolation, then termination.
- Automated first responses before analyst review cut alert fatigue and speed incident response, while the model keeps learning from new attacks.
- Roll out gradually: observe for a few weeks to establish a baseline, define policies from telemetry like Prometheus and OpenTelemetry, then hand over to automation.

### [From Zero to a DevSecOps Hero: Extending Microsoft Sentinel](https://www.conf42.com/DevOps_2026_Gareth_Emslie_sentinel_security_automation)

By Gareth Emslie.

- Publicly reported data breaches hit 3,205 in 2023, a 78 percent jump, and 74 percent of breaches involve the human element such as phishing and pretexting.
- Microsoft Sentinel offers three connector options: Logic Apps, Azure Functions, and the Codeless Connector Framework, which is recommended because Microsoft hosts it with no customer resources.
- Data collection rules normalize raw JSON at ingest time with KQL transformations, while ASIM parsers normalize data at query time into a consistent schema across sources.
- Scheduled analytics rules turn KQL queries into alerts and incidents, for example 10 failed logins within five minutes, grouped by MITRE ATT&CK tactics and entity mapping.
- A Sentinel solution in Microsoft's GitHub repo needs a DCR, polling config, table schema and connector definition, packaged with the PowerShell script and side-loaded via ARM template for testing.

## Conf42 Cloud Native 2025 (2025-03-06)

### [Managing Databases in the Cloud is BROKEN!](https://www.conf42.com/Cloud_Native_2025_Matan_Nataf_rapydo_databases_broken)

By Matan Nataf.

- In cloud-native, multi-tenant stacks the database is the one layer that does not autoscale, so noisy neighbors and CPU spikes push teams into doubling RDS instance sizes.
- Developers write the queries that hit the database while CloudOps owns its uptime, cost and performance, which leaves SRE teams reacting instead of preventing.
- Managing a fleet starts with a bird's-eye view: rank instances by average query time, locks and CPU, then drill down to the single query or update causing the stress.
- Rule-based automation can block, throttle or schedule heavy query patterns such as SELECT SQL_CALC_FOUND_ROWS, and cache repeated queries with table-based invalidation.
- Using Rapydo rules, one customer dropped its RDS CPU baseline from 60-100% to 20-30% and then shrank instances by 75% while staying under 50% CPU.

### [Cloud Testing Without the Wait: Transforming the Kubernetes development experience](https://www.conf42.com/Cloud_Native_2025_Anita_Ihuman_kubernetes_development_testing)

By Anita Ihuman.

- Testing cloud-native apps only at the end of the pipeline means production-only bugs surface late and force slow build-push-test cycles that can cost hours or days.
- Mocks encode assumptions rather than real production state, cannot reproduce real databases, environment variables and resources, and add their own maintenance burden.
- Shifting cloud testing left lets developers validate code against a real cluster while still coding, and a shared development environment avoids paying for one cloud environment per developer.
- mirrord runs a layer in the local process and a temporary agent pod in the target pod's network namespace, giving local code the cluster's network, files and environment variables.
- mirrord mirrors traffic by default or can steal it, works from VS Code, IntelliJ or the CLI without root access, and its agent removes itself when the debugging session ends.

### [10x Scalability & 99.99% Uptime: Kubernetes for Industrial Ecosystems](https://www.conf42.com/Cloud_Native_2025_Gayathri_Jeganmohan_kubernetes_uptime_reliability)

By Gayathri Jeganmohan.

- Monolithic industrial IoT systems couple the device, ingestion, logic and UI layers, so one failure takes down everything and every change needs downtime.
- Kubernetes suits industrial IoT through autoscaling, self-healing, multi-node failover, RBAC with network policies, and built-in Prometheus and Grafana observability.
- Lightweight distributions such as K3s and MicroK8s run on low-power industrial gateways, letting one model span edge, on-prem and multiple clouds.
- Moving from a monolith to Kubernetes microservices brings about 40% faster deployments, 30% lower cost and 3x better fault isolation through namespace and pod isolation.
- Azure IoT Operations, enabled by Azure Arc, pairs Kubernetes with an edge MQTT broker and data flows that feed cloud pipelines, with GitOps for rolling updates.

### [Streamline your Cloud Native Application Deployment using AWS SAM](https://www.conf42.com/Cloud_Native_2025_Urmila_Raju_deployment_automation_scalability)

By Urmila Raju.

- AWS SAM is built on CloudFormation, so new AWS features reach it immediately, while platform-agnostic tools like Terraform or the Serverless Framework can lag behind.
- A few lines of SAM template with built-in policy templates create a Lambda function, API Gateway, DynamoDB table and a least-privilege IAM role, instead of writing every CloudFormation resource by hand.
- sam local generate-event and sam local invoke run Lambda in a local Docker container with simulated API Gateway events, so code is tested before any deployment.
- Export an existing REST API from the API Gateway console as OpenAPI YAML with extensions and reference it in the SAM template, parameterizing credentials and the Lambda URI instead of hard-coding them.
- sam sync pushes code and Step Functions changes to a dev environment without a full deployment, while sam pipeline bootstrap sets up roles, buckets and a GitHub Actions workflow for staging and production.

### [Optimizing Backend API Performance](https://www.conf42.com/Cloud_Native_2025_Garima_Agarwal_backend_api_performance)

By Garima Agarwal.

- Paginate large result sets with offset, cursor or page-based pagination, for example with Spring Boot's Pageable, so each request fetches only a small chunk.
- Switch to asynchronous logging, such as Logback's AsyncAppender, so disk writes no longer block the request thread.
- Cache frequently read data with Spring's @Cacheable annotation to cut repeated database hits and response times.
- Compress responses with GZIP or Brotli, weighing the CPU cost against the bandwidth saved, especially for small payloads.
- Reuse database connections through a pool such as HikariCP, tune the pool size to traffic, and monitor APIs with Prometheus and Grafana.

### [Distributed Caching & Queueing in the Cloud](https://www.conf42.com/Cloud_Native_2025_Wisdom_Matthew_distributed_caching_queueing)

By Wisdom Matthew.

- In the cache-aside pattern the server checks the cache first and, on a miss, reads the database and writes the result back, so frequent reads are served from memory instead of disk.
- Sharding splits cache keys across nodes, for example by key range, so adding nodes adds memory: three 5 GB nodes give 15 GB of cache.
- Replication with a primary node for writes and geo-distributed secondaries for reads gives fault tolerance and lower latency by routing users to the nearest cache node.
- Prefer the sharding and replication built into the caching system, such as Redis Cluster, or managed services like Amazon ElastiCache and Google Cloud Memorystore, over building it in application code.
- Message queues decouple slow work like PDF receipts and emails from the user request, and partitioned brokers such as Apache Kafka scale by adding partitions as load grows.

### [Chaos Engineering Community Tales and Future](https://www.conf42.com/Cloud_Native_2025_Prithvi_Raj_community_tales_future)

By Prithvi Raj.

- Chaos engineering moved from Chaos Monkey terminating instances through open source tools like LitmusChaos, Chaos Mesh and Chaos Toolkit to enterprise offerings such as AWS FIS and Azure Chaos Studio.
- Modern chaos practice needs team collaboration, ready-made experiment libraries, runs in CI/CD and staging with a controlled blast radius, and links to monitoring and incident management.
- LitmusChaos grew to a CNCF incubating project with almost 5,000 GitHub stars and over 500 enterprises running it, with Slack as the first line of community support.
- Splitting meetings into community, contributor and maintainer calls, adding an APAC slot, and tracking Slack response and close times helped the community scale.
- Many chaos projects now need contributors, with Chaos Mesh at about 100 commits in a year, so end users should give engineers, content or case studies back to the projects.

### [DevOps Meets AI: Automating Cloud-Native Infrastructure with Intelligent Tools](https://www.conf42.com/Cloud_Native_2025_Lakshmi_Supriya_Namana_devops_automation_efficiency)

By Lakshmi Supriya Namana.

- AI addresses the limits of traditional DevOps, such as manual overload and growing system complexity, by predicting failures before they cause downtime.
- Core AI capabilities for cloud-native infrastructure are predictive analytics, self-healing systems, smart autoscaling and proactive security and compliance.
- Netflix, Google, AWS and GitHub already apply AI to streaming performance, threat detection, infrastructure management and AI-assisted coding.
- Adopting AI in DevOps depends on high-quality data, careful pipeline integration, security and privacy controls, and closing the AI and DevOps skill gap.

### [Beyond Pre-training: Scaling Cloud-Native LLMs with Contextual Data for Real-Time AI](https://www.conf42.com/Cloud_Native_2025_Ankit_Awasthi_llm_data_performance)

By Ankit Awasthi.

- LLMs trained on static data go stale, hallucinate and cannot personalize, and RAG with a generic knowledge base still misses the individual customer's context.
- A customer data platform unifies events from web, mobile, chat and point-of-sale systems through identity resolution into one real-time profile per customer that AI apps can draw on.
- Stuffing the entire customer profile into every prompt inflates cost and latency, while hand-picking fixed traits misses useful data other teams have recorded.
- The recommended approach scores semantic similarity between the prompt and profile fields at runtime and injects only the relevant traits and events.
- A CDP acts as long-term memory for LLMs, similar to ChatGPT's memory feature but spanning every digital touchpoint, and adds governance for sensitive data.

### [Transforming Insurance Through AI: Advanced Applications, Data-Driven Insights, and Technical Challenges](https://www.conf42.com/Cloud_Native_2025_Bhaskara_Beeraka_insurance_innovation_insights)

By Bhaskara Beeraka.

- AI underwriting with neural networks and gradient boosting over medical records, credit histories and IoT data cut processing time by 70%, turning policy issuance from weeks into hours.
- Predictive claims analytics reduced average settlement from 30 days to 4.5 days, and computer vision cut damage assessment from 48 hours to 2.4 hours.
- Fraud detection that combines feature engineering with ensemble learning analyzes about 125,000 transactions per second while keeping false positives near 0.05%.
- Legacy data silos and poor data quality limit AI, so integrate old systems through APIs, microservices and middleware, and use Spark and Kafka for distributed processing.
- Explainable AI frameworks that produce step-by-step reasoning and audit trails support regulatory compliance and reduced customer disputes by 85%.

### [Leveraging AI-Driven Innovation for Enhanced Food Delivery Operations](https://www.conf42.com/Cloud_Native_2025_Praveen_Payili_food_delivery_operations)

By Praveen Payili.

- SafeChat+ uses NLP to flag inappropriate messages with 94.3 percent accuracy, processing 1,400 messages per minute under 50 ms latency across five languages.
- AI moderation cut communication disputes by 63 percent and responded to incidents 82 percent faster than human moderation alone.
- The ML infrastructure processes 15 petabytes of real-time data daily, with AI suggestions lifting orders by 28 percent and dynamic routing cutting delivery time by 18 percent.
- Running about 800 A/B tests a month against more than 200 tracked metrics drives algorithm tuning and early issue detection.
- A hybrid human-AI handoff design keeps 94.8 percent of context across roughly 72,000 daily transitions while holding 99.95 percent uptime at peak.

### [Cloud-Native ML Infrastructure: Building Resilient Apache Spark Clusters on Kubernetes for AI Workloads](https://www.conf42.com/Cloud_Native_2025_Anant_Kumar_apache_spark_clusters)

By Anant Kumar.

- On Kubernetes, the Spark driver and executors run as pods; resource requests, limits, namespace quotas, node affinity and taints keep GPU jobs on the right nodes and stop one app hogging the cluster.
- The Spark Operator, installed with a Helm chart, manages Spark applications declaratively through custom resource definitions.
- Prefer horizontal scaling with general-purpose instances, trigger autoscaling on CPU, memory or app metrics, and use spot instances only for non-critical Spark workloads.
- Speed up Spark with data partitioning, an external shuffle service, caching, predicate pushdown, broadcast joins and the Catalyst optimizer.
- Spark SQL with Hive Metastore and Apache Iceberg on S3 gives a terabyte-scale data lake with schema evolution and time travel for compliance.

### [Harnessing Cloud-Native AI for Real-Time Surveillance of Antibiotic Resistance: Insights from a Phase 3 UTI Treatment Trial](https://www.conf42.com/Cloud_Native_2025_Karthik_Akinapelli_intelligence_computation_monitoring)

By Karthik Akinapelli.

- The double-blind Phase 3 trial compared oral sulopenem with ciprofloxacin in 1,671 women with uncomplicated UTIs across 142 sites in 4 countries.
- In ciprofloxacin non-susceptible infections, sulopenem reached a 62.6% success rate versus 26.6% for ciprofloxacin, and about 27% of pathogens were ciprofloxacin resistant.
- Resistance surveillance found 32% of isolates resistant to trimethoprim-sulfamethoxazole and 18% to nitrofurantoin, and 41% of ciprofloxacin-susceptible isolates became resistant after treatment.
- Overall, sulopenem was non-inferior to ciprofloxacin with a 65.6% versus 67.9% clinical cure rate, and mild diarrhea was the only notable side effect.
- Asymptomatic bacteriuria after treatment showed no difference between groups, suggesting routine follow-up cultures in symptom-free patients add little.

### [Cloud-Native AI in Entertainment: Revolutionizing the Music Industry with Data Science](https://www.conf42.com/Cloud_Native_2025_Maksim_Kariagin_technology_media_analysis)

By Maksim Kariagin.

- The hard part in music data is making sense of it: trillions of streaming data points from DSPs, Chartmetric, Sodatone and audio features extracted with Librosa.
- Because each streaming service keeps its own data and listeners cannot be tracked across platforms, uplift modeling and stream forecasting are the most useful AI tools.
- Uplift modeling compares predicted engagement for users who saw an ad and those who did not, and cut the cost of a library add by 30% on TikTok and Spotify campaigns.
- A three-month stream forecasting model with about 700 features improved accuracy by 60%, and partial dependence plots revealed spending plateaus that saved 27% of marketing costs.
- A Streamlit front end calling a FastAPI backend that scores the model in real time put forecasting directly in the hands of business users.

### [From Manual to Magical: How Rule-Based AI is Transforming Dental Insurance Claims](https://www.conf42.com/Cloud_Native_2025_Pravesh_Nikhare_insurance_rules_processing)

By Pravesh Nikhare.

- Rule-based AI encodes policy terms, regulations and clinical guidelines in machine-readable form, so claims are evaluated consistently without manual review.
- Automation can process about 85 percent of standard dental claims with no human touch, cutting cycles from 5 to 7 days to about 48 hours.
- Cross-referencing claims against historical patterns flags fraud within seconds, reducing fraudulent payouts by up to 45 percent.
- Integrate with legacy systems in phases: audit the infrastructure first, pilot on non-critical systems, and plan data migration with mapping, validation rules and rollback.
- Computer vision on dental X-rays and blockchain claim ledgers are the next additions, with image verification promising up to 75 percent faster processing.

### [Cloud-Native AI in Procurement: Automating Sourcing, Reducing Costs, and Enhancing Supply Chain Resilience](https://www.conf42.com/Cloud_Native_2025_Parameswara_Rao_Tatini_procurement_automation_resilience)

By Parameswara Rao Tatini.

- AI automation of purchase orders and supplier evaluations can cut procurement processing times by 37%, and spend analytics can reduce procurement costs by 15 to 20%.
- AI-based supplier selection improved accuracy by 42%, and automated contract review that flags risky clauses cut contract processing time by 60%.
- Demand forecasting models that combine sales trends, supplier performance and external factors raised forecast accuracy from 70% to 95%.
- Data security concerns block 78% of organizations and 65% struggle with legacy ERP integration, so use middleware and a phased rollout instead of a big-bang launch.
- AI early warning systems detect supply chain risks with 85% accuracy, and sustainability-aware supplier selection lowered carbon emissions by 28%.

### [AI-Powered Predictive Analytics for Multi-Cloud Management](https://www.conf42.com/Cloud_Native_2025_Veda_Swaroop_Meduri_predictive_analytics_management)

By Veda Swaroop Meduri.

- AI-based dynamic scaling predicts resource demand from historical patterns and real-time metrics, adding capacity for traffic spikes and cutting cost by 30 to 40 percent in low-utilization periods.
- Automated provisioning removes configuration errors and cuts deployment time by around 80 percent compared with manual setup.
- Machine learning models that watch resource consumption can find unused assets and recommend better instance types and pricing options.
- Anomaly detection and automated remediation catch deviations from normal behavior early and resolve issues before they grow into outages.
- Start AI-driven cloud management with an audit of resource utilization and performance metrics, then benchmark solutions and roll out in phases, prioritizing quick wins.

### [Machine Learning Meets Kubernetes: Orchestrating AI at Scale: Orchestrating AI at Scale](https://www.conf42.com/Cloud_Native_2025_Prashanth_Lakshmi_Narayana_Chaitanya_Josyula_machine_orchestration_operations)

By Prashanth Lakshmi Narayana Chaitanya Josyula.

- Kubernetes helps ML workloads through four things: scalability, resource management, portability across clouds and on-premise, and automation.
- Use node selectors, taints and tolerations to send only workloads that truly need GPUs, such as billion-parameter deep learning, to GPU nodes.
- Resource quotas per namespace let teams like finance and sales submit ML jobs without consuming each other's CPU and GPU.
- Persistent volumes, persistent volume claims and storage classes let long training jobs checkpoint intermediate models and parameters.
- Kubeflow bundles training operators for frameworks like TensorFlow, KServe for model serving, Python-defined pipelines and Katib for AutoML, while KEDA and Knative add event-driven and serverless scaling.

### [Navigating the World of API Gateways: A Comparative Analysis of Open Source Solutions](https://www.conf42.com/Cloud_Native_2025_Roman_Rastiehaiev_api_gateways_comparison)

By Roman Rastiehaiev.

- An API gateway is a reverse proxy that centralizes routing, authentication such as OAuth2, JWT and mTLS, caching, traffic splitting for canary releases, and observability.
- Apache APISIX ranks fastest because LuaJIT runs its plugins faster, while Kong is slower due to OpenResty without JIT and Postgres persistence, partly offset by DB-less mode.
- KrakenD is stateless and written in Go, ideal for API aggregation, but its open source version lacks WebSocket and gRPC support and hot reload is not recommended in production.
- Tyk offers native GraphQL and Redis-backed rate limiting but uses the less permissive MPL license, while Gloo Edge builds on Envoy for Kubernetes-heavy deployments.
- The Kubernetes Gateway API is replacing ingress controllers, with Gloo Edge and the Kong ingress controller among early adopters.

### [Your API needs to operate on the worldwide edge](https://www.conf42.com/Cloud_Native_2025_Adrian_Machado_api_network_distribution)

By Adrian Machado.

- Edge runtimes such as Cloudflare Workers run lightweight V8 functions at CDN points of presence with near-zero cold starts, but support only JavaScript or WebAssembly and limit bundle size and Node.js libraries.
- Edge compute far from a central database can be slower than a co-located service and can exhaust connections; a database proxy, regional replicas or edge data stores like D1 mitigate this.
- Run compute-heavy API work at an edge gateway: authentication, request validation with libraries like Ajv or Zod, bot filtering, rate limiting and caching, while core services stay near the data.
- An edge ATM locator first took 1 to 2 seconds because the D1 query needed only 0.24 ms but the database sat far away, so network latency dominated.
- Caching results at the edge keyed on truncated latitude and longitude cut repeat responses to roughly 25 to 40 ms, faster than the original API's 89 ms.

### [Netrunner's Guide to AWS SES: Hacking Communication Barriers](https://www.conf42.com/Cloud_Native_2025_Dmytro_Hlotenko_aws_communications_integration)

By Dmytro Hlotenko.

- Verify a whole domain rather than single addresses in Amazon SES, and finish DNS validation within 72 hours before the DKIM keys expire.
- Use Easy DKIM, a custom MAIL FROM subdomain, SPF and DMARC together, and keep the SES setup on a separate subdomain so it never affects the main corporate domain.
- The SES send rate counts recipients per second, not messages, so calling the SendEmail API directly without rate limiting eventually leads to throttling and lost emails.
- For high volume, queue emails in SQS with a dead letter queue and let an EventBridge and Step Functions heartbeat adjust Lambda concurrency every second to fill the rate limit safely.
- Track every message ID and route SES events through SNS and Lambda into CloudWatch, DynamoDB and QuickSight so bounces and complaints become actionable reports.

### [Life of a packet in Amazon EKS](https://www.conf42.com/Cloud_Native_2025_Dumlu_Timuralp_networking_performance_optimization)

By Dumlu Timuralp.

- The Amazon VPC CNI gives each pod a VPC IP as a secondary address on a node ENI, with a /32 address and a static ARP entry pointing to the veth in the root namespace.
- Traffic from a pod on a secondary ENI always goes through the VPC router as default gateway, even when the destination pod sits in the same subnet.
- With ClusterIP, NodePort and LoadBalancer services, kube-proxy iptables rules may send traffic to a remote pod even when a local one exists, adding NAT hops and possible cross-AZ charges.
- Setting externalTrafficPolicy to Local makes the NLB health check skip nodes without local pods and preserves the client IP by removing the source NAT.
- The AWS Load Balancer Controller with target type IP registers pods directly in NLB or ALB target groups, bypassing NodePort and iptables, but watch the ELB target quotas.

### [Ultra-Budget AWS: Running Scalable Apps for Pennies](https://www.conf42.com/Cloud_Native_2025_Maksymilian_Kalek_aws_cost_efficiency)

By Maksymilian Kalek.

- Host the React front end in S3 behind CloudFront for free HTTPS and global caching, with Cognito handling sign-in and sessions.
- Deploy everything with GitHub Actions and AWS CDK instead of all-in-one services like Amplify, keeping the stack modular and avoiding lock-in to a single service.
- Run the backend as one Lambda behind an API Gateway proxy and use AWS Lambda Powertools for routing, logging, tracing and validation instead of if-else chains or Flask wrappers.
- Prefer pay-per-request DynamoDB when the data fits, and self-host PostgreSQL on a small EC2 instance for a few dollars a month instead of an always-on RDS instance.
- The resulting MVP architecture ran for about three dollars a month, trading lower cost for owning database maintenance and backups.

### [Cloud-Native Analytics: Transforming Big Data into Real-Time Product Insights](https://www.conf42.com/Cloud_Native_2025_Nimit_Bhardwaj_big_data_analytics_realtime_insights)

By Nimit Bhardwaj.

- Traditional batch analytics bases decisions on historical data, so with about 328 million terabytes generated daily the gap to real-time insight costs opportunities.
- A real-time analytics stack combines event streaming with Kafka or AWS Kinesis, serverless compute, a data lake or warehouse, and AI and ML for predictions.
- Uber streams millions of ride requests through Kafka, processes them in real time with Flink, and uses Databricks for deeper analysis to drive dynamic pricing and driver allocation.
- Modernize step by step: map data sources, add streaming ingestion, store in a scalable data lake, process with serverless and AI, and surface results in live dashboards and alerts.
- Watch for pipeline latency, runaway cost from inefficient real-time architecture, and security and compliance in regulated industries.

### [Breaking Data Silos: How Lakehouse Architectures Are Transforming Exabyte-Scale Enterprise Data Management](https://www.conf42.com/Cloud_Native_2025_Siddhartha_Parimi_data_silos_unification)

By Siddhartha Parimi.

- A data lakehouse combines four layers: open-format storage such as Apache Iceberg or Delta Lake, a metadata layer for schema evolution and cataloging, Apache Spark and SQL engines for processing, and role-based governance.
- Lakehouses bring ACID transactions to data lakes, so an e-commerce system processing thousands of orders per second never loses or duplicates an order after a failure.
- Schema changes should follow plan, implement, validate and monitor steps, letting new data sources be added without downtime or broken queries.
- Processing data in place instead of through separate ETL pipelines cut one healthcare company's patient data processing time from 24 hours to 30 minutes.
- Tiered storage and less data duplication can reduce storage and compute costs by around 30 percent, with indexing and caching giving much faster queries.

### [Enhancing Business Resilience with Azure Site Recovery: A Data-Driven Approach to Cloud-Based Disaster Recovery](https://www.conf42.com/Cloud_Native_2025_Somaning_Turwale_resilience_disaster_mitigation)

By Somaning Turwale.

- Azure Site Recovery replicates Azure VMs with no extra infrastructure, while VMware and physical servers need an on-premises appliance and a mobility agent, and Hyper-V uses the ASR Provider.
- Real-time block replication, delta sync and VSS-integrated snapshots keep applications like SQL and SAP consistent, with RPOs near 30 seconds and RTOs around 15 minutes.
- Pay-as-you-go pricing and dropping a secondary data center can cut disaster recovery costs by 40 to 60 percent.
- A disaster recovery plan needs workload assessment, bandwidth and latency checks, step-by-step recovery runbooks and regular planned, unplanned and test failover drills.

### [Cloud-Native Data Integration: Architecting Scalable, Secure, and AI-Driven Solutions](https://www.conf42.com/Cloud_Native_2025_Srujan_Reddy_Anugu_data_security_architecture)

By Srujan Reddy Anugu.

- Data integration moved from on-premises ETL like SAP Data Services and Informatica, through hybrid setups, to cloud-native services such as AWS Glue, Google Cloud Dataflow, SAP Datasphere and SAP BTP Integration Suite.
- AWS, Microsoft Azure and Google Cloud together hold almost 80 percent of the cloud integration market, with AWS leading at about 34 percent.
- Automated testing, standardized workflows and automated rollback in cloud-native pipelines cut deployment failures by about 72 percent and support near-continuous delivery.
- Schema matching and mapping techniques break down data silos and cut manual integration work, while multi-layer security frameworks reduce incidents with only milliseconds of added access time.
- Automated data validation and metadata management make data discovery faster and lineage tracking more accurate, which also shortens compliance audits.

### [Optimizing Product Management with Multi-Tenancy Architecture: Strategies and Insights](https://www.conf42.com/Cloud_Native_2025_Waqas_Khan_multitenancy_optimization_strategy)

By Waqas Khan.

- In a multi-tenant architecture all customers share one code base and scaled infrastructure while each tenant gets its own isolated data store, so onboarding no longer means spinning up a new instance.
- With one shared instance, a bug is fixed once and rolled out to every tenant, which cut one company's bug fix time from about five hours to under three.
- Moving from single-tenant to multi-tenant setup cut one company's new tenant setup time from 232 hours to 106 hours.
- Per-tenant customization such as white-labeled themes and selectively enabled features needs well-managed feature flags and role-based access in the shared code base.
- Multi-tenancy concentrates risk in one platform, so strong data isolation, end-to-end encryption and solid backup and fallback plans are required before migrating.

### [Mastering Cloud Native Technologies: Enabling Scalable Data Analytics for Enterprise Success](https://www.conf42.com/Cloud_Native_2025_Prithvi_Raju_Rudraraju_technologies_enterprise_adoption)

By Prithvi Raju Rudraraju.

- IaaS such as AWS EC2 or Google Compute Engine gives maximum infrastructure control with pay-per-use scaling and no up-front hardware spend.
- PaaS such as Azure App Service or AWS Elastic Beanstalk removes infrastructure management and can cut time to insight by up to 40 percent.
- SaaS analytics tools like Salesforce and Google Analytics deliver ready-made dashboards and AI insights without installation or maintenance.
- Cloud analytics typically serves predictive modeling, real-time fraud detection and behavioral customer segmentation.
- Security, cross-jurisdiction compliance and cost overruns are the main migration risks, managed through a governance framework with continuous usage monitoring.

### [Decetralized P2P networks](https://www.conf42.com/Cloud_Native_2025_Akim_Mamedov_p2p_networks_decentralization)

By Akim Mamedov.

- In a P2P network every peer is equal and peers talk directly: a peer learns another's address from a neighbor and then connects to it without using the neighbor as a proxy.
- Peer discovery uses broadcast announcements or bootstrap nodes that hand out lists of nearby peers, and peer routing relies on routing tables to find paths to other peers.
- Besides TCP and UDP, P2P transports include QUIC on top of UDP, plus WebTransport and WebRTC for efficient communication in browsers.
- NAT traversal lets peers behind home routers join the network, commonly by keeping a long-lived connection to a public relay peer that forwards packets.
- libp2p implements addressing, identity, discovery, routing, transports, secure channels and stream multiplexing, and underpins many protocols such as IPFS.

### [Why and how build your own web server in C#](https://www.conf42.com/Cloud_Native_2025_Lucas_Girardin_c_web_servers)

By Lucas Girardin.

- A web server starts as a TCP listener in a loop, and HTTP requests and responses are easy to parse: a status line, headers and a body separated by blank lines.
- Limit connections with two thresholds: serve requests up to the first, answer quickly with an error response up to the second, and close new connections beyond that.
- A pipeline of single-purpose middleware passing an HTTP context (logger, authentication, directory, router, terminal) makes the server modular, testable and secure by default.
- Run a separate admin module on its own port with HTTP endpoints for status, reload, restart, logs and running uploaded scripts, so thousands of servers can be operated remotely.
- Store a per-module logger in a static AsyncLocal execution context, so child tasks inherit it and every log line shows which module wrote it.

### [Agentic AI & Blockchain: Autonomous Systems for Next-Generation Innovations](https://www.conf42.com/Cloud_Native_2025_Shubham_Gupta_agentic_ai_blockchain)

By Shubham Gupta.

- AI automation runs fixed scripts, AI workflows such as Netflix recommendations follow defined decision points, and AI agents reason autonomously toward goals like inventory management.
- An AI agent combines a learning system, goal framework, reasoning engine, short- and long-term memory, an interaction layer for APIs, and safety protocols that validate actions.
- Blockchain adds a decentralized, immutable and transparent ledger with consensus, removing single points of failure where many stakeholders must trust the same data.
- Agent decisions can be enforced through smart contracts and recorded on chain, giving an auditable trail of what each AI agent decided.
- In supply chains, IoT and enterprise data feed AI agents whose insights trigger smart contract payments, so manufacturers, suppliers, carriers and retailers share one source of truth.

### [Have your head in the clouds while keeping your feet firmly on the ground](https://www.conf42.com/Cloud_Native_2025_Pawel_Skrzypek_thinking_vision_groundedness)

By Pawel Skrzypek.

- The cloud continuum mixes public clouds, private data centers, fog, multi-access edge sites and IoT devices, so heavy processing runs in the cloud while devices handle input and some local work.
- A meta operating system spans many Kubernetes clusters across locations and automatically deploys, measures and reconfigures applications to maximise a utility function.
- NebulOuS uses multi-criteria decision making to pick the best set of resources and adds smart contract based service level agreements across providers.
- NebulOuS is open source under the Mozilla Public License 2.0, and its open calls fund 1.35 million euros across nine grants for existing continuum applications.
- The Omphalos Fund runs AI-driven investing on AWS, Azure and a private data center, reporting a maximum drawdown of about 3 percent versus over 30 percent for the NASDAQ since January 2022.

### [Revolutionizing Last-Mile Delivery: The Power of Cloud Computing and IoT](https://www.conf42.com/Cloud_Native_2025_Maimoon_Saleem_logistics_optimization_efficiency)

By Maimoon Saleem.

- Last-mile delivery accounts for 53% of total shipping costs, mostly driver wages, fuel, insurance and vehicle maintenance.
- Cloud platforms process logistics data in real time for route optimization, use machine learning to forecast demand, and scale for peaks like Black Friday and Prime Day.
- IoT devices such as GPS trackers and RFID tags add live location and condition monitoring, and fleet telematics helped DHL cut fuel costs by 15%.
- UPS ORION route optimization saves about 10 million gallons of fuel a year, and Amazon cut delivery times by 25% by combining AWS analytics with IoT.
- Drones and autonomous vehicles, enabled by cloud and IoT and easing regulation, are expected to reshape last-mile delivery by 2030.

### [Smart Cities Unleashed](https://www.conf42.com/Cloud_Native_2025_Tim_Spann_smart_cities_datadriven_automation)

By Tim Spann.

- Smart city data mixes formats: transit feeds in GTFS built on Protocol Buffers, sensor and traffic JSON, air quality data from OpenAQ, RSS XML feeds, documents and camera images.
- Apache NiFi gives back pressure, prioritized queues, per-flow quality of service and full data provenance, so every record can be traced through the pipeline.
- NiFi 2.0 makes it easy to add Python processors, such as spaCy entity extraction, BLIP image captioning, ResNet-50 classification and Nominatim geocoding of addresses into latitude and longitude.
- Landing data in Snowflake or Apache Iceberg tables lets Cortex AI run in SQL queries and supports RAG over city events like utility work and road closures.
- Record-oriented NiFi processors can parse and insert JSON or logs without hard-coding fields, so pipelines keep working when source schemas change.

### [Tree Ensemble Classifiers on heterogeneous platforms: Performance & Scalability Challenges](https://www.conf42.com/Cloud_Native_2025_Andrei_Stroganov_ml_ensemble_performance)

By Andrei Stroganov.

- Heterogeneous big.LITTLE CPUs mix fast and energy-efficient cores and are moving from mobile into servers, which breaks assumptions in standard multithreaded code.
- Random forest and gradient boosting inference in ONNX Runtime hits a concurrency penalty: adding threads past a point makes it slower, and gradient boosting gained only 1.2x.
- Stock tree ensemble parallelism splits trees or data evenly across threads, so fast cores sit idle waiting for the slowest cores to finish.
- A worker pool that hands out small batches of about 400 to 800 samples lets each core pull more work when free, removing the penalty and giving a 4x to 5x speedup.

### [Radical Therapy for Software Teams](https://www.conf42.com/Cloud_Native_2025_Gregory_Lind_teams_collaboration_efficiency)

By Gregory Lind.

- Merge the product backlog and the developer backlog into one open process so developers, product, marketing and management all see the same priorities.
- Ask new developers to commit code into their own branch on day one and give positive, constructive feedback, making openness a habit from the start.
- Share how decisions were made, not just the outcome, and back disagreements with data to shorten conflict resolution.
- Be open about mistakes before users find them, run demo days to show progress, and acknowledge each release without forced cheerleading.
- Theranos shows the cost of building behind closed doors; transparent performance and compensation policies and shared work build trust and retention.

### [Revolutionizing Cloud-Native Applications with NLP: The Future of Text Analytics and AI-Driven Language Generation](https://www.conf42.com/Cloud_Native_2025_Mohit_Mittal_nlp_text_processing_analytics)

By Mohit Mittal.

- The NLP market grew from about 8 billion dollars in 2018 to 26.4 billion in 2022, and cloud-based deployments now make up about 60% of the industry.
- The core NLP pipeline is tokenization, part-of-speech tagging, named entity recognition and preprocessing, and good preprocessing can lift model performance by up to 30%.
- Subword tokenization such as Byte Pair Encoding and WordPiece shrinks vocabulary size and handles unknown words and complex morphology better than word-based splitting.
- Context-aware models like BERT push sentiment analysis above 90% accuracy, while hybrid rule-based and deep learning approaches help with sarcasm.
- Deploying NLP at scale depends on optimized decoding for lower latency, high-quality data, MLOps model monitoring and bias detection frameworks.

### [Cloud-Native Data Engineering in Healthcare: Powering Precision Medicine and AI-Driven Diagnosis](https://www.conf42.com/Cloud_Native_2025_Santhosh_Kumar_Rai_data_engineering_healthcare_precision)

By Santhosh Kumar Rai.

- Healthcare data engineering covers four steps: collecting structured and unstructured EHR data, integrating systems under HIPAA, processing through real-time ETL pipelines, and analysis with ML models.
- Precision medicine combines genomic sequencing of over 200 GB per patient, longitudinal EHRs, medical imaging and IoT vital-sign streams into one patient profile.
- Early detection models across 50-plus health indicators can forecast disease progression 6 to 12 months ahead, cutting late-stage progression by about 35 percent.
- Real-time monitoring of over 1,000 vital signs per second with anomaly detection and prioritized alerts can cut critical event response times by 60 percent.
- Healthcare uses over 40 data standards, and standardizing formats can cut analysis time by 65 percent while easing costly integration between EHR, lab and imaging systems.

### [API-Led Healthcare Transformation: Enhancing Interoperability, Diagnostics & Personalized Medicine with MuleSoft](https://www.conf42.com/Cloud_Native_2025_Venugopal_Reddy_Depa_api_healthcare_interoperability)

By Venugopal Reddy Depa.

- Healthcare integration is held back by fragmented records across many EHR systems, legacy platforms that are 8 to 15 years old, and compliance requirements that delay projects by months.
- MuleSoft API-led connectivity uses three layers: system APIs that unlock legacy data, process APIs that orchestrate clinical workflows, and experience APIs that serve clinicians and patient portals.
- API integration connects existing hospital systems instead of replacing them, which lets organizations modernize without a full rip-and-replace.
- In one large US healthcare network, API-led integration cut new system deployment from about 210 days to 58 days and paid back its cost within the first year.
- Healthcare APIs need end-to-end encryption, fine-grained role-based access, real-time threat monitoring and automated HIPAA compliance checks at every access point.

### [Low-Maintenance Backend Architectures for Scalable Applications](https://www.conf42.com/Cloud_Native_2025_Rinku_Mohan_backend_architecture_scalability)

By Rinku Mohan.

- Design microservices around business domains and skip them when the application does not need them, since complexity grows fast.
- Serverless removes server management but brings cold starts and time limits, so a hybrid with managed services often works best.
- Event brokers like Apache Kafka, AWS EventBridge and RabbitMQ decouple producers and consumers and give backpressure through consumer lag monitoring and rate limiting.
- Keep services stateless, storing sessions in external caches or JWTs, so any instance can serve any request behind a load balancer and autoscaling group.
- Use OpenTelemetry tracing, centralized logs and alerting, plus feature flags and API versioning, to keep a backend low-maintenance as it changes.

### [Introduction to SpinKube](https://www.conf42.com/Cloud_Native_2025_Mikkel_Mork_Hegnhoj_kubernetes_architecture_extensions)

By Mikkel Mork Hegnhoj.

- SpinKube runs Spin WebAssembly apps in Kubernetes through four pieces: the Spin operator, containerd-shim-spin, the Runtime Class Manager and the SpinKube CLI plugin.
- spin registry push packages only the Wasm binary, the spin.toml manifest and config into an OCI image, and spin kube scaffold generates the SpinApp YAML.
- The operator turns a SpinApp resource into native Deployments, Pods and Services and injects cluster-wide OpenTelemetry, variables from ConfigMaps and Secrets, so tools like Jaeger and KEDA work out of the box.
- Wasm components start in under a millisecond and load per request, so only the host runtime holds memory; ZEISS cut compute costs by 60% on AKS this way.
- Wasm apps are sandboxed with explicit network grants and run unchanged on x64 and ARM64 nodes, removing multi-arch image pipelines.

### [Transforming Fleet Management with AI, IoT, and Kubernetes: Scalable, Smart, and Sustainable Solutions](https://www.conf42.com/Cloud_Native_2025_Vamsi_Anumolu_fleet_iot_optimization)

By Vamsi Anumolu.

- Predictive maintenance models that analyze engine diagnostics, sensor data and maintenance history can forecast mechanical failures about two weeks ahead, so repairs are scheduled off-peak instead of as emergencies.
- Real-time IoT sensors tracking engine performance, driver behavior and routing efficiency improved fuel efficiency by about 20 percent and cut carbon emissions.
- Kubernetes is the backbone for fleet platforms, scaling the microservices that process IoT data and isolating workloads across cloud, on-premises and hybrid environments.
- Running fleet systems across AWS, Azure and Google Cloud with automatic failover keeps service available while scaling to thousands of concurrent vehicle connections.
- Start a fleet modernization by identifying key pain points and running pilot projects, then roll out AI, IoT and Kubernetes in phases with measurable KPIs.

### [Microservices at Scale: Unlocking Agility, Resilience, and Continuous Innovation](https://www.conf42.com/Cloud_Native_2025_Abdul_Hameed_Mohammed_microservices_scalability_innovation)

By Abdul Hameed Mohammed.

- Teams moving to microservices report 23 times more frequent deployments, 65% fewer production failures and a 92% improvement in mean time to recovery.
- Netflix runs over 900 microservices to deliver about 167 million streaming hours a day, showing how independent services scale.
- Migrate in three steps: audit the architecture for bottlenecks and dependencies, define service boundaries and API contracts, then transform low-risk, high-impact services first.
- Back each migrated service with monitoring, automated testing and CI/CD pipelines so changes ship continuously without maintenance windows.
- One e-commerce platform cut deployments from 48 hours to 15 minutes and grew from 1,000 to over 50,000 concurrent users with 200 ms page loads after migrating.

### [In Defense of Microservices](https://www.conf42.com/Cloud_Native_2025_Chad_Green_microservices_architecture_defense)

By Chad Green.

- Microservices went through hype from about 2014 to 2018, rising skepticism, and a loss of faith, and are now entering intelligent maturity where they are used only where they fit.
- Modular monoliths sit between monoliths and microservices: strict module boundaries in one deployable unit, with modules that can later be extracted into services.
- Cut operational overhead with managed platforms such as Azure Container Apps, AWS Fargate, Google Cloud Run or serverless functions instead of running Kubernetes yourself.
- Handle distributed data by embracing eventual consistency with the saga pattern, event sourcing and CQRS, communicating asynchronously over Kafka, Service Bus or Event Hubs.
- Test at every level, from unit and integration to contract tests with Pact and end-to-end tests with Playwright or Selenium, and define service boundaries with domain-driven design.

### [Cloud Native Resilience: Building Scalable and Fault-Tolerant Systems](https://www.conf42.com/Cloud_Native_2025_Praful_Konduru_resilience_scalability_faulttolerance)

By Praful Konduru.

- Build resilience in from the start with redundancy, loose coupling, failing fast and graceful degradation, so one failed server never shows users an error page.
- Splitting an application into small single-purpose microservices lets you deploy, debug and scale the one hot service on its own instead of the whole system.
- Separating a Spring Boot REST controller from its service layer keeps components loosely coupled and isolates faults.
- A Dockerfile based on an OpenJDK image packages a service with its dependencies, and Kubernetes then handles scaling, health checks and self-healing of those containers.
- CI/CD pipelines that run automated tests before deploy, plus Prometheus alerts and Grafana dashboards on CPU, memory and network, catch overloads and speed recovery.

### [The Evolution of Microservices Architecture in Cloud-Native Systems](https://www.conf42.com/Cloud_Native_2025_Muhammad_Rizwan_eventdriven_architecture_resilience)

By Muhammad Rizwan.

- Move from a monolith to microservices when the codebase becomes hard to manage, components need independent scaling, or continuous deployment is a priority.
- Design services around single responsibility, loose coupling with high cohesion, an API-first approach and domain-driven boundaries.
- Core building blocks are REST or gRPC for synchronous calls, Kafka-style queues for asynchronous events, service discovery, an API gateway and a database per service.
- Start small by extracting one service at a time, automate CI/CD and testing, and design for failure with retries, circuit breakers and fallbacks.
- Netflix and Uber moved to microservices to handle scale and agility, relying on Prometheus, Grafana and OpenTelemetry for observability.

### [Building Scalable Data and AI Solutions with Cloud-Native Architecture](https://www.conf42.com/Cloud_Native_2025_Meethun_Panda_data_infrastructure_frameworks)

By Meethun Panda.

- Split AI systems into containerized services so inference, data ingestion and feature engineering scale independently and a failure in one does not stop the others.
- For generative AI, extend CI/CD with continuous evaluation of models, and use MLOps with feature stores, model versioning and drift monitoring.
- Serverless GPUs and inference services give autoscaling and pay-per-execution cost for chatbots, model inference and serverless ETL.
- Secure AI workloads with differential privacy and data masking, HSM-backed key management, zero-trust least-privilege access, and OAuth2, JWT or mutual TLS on model endpoints.
- A cloud-native RAG design containerizes every component, scales them with the Kubernetes Horizontal Pod Autoscaler, and runs the vector database as a stateful service with persistent storage.

### [AI-Powered Root Cause Analysis: Transforming Problem-Solving with Data-Driven Insights](https://www.conf42.com/Cloud_Native_2025_Nikhil_Ramashasthri_intelligence_diagnostics_troubleshooting)

By Nikhil Ramashasthri.

- AI-powered root cause analysis combines machine learning that correlates patterns, anomaly detection against baseline metrics, and NLP over logs and support tickets.
- Data collection is the hardest prerequisite: humans must categorize logs, metrics and past incident reports and build ETL pipelines and feature engineering before any model helps.
- Use random forests, deep learning and NLP for log analysis, and causal inference with SHAP for explainability, with real-time detection on Kafka, Prometheus or ELK.
- Integrate with ServiceNow or PagerDuty for auto-ticketing and keep a human feedback loop that validates each suggested root cause, otherwise false positives pile up.
- Compared with manual RCA, diagnostic accuracy rose from 78% to 95% and incident resolution time fell from eight hours to four.

### [Salesforce Platform & AI Agentforce as a CloudNative App](https://www.conf42.com/Cloud_Native_2025_Pradeep_Reddy_Guttha_salesforce_ecosystem_development)

By Pradeep Reddy Guttha.

- Salesforce moved from a monolith to containerized microservices orchestrated by Kubernetes, so individual platform components scale independently.
- Salesforce Hyperforce lets the platform run on AWS, Google Cloud and Azure without significant reconfiguration.
- A metadata-driven design defines most functionality as metadata rather than hard-coded logic, which speeds development and eases integration with other SaaS services.
- Agentforce builds on Data Cloud and the Einstein Trust Layer, which adds data masking, dynamic grounding, audit trails and demasking around the LLMs.

### [Reference Architecture of AI in the Cloud](https://www.conf42.com/Cloud_Native_2025_Radu_Vunvulea_data_infrastructure_algorithms)

By Radu Vunvulea.

- Use Azure OpenAI with pre-trained models when no customization is needed, which covers most cases, and reserve Azure Machine Learning for custom training that needs data scientists and MLOps.
- AI bottlenecks often come from the surrounding system, when AI floods API endpoints or emits too many triggers, so event-driven processing with serverless functions should absorb and scale that load.
- Run AI workloads on Kubernetes such as AKS with mixed node pools, so GPU, CPU, memory-heavy and ARM workloads each land on the right node type and cost stays down.
- A data catalog and governance layer such as Microsoft Purview ensures AI services and their users only see the data they are allowed to, for example salary data only for direct reports.
- Prepare an existing app for AI in order: modernize to microservices and a governed data layer, automate infrastructure with ARM templates or Terraform, then add AI services with Key Vault, API Management and monitoring.

### [Bringing Container-Native Simplicity to AI/ML](https://www.conf42.com/Cloud_Native_2025_Shivay_Lamba_container_ecosystem_automation)

By Shivay Lamba.

- Around 80 percent of ML models never reach production, largely because models, datasets, code and metadata sit in different places with no standard way to package and version them.
- KitOps packages model, dataset, code, configuration and docs into one OCI-compliant ModelKit, described by a YAML Kitfile much like a Dockerfile describes an image.
- Because ModelKits are OCI artifacts, they push to registries like Docker Hub or cloud registries and reuse existing CI/CD and deployment tools instead of a separate MLOps pipeline.
- The kit CLI mirrors Docker with pack, push, pull and unpack, and unpack filters let a team fetch only the dataset or model layer it needs.
- ModelKits can be signed for verification, tagged per experiment for comparison, and served on Kubernetes through an init container or the kit CLI container.

### [AI-Powered Clinical Trials: Transforming Statistical Programming for Speed, Compliance, and Precision](https://www.conf42.com/Cloud_Native_2025_Vamsi_Upputuri_biotech_analysis_compliance)

By Vamsi Upputuri.

- AI matching of electronic health records and genetic data against trial criteria reduced screening failures by 37 percent and sped up enrollment by 45 percent.
- Deep learning models reached 83 percent accuracy in predicting adverse events, for example flagging arrhythmia risk from subtle ECG changes so clinicians can adjust treatment early.
- Risk-based monitoring algorithms decide which trial sites need on-site visits and which can be monitored remotely, cutting site monitoring costs by about 25 percent.
- Automating CDISC-standard data mapping and validation checks cut data validation time by about 65 percent and makes regulatory submissions more consistent.
- Adopting AI in clinical trials needs a phased rollout, high-quality data and continuous validation of models for accuracy and bias, with clinical, IT and regulatory teams working together.

### [The Next Generation of SAP Cloud ERP with AI (SAP S/4 HANA Cloud Public and Private editions)](https://www.conf42.com/Cloud_Native_2025_Sravan_Kumar_Nendrambaka_sap_enterprise_optimization)

By Sravan Kumar Nendrambaka.

- RISE with SAP targets large enterprises with deep customization and hybrid, public or private deployment, while GROW with SAP gives mid-sized companies S/4HANA public cloud with pre-configured, industry-tested processes.
- GROW with SAP runs on shared multi-tenant infrastructure with a library of over 200 ready-made APIs, cutting IT cost and setup time for mid-market companies.
- Instead of modifying the ERP core, extend it as separate modules on SAP BTP, which keeps upgrades safe and lowers customization cost.
- Data migration from legacy systems goes smoother when SAP Data Intelligence automates validation, cleansing and transformation before go-live.
- Change management with role-specific training, digital adoption platforms and continuous user support is needed to reach high user proficiency after moving to SAP cloud.

### [Cloud-Native AI for Fraud Prevention: Real-Time Risk Scoring with Machine Learning and Bayesian Networks](https://www.conf42.com/Cloud_Native_2025_Surendra_Lakkaraju_intelligence_protection_authentication)

By Surendra Lakkaraju.

- Static risk scoring cannot keep up with fraud such as the large rise in account takeover attacks; scoring should combine rule-based checks with machine learning in layered validation gates.
- Device fingerprinting and network analysis can flag VPN use and bot activity within milliseconds, adding behavioral signals to transaction and merchant risk data.
- Bayesian networks model probabilistic relationships between risk indicators, and reinforcement learning tunes thresholds with a reward balancing false positives, detection and customer satisfaction.
- Because only a fraction of a percent of transactions are fraudulent, Borderline-SMOTE with adaptive synthetic sampling rebalances training data and improves minority-class detection.
- Watch for model drift over sliding windows from one hour to 90 days, and roll out new detection models through parallel A/B evaluation groups.

### [AI-Powered Digital Twins: Revolutionary Patterns for Smart Manufacturing](https://www.conf42.com/Cloud_Native_2025_Vinoth_Manamala_digital_twins_manufacturing)

By Vinoth Manamala.

- An event-first digital twin records every event and derives state when needed, keeping full history so problems like wafer rework in a chip factory can be traced to their source.
- Time-aware neural networks that learn which time windows matter for each process improved prediction accuracy by 27 percent and flagged problems hours or days earlier.
- Adaptive learning rates that adjust to stable versus unstable production cut false alarms by 62 percent and kept models accurate 3.4 times longer without retraining.
- Attaching a confidence level to every prediction and falling back on physics-based rules when sensor data looks suspicious reduced false alarms by 45 percent.
- Keep high-frequency sensor data for 24 hours, hourly summaries for months, and always preserve anomalies; this cut storage by 78 percent while keeping most analytical value.

### [Unified Multi-Cloud Monitoring: Achieving Seamless Observability Across Cloud Providers](https://www.conf42.com/Cloud_Native_2025_Arun_Pandiyan_Perumal_monitoring_multicloud_observability)

By Arun Pandiyan Perumal.

- Each cloud provider ships its own monitoring and logging tools, which fragments data, creates security visibility gaps and drives up log and metric storage costs.
- Consolidating logs, metrics and events in one place shortens root cause analysis and lowers mean time to resolve across multi-cloud environments.
- A reference architecture moves data from per-cloud agents through log collectors, metric aggregators and event stream processors into central analytics, alerting and ITSM ticketing.
- Open source tools like Prometheus, Grafana, Jaeger and OpenTelemetry are free but self-managed, while SaaS platforms scale elastically with costs that rise with data ingestion.
- Normalize and correlate telemetry across clouds, choose a vendor-agnostic platform to avoid lock-in, and embed observability into CI/CD pipelines.

### [Building Observability into Cloud-Native Applications](https://www.conf42.com/Cloud_Native_2025_Muhammad_Ahmad_Saeed_observability_application_visibility)

By Muhammad Ahmad Saeed.

- Monitoring tells you that something is wrong, while observability uses logs, metrics and traces to explain why, without predicting every failure in advance.
- Without traces, a slow endpoint may be blamed on its own code when the real cause is a slower database at that moment.
- Implement observability in five steps: instrument the code, centralize collection and storage, visualize with dashboards and alerts, correlate the signals, and automate the pipeline.
- Common building blocks are Prometheus for metrics, Elasticsearch or Loki for logs, OpenTelemetry with Jaeger or Zipkin for traces, and Grafana or Kibana for dashboards.
- Instrument early, use structured logs with the same format across services, track business-relevant metrics, and control cost with retention policies and tiered storage.

### [Optimizing Cache Usage in Docker Builds](https://www.conf42.com/Cloud_Native_2025_Eti_Ijeoma_docker_cache_efficiency)

By Eti Ijeoma.

- Each Dockerfile instruction creates an immutable layer, and a change in one layer invalidates the cache for every layer after it.
- Copy requirements.txt and run pip install before copying the application code, so dependencies stay cached when only the code changes.
- Place stable instructions before frequently changing ones, use a .dockerignore to shrink the build context, and use multi-stage builds to keep the final image small.
- BuildKit cache mounts with --mount=type=cache persist package downloads across builds without adding layers, and Buildx can store the build cache in a registry for CI.
- Measure cache reuse with docker build --progress=plain, docker history and timing the build before and after each change.

### [Cloud Compute Cost Showdown: How We Saved Millions Optimizing AWS EMR, Databricks workloads](https://www.conf42.com/Cloud_Native_2025_Seshendranath_Balla_Venkata_cost_cloud_efficiency)

By Seshendranath Balla Venkata.

- Check instance local storage before adding EBS: i3.4xlarge workers already carry about 3.6 TB of local disk for shuffle, and dropping needless EBS volumes can save 50 to 80 percent of that cost.
- Autoscaling repeatedly calls AWS configuration APIs on every scale event, so jobs with known history should run on static cluster sizes, saving up to 28 percent.
- Run high-SLA jobs on on-demand instances and low-SLA, restartable jobs on spot instances.
- Cut Spark cost by tuning shuffle partitions to the core count, caching only where the Spark UI shows it helps, and salting skewed keys so data spreads across nodes.
- On AWS EMR, Graviton instances cut cost by about 20 percent, and moving restartable jobs to EMR Serverless, vacuuming ACID tables, setting S3 retention and auto-shutting idle clusters save more.

### [Optimizing Multi-Tenant SaaS: Scalable Architectures for Performance, Security, and Cost Efficiency](https://www.conf42.com/Cloud_Native_2025_Shinu_Pushpan_saas_multitenancy_security)

By Shinu Pushpan.

- Multi-tenant SaaS shares infrastructure and one codebase across tenants, lowering cost and allowing one update for everyone, at the price of less per-tenant customization than single-tenant setups.
- Choose a storage pattern by isolation need: shared tables keyed by tenant ID are cheapest, separate schemas sit in the middle, and separate databases give maximum isolation at the highest cost.
- Secure tenants with a zero trust model, stateless JWT authentication, role- and attribute-based access control, and network segmentation between tenants.
- Prevent noisy neighbors with per-tenant caches, priority-aware load balancing, fair scheduling and resource limits tied to tenant-specific SLAs.
- Support tenant-specific configuration through feature toggles and managed schema variations so customization does not fork the unified codebase.

### [Transforming Borrower Engagement with a Mobile-First Loan Application Platform](https://www.conf42.com/Cloud_Native_2025_Ravi_Chandra_Chinta_loans_engagement_mobilefirst)

By Ravi Chandra Chinta.

- The legacy desktop-only loan system blocked 40 percent of borrowers on mobile and saw 58 percent of applications abandoned midway.
- A responsive Salesforce Experience Cloud portal with real-time document uploads, e-signatures, personalized dashboards and in-app messaging cut application time from 25 to 15 minutes.
- E-signature integration cut closing time by 80 percent, and self-service features reduced technical support calls by 40 percent.
- Einstein Analytics tracking of completion patterns and drop-off points helped cut abandonment by 45 percent.
- Design mobile first, test across many devices with real borrowers, and iterate on feedback: 78 percent of surveyed users ranked mobile access as the top priority.

### [Simplifying Cluster Provisioning at Scale: A Cloud-Native Tool for the mass, k0rdent](https://www.conf42.com/Cloud_Native_2025_Bharath_Nallapeta_cluster_provisioning_scale)

By Bharath Nallapeta.

- Enterprise platform engineering needs developer self-service, operational simplicity, customization, central visibility and compliance, which DIY tool stacks and proprietary platforms struggle to deliver.
- k0rdent is an open source layer over upstream Cluster API with provider controllers such as CAPA for AWS, CAPZ for Azure and CAPV for vSphere, plus k0smotron on a management cluster.
- A ClusterDeployment custom resource references a cluster template and a credential, so one short YAML file provisions clusters on AWS, Azure, OpenStack or vSphere, including GPU nodes.
- Service templates, applied through the integrated Sveltos controller, deploy add-ons like cert-manager to every child cluster just by listing them in the configuration.
- k0rdent installs with a single Helm chart on any management cluster, even kind on a laptop, and exposes each child cluster's kubeconfig as a secret.

### [Focus on Core Value and Keep Cloud Infrastructure Flexible with Ports & Adapters](https://www.conf42.com/Cloud_Native_2025_Asher_Sterkin_cloud_flexibility_ports__adapters)

By Asher Sterkin.

- Cloud infrastructure choices are too often driven by faith, past experience, hype or the highest paid person's opinion instead of workload, SLAs, security, cost and time to market.
- Set-based engineering keeps several candidate configurations open early, converges as facts arrive, and revisits options when production metrics change.
- The Ports and Adapters pattern from Alistair Cockburn isolates application logic from infrastructure; ports group interfaces and swappable adapters implement them on specific services.
- Derive primary ports from use case actors and external services, and secondary ports such as the database or clock from use case event flows.
- Start with native serverless options such as Lambda, API Gateway and serverless databases for time to market, then swap adapters, for example to Kubernetes, when cost or performance demands it.

### [From Chaos to Clarity: Simplifying Cloud Management with a Personal Touch](https://www.conf42.com/Cloud_Native_2025_Denish_Tomar_management_simplicity_clarity)

By Denish Tomar.

- Cloud itself is rarely the problem; unpredictable bills and incident storms usually come from how infrastructure is managed and configured.
- Sane cloud management needs three things: transparency about exactly what you pay for, simpler configurations, and flexibility without vendor lock-in.
- One client facing surprise monthly bills across several vendors moved to a fixed-cost, unit-based model without per-operation metering, making spend as predictable as a subscription.
- Complexity does not make a system smarter, only harder to troubleshoot, so simplifying configuration frees time for building instead of managing.

### [The Secret to Handling Dynamic Secrets](https://www.conf42.com/Cloud_Native_2025_Rosemary_Wang_secrets_handling_security)

By Rosemary Wang.

- Secrets come in three kinds: static secrets copied and deleted by hand, rotated secrets stored automatically but cleaned up manually, and dynamic secrets that automation both generates and revokes.
- In the application-agnostic pattern a separate process such as the Vault Secrets Operator authenticates to HashiCorp Vault, syncs Kubernetes secrets and triggers a rollout restart when they change.
- With leased dynamic credentials, rotate after about two thirds of the lease lifetime so the old credentials can expire only once the application works with the new ones.
- In the application-aware pattern, Spring Cloud Vault plus a refresh scope rebuilds objects like the database data source, because reloading properties alone leaves old credentials in use.
- Before choosing a pattern, inventory runtimes, frameworks, availability needs and rotation frequency, then enable developers with documented patterns, code examples, office hours and live refactors.

### [Energy-Efficient and Cost-Optimized Serverless Computing: Strategies, Challenges, and Future Directions](https://www.conf42.com/Cloud_Native_2025_Neetu_Gangwani_costoptimized_serverless)

By Neetu Gangwani.

- Serverless scales in milliseconds and bills per millisecond of compute, but its growing adoption makes its energy footprint a real concern.
- Energy-aware autoscaling uses machine learning on historical workload patterns to allocate resources ahead of demand and cut energy waste while keeping response times low.
- ARM-based processors and hardware-software co-design save significant power compared with x86, and co-locating chained functions with data caching removes redundant transfers.
- Carbon-aware pricing and scheduling shift workloads to the times and regions with the cleanest, cheapest energy.
- Sustainable serverless still lacks standardized energy benchmarks and accurate per-tenant energy measurement, while regulations like the EU Green Deal raise reporting demands.

### [Empowering Cloud Security: AI-Driven Multi-Layer Defense for Scalable and Proactive Threat Mitigation](https://www.conf42.com/Cloud_Native_2025_Chakradhar_Sunkesula_security_multilayer_mitigation)

By Chakradhar Sunkesula.

- Misconfiguration, weak identity management and poor monitoring cause most cloud incidents, so layer network, identity, API, AI detection and recovery controls with no single point of failure.
- Replace perimeter trust with zero trust: verify every request, use AI traffic analysis to flag anomalies like 3 AM logins from unexpected countries, and set network tripwires for data exfiltration.
- Scale authentication to risk with MFA and short-lived tokens, step up verification for privileged users in new locations, and keep a kill switch that revokes compromised sessions.
- Enforce least privilege with dynamic access control and continuous auditing so a compromised account cannot move far.
- Protect APIs by validating headers and payloads at multiple points, flagging traffic spikes with machine learning and blocking known malicious IPs from threat intelligence feeds.

### [Blockchain-Powered Incident Management: Immutable Security in Cloud-Native Environments](https://www.conf42.com/Cloud_Native_2025_Jugnu_Misal_incident_management_blockchain)

By Jugnu Misal.

- Central incident databases can be altered, delayed or lost at critical moments, while a blockchain ledger keeps an immutable record of what really happened.
- Smart contracts can trigger incident responses and grant access permissions automatically, cutting delays and human error.
- Combine encryption, smart contract access control and a zero-trust model where every action is checked before it is allowed.
- In a financial services case study, blockchain cut incident resolution time by 72% from almost two days and made compliance reporting 89% faster.
- Expect setup cost, training, culture change and legacy integration hurdles, so start small and scale up.

### [AI-Powered Fraud Detection in Cloud-Native Financial Systems: Enhancing Security with Predictive and Behavioral Analytics](https://www.conf42.com/Cloud_Native_2025_Sandeep_Jarugula_fraud_detection_analytics_security)

By Sandeep Jarugula.

- Predictive models scoring transactions in milliseconds can reach detection rates near 90 percent while cutting false positives from up to 50 percent in rule-based systems to under 10 percent.
- Behavior-based models compare live activity with historical profiles to flag anomalies such as unusual international wire transfers, location changes or abnormal purchase patterns.
- Over 60 percent of fraud starts as irregular behavior, and institutions using AI behavior monitoring report up to 40 percent lower fraud losses.
- Anomaly detection works in three steps: establish a baseline, monitor in real time, and generate alerts that feed transaction risk scoring and automated action.
- Robust fraud programs rest on data governance, model validation and continuous monitoring, organized around prevention, detection and response.

### [Innovative Approaches to Security: Micro-Segmentation's Impact on Cloud Environments](https://www.conf42.com/Cloud_Native_2025_Venkata_Nedunoori_security_segmentation_optimization)

By Venkata Nedunoori.

- Perimeter firewalls alone leave flat internal networks open to lateral movement; micro-segmentation isolates individual workloads so a compromised web server cannot reach the database tier.
- Micro-segmentation policies should use identity and context, such as application type, workload tags and user roles, instead of IP addresses, so rules follow workloads as they move and scale.
- Cloud-native controls like AWS security groups, Azure network security groups and Kubernetes network policies implement software-defined segmentation directly in the platform.
- Roll out in phases: map application dependencies and flows, define policies from real traffic, run them in monitoring mode, then enforce on non-critical workloads first.
- Over-segmentation breaks applications, so involve cross-functional teams, prefer dynamic over static rules, and review policies regularly to keep them aligned with the environment.

### [Securing Tomorrow’s Hardware: Dual-State Models in the AI Era](https://www.conf42.com/Cloud_Native_2025_FNU_Parshant_securing_hardware)

By FNU Parshant.

- Hardware is the bedrock of AI security: Spectre and Meltdown showed that performance features like speculative execution can leak data through every layer above.
- Partition the address space into secure and non-secure regions enforced by MMUs and security controllers, so keys and critical code never share memory with user applications.
- Secure boot builds a chain of trust in which each stage verifies the cryptographic signature of the next, blocking rootkits that load before the operating system.
- Complement secure boot with continuous runtime integrity checks, machine learning anomaly detection on hardware telemetry, and periodic self-tests that recompute hashes.
- Enclaves such as Arm TrustZone and Intel SGX, plus supply chain attestation, keep model parameters and keys protected even if the main operating environment is breached.

### [AI-Powered Fraud Detection in Cloud-Native Digital Payments: Real-Time Security and Future Innovations](https://www.conf42.com/Cloud_Native_2025_Sandeep_Katuri_fraud_detection_digital_payments_security)

By Sandeep Katuri.

- Rule-based fraud systems follow rigid rules fraudsters can study, while deep learning and anomaly detection models keep learning new patterns from live transaction data.
- Multi-factor biometrics combining facial recognition, fingerprints and behavior analysis can authenticate in under 0.3 seconds, which helps cut cart abandonment by about 25 percent.
- Federated learning and zero-knowledge proofs let institutions train shared fraud models and verify transactions without exposing customer data.
- Attackers use adversarial AI that tweaks purchase patterns or timestamps to look normal, so defenders should train models on simulated attacks.
- Prepare for quantum threats by adopting post-quantum cryptography such as lattice-based encryption, and use explainable AI so fraud decisions stay traceable for regulators.

### [Unlocking Business Insights with OpenTelemetry: Beyond Logging for Cloud-Native Applications like Chef360™](https://www.conf42.com/Cloud_Native_2025_Brian_Loomis_observability_insights_telemetry)

By Brian Loomis.

- Logs and traces track API calls and CPU, not the units customers buy, so a consumption-priced SaaS needs telemetry that aggregates low-level events into billable business operations.
- Customers who cannot see their usage either overbuy and end up with shelfware or cap their own usage, and both outcomes hurt value and revenue.
- Tiered OpenTelemetry collectors let each customer run a local collector and dashboard, then anonymize and opt in to forwarding data over OTLP to a global collector.
- Telemetry feeds back into operations: a full cluster signals the provisioner to burst a tenant into a new cluster, going beyond what horizontal pod autoscaling alone can do.
- Tagging telemetry by tenant keeps customers' data isolated for privacy and auditing, and one Helm chart serves SaaS, customer cloud and air-gapped installs alike.

### [Orchestrating the Future: Decentralized Automation & RESTful Integration with Dimensigon DM](https://www.conf42.com/Cloud_Native_2025_Daniel_Moya_automation_decentralization_orchestration)

By Daniel Moya.

- Dimensigon groups servers across separate subnets or data centers into a dimension, reachable through bridge nodes; one dimension per lifecycle stage such as production or development is recommended.
- Each node runs dmCore, a Flask RESTful API, while the DShell CLI with tab completion translates commands into API calls and a distributed database built on SQLAlchemy handles split-brain.
- Orchestrations are built from steps that reuse actions such as shell, Python or Ansible playbooks, with undo steps, parallel branches and immutable versions for every change.
- Distributed commands run one shell command across chosen servers, and the software library sends files in chunks through proxy nodes to servers with no direct network path.
- A catalog with a rising watermark spreads actions, orchestrations, software and scoped vault secrets to all nodes, and a manager catalog refresh pulls the latest version on demand.

### [Simplifying Kubernetes Connectivity With a Powerful CLI for SRE's](https://www.conf42.com/Cloud_Native_2025_Sai_Sandeep_Ogety_kubernetes_connectivity_cli)

By Sai Sandeep Ogety.

- kconnect is an open source CLI from Fidelity that discovers clusters and generates kubeconfig files, removing manual context switching across roughly 1,000 clusters.
- It supports EKS, AKS and Rancher clusters with SAML through saml2aws, Azure Active Directory via the Microsoft Authentication Library, AWS IAM and Rancher token authentication.
- Connection history with aliases lets users reconnect to a cluster with one short command instead of repeating discovery and typing full cluster names.
- Organization-wide configuration defaults standardize authentication settings for every user, which matters for teams running more than about 200 clusters.
- Beyond interactive troubleshooting, kconnect provides role-based cluster authentication for pipelines in tools like Jenkins and SonarQube and for bulk application deployments.

### [Enhancing Workflow Reliability with Dapr: Techniques to Minimize Failure Costs](https://www.conf42.com/Cloud_Native_2025_Siri_Varma_Vegiraju_workflow_dapr_failure)

By Siri Varma Vegiraju.

- Restarting a long-running workflow from scratch after a pod failure means reprocessing work already done; checkpointing progress at the file and offset level avoids that.
- Building your own checkpointing engine means handling schemas, transactions, versioning and observability, a multi-month effort that Dapr Workflows provides out of the box.
- In Dapr Workflows a workflow orchestrates activities, and the engine stores each activity's input and output, so on replay a completed activity returns its saved output instead of running again.
- The Dapr state store, such as Azure Cosmos DB or Redis, can be swapped by changing a YAML component file, because the SDK never sees the store's internals.
- When the Dapr sidecar authenticates to Azure with managed identity it takes longer to start, so the default timeout must be increased.

### [Azure Landing Zone: Accelerating Your Cloud Transformation](https://www.conf42.com/Cloud_Native_2025_Srinivasarao_Thumala_azure_cloud_transformation)

By Srinivasarao Thumala.

- The Azure Landing Zone belongs to the Ready phase of the Microsoft Cloud Adoption Framework, after strategy and planning and before migrating workloads.
- Use multiple subscriptions instead of one to stay under per-subscription limits, such as the cap on virtual networks, and to govern resources more cleanly.
- Management groups let you apply Azure Policy and RBAC once per environment, such as prod, pre-prod and dev, instead of configuring each subscription separately.
- The reference design splits a Platform group into identity, management and connectivity subscriptions, with the connectivity subscription holding VPN and ExpressRoute as the network hub.
- Greenfield teams can deploy the Landing Zone Accelerator from the portal or with ARM, Bicep or Terraform, while brownfield teams align existing setups by moving resources and adding policies.

### [Empowering Cloud-Native Solutions with Software-Defined Networking for IoT and 5G](https://www.conf42.com/Cloud_Native_2025_Sai_Charan_Madugula_networking_iot_5g)

By Sai Charan Madugula.

- SDN decouples the control plane from the data plane, giving centralized programmable control and dynamic bandwidth allocation that rigid hardware networks lack.
- SDN enables 5G network slicing, running separate virtual lanes for enhanced mobile broadband and ultra-reliable low latency communication on the same physical infrastructure.
- Centralized SDN control can add latency for time-sensitive traffic, and pairing it with edge computing cuts round-trip times by up to 60 percent.
- The OpenFlow protocol standardizes control across multi-vendor hardware, allowing real-time policy updates and dynamic reconfiguration.
- In smart grids SDN load balancing can cut energy use by up to 40 percent, and in industrial IoT predictive maintenance can reduce downtime by up to 45 percent.

### [Cloud-Powered Retail: Serving Future Needs Today](https://www.conf42.com/Cloud_Native_2025_Rustam_Orudzhev_retail_services_optimization)

By Rustam Orudzhev.

- After the pandemic, physical stores became experience hubs people visit by choice, as in Nike Live stores where staff use cloud-connected devices and customer profiles to tailor offers.
- Omnichannel retail depends on unified customer profiles and real-time inventory, letting Nordstrom support buy online, pick up in store and ship orders from the nearest store.
- Cloud analytics powers predictive personalization and dynamic pricing, as shown by Target promotions, Starbucks Rewards syncing offers across app and store, and Netflix recommendations.
- Macy's uses RFID smart shelves to trigger automated restocking and Bluetooth beacons for consent-based in-store marketing.
- Stitch Fix pairs machine learning style predictions with human stylists who curate the AI suggestions.

## Conf42 Chaos Engineering 2025 (2025-02-20)

### [How to Build a Reliable System Under Unpredictable Conditions](https://www.conf42.com/Chaos_Engineering_2025_Benjamin_Wilms_reliable_system_unpredictable)

By Benjamin Wilms.

- Treat a system as socio-technical: software, infrastructure, pipelines, people and processes, since failures also come from misconfigurations and misaligned team processes.
- Uncover risk from configuration data before running experiments, for example coloring Kubernetes deployments by zone to spot a service running in only one of two zones.
- Guard every experiment with a pre-check that the system is healthy, then verify recovery, such as a deleted pod returning within 60 seconds.
- Test the organization too: inject latency in one service plus a gateway outage and expect a Datadog alert within 90 seconds, a PagerDuty incident acknowledged within three minutes, and resolution within four.
- Organizational chaos experiments measure how well the organization detects and fixes faults, never how fast an individual responds, so they avoid finger pointing.

### [Mindset by Design: Transforming How You Build Software](https://www.conf42.com/Chaos_Engineering_2025_MihaelaRoxana_Ghidersa_mindset_software_build)

By Mihaela-Roxana Ghidersa.

- Use the circle of competence to map what you know deeply, what you know you lack, and your blind spots, and take projects just outside the circle to grow.
- Identify as a developer who uses .NET or Java rather than as a .NET or Java developer, so a technology label does not block learning new stacks.
- The map is not the territory: specifications and diagrams always miss real-world behavior, so test edge cases against the running system.
- Apply second-order thinking: beyond search and checkout in an e-commerce app, ask what happens under traffic spikes, payment failures and future feature changes.
- Use inversion and Occam's razor: list the mistakes that made you miss past deadlines and avoid them, and start from the simplest solution instead of over-engineering.

### [Mastering Seamless Single Sign-On: Design, Challenges, and Implementation](https://www.conf42.com/Chaos_Engineering_2025_Rinku_Mohan_signon_design_implementation)

By Rinku Mohan.

- Use OAuth 2.0 for token-based access in cloud, mobile and microservice apps, and SAML for enterprise single sign-on to legacy apps through an identity provider such as Okta or Azure.
- A compromised identity provider exposes every connected app, so protect it with strong access controls, multi-factor authentication and continuous monitoring.
- Issue short-lived access tokens with refresh tokens and scope each token to least privilege, so a stolen token is useless quickly and limited in what it can do.
- Speed up SSO by caching valid tokens, load balancing identity providers and validating tokens asynchronously so requests are not blocked.
- Bring legacy apps into SSO through gateways that translate OAuth 2.0 or SAML, phasing it in gradually and testing backward compatibility before a full rollout.

### [Why People, Not Yet Another Tool, Hold the Key to Tech Success](https://www.conf42.com/Chaos_Engineering_2025_Pierluigi_Meloni_success_people_tech)

By Pierluigi Meloni.

- When pitching a technical change to management, know their KPIs, use analogies from their domain, and explain the problem and the benefits instead of the solution details.
- Give critical feedback with the COIN framework: context, observation, impact and next steps, turning an angry code review remark into a productive proposal.
- The CHAOS report has found for about 25 years that only around 30% of IT projects finish on time and on budget, with people and communication as the main causes.
- Engineers own the how of implementation and should guard it, while getting into the what and why early, before requirements pass the point of no return.
- Soft skills are learnable behaviors, not personality traits, and 94% of tech recruiters say stronger soft skills beat extra years of experience for promotion.

### [Cultural Shifts: Fostering a Chaos First Mindset in Platform Engineering](https://www.conf42.com/Chaos_Engineering_2025_Sayan_Mondal_cultural_mindset_platform)

By Sayan Mondal.

- A chaos-first mindset treats failure as a given rather than an anomaly, injecting faults early and often so resilience becomes part of the platform engineering process.
- Internal developer platforms work well when everything is healthy, so adding chaos testing to the IDP lets teams address cascading failures before they reach users.
- The adoption path has four pillars: define and run experiments manually, offer chaos as a self-service capability, automate experiments in CI/CD for every release, and evaluate results through observability.
- The LitmusChaos plugin for Backstage needs a Litmus URL and API token in the app config plus a project ID annotation in the entity YAML, after which experiments, ChaosHub faults and run status appear inside Backstage.
- Next steps for the field include a chaos engineering maturity model and chaos budgets with guardrails that define acceptable disruption per component.

### [AI Model Monitoring: Building Reliable Alert Systems](https://www.conf42.com/Chaos_Engineering_2025_Muddassar_Sharif_ai_model_systems)

By Muddassar Sharif.

- Model monitoring starts by defining the KPIs a system must meet in production, such as the share of fraudulent card transactions a bank model fails to flag.
- Track two buckets: data drift in what goes into the model, such as new countries or new ticket types, and model drift in what comes out.
- Concept drift happens when the real-world relationship the model learned changes, for example sales shifting from seasonal patterns to campaign-driven demand.
- For LLM systems, watch input token counts and ticket sentiment, and on the output side hallucinations, missing citations and sudden jumps such as answers growing from 500 to 1,000 tokens.
- Set drift thresholds per use case: a retailer that overstocks can tolerate 10% drift, while a bank or healthcare model may need alerts at 1%.

### [Harnessing Chaos Engineering for Scalable, Cost-Efficient, and Secure Cloud Database Systems](https://www.conf42.com/Chaos_Engineering_2025_Prashanth_Reddy_Kora_chaos_cloud_systems)

By Prashanth Reddy Kora.

- Cloud databases scale from gigabytes to petabytes without downtime, so teams no longer need to over-provision for peak load.
- Multi-tenant cloud databases cut infrastructure costs by 40 to 60% versus on-premises, with about 62% total savings over three years once hardware and operations are included.
- 60% of organizations hit data integrity, downtime or schema compatibility problems when migrating, so migrations need careful planning and testing.
- To limit vendor lock-in, a concern for 62% of enterprises, use portable architectures and keep a clear exit strategy.
- Pilot the migration with 10 to 15% of the data and run old and new systems in parallel before the full cutover to minimize downtime.

### [Harnessing AI for Chaos-Resilient Data Quality: Ensuring Accuracy, Speed, and Real-World Impact](https://www.conf42.com/Chaos_Engineering_2025_Shashank_Reddy_Beeravelly_ai_data_quality)

By Shashank Reddy Beeravelly.

- AI-driven data quality combines predictive validation that flags issues before they hit operations, automated cleaning that removes duplicates and standardizes formats, and real-time enrichment from trusted sources.
- Reported outcomes include around 40 percent better data accuracy, 35 percent lower operational cost and processing up to 50 times faster than manual methods.
- One bank cut manual data cleansing by 77 percent with AI-powered validation, saving about 2.3 million a year and lifting compliance accuracy to 99 percent.
- Start with a pilot in one critical business unit, validate the results and expand department by department based on measured ROI.
- Audit data first and focus AI on the datasets that drive revenue, compliance and customer experience, then track clear KPIs with automated monitoring.

### [Revolutionizing Nonprofit Marketing Analytics with a Unified API Ecosystem for Real-Time Insights](https://www.conf42.com/Chaos_Engineering_2025_Rao_Marapatla_analytics_marketing_insights)

By Rao Marapatla.

- Replace yearly third-party connector subscriptions with your own C# or Node.js scripts that pull social and ad platform data through their APIs into CSV files and then the database.
- Check each platform's API documentation first to confirm every needed KPI is supported, and raise a support ticket with the platform when one is missing.
- Test each endpoint in Postman and compare the numbers with the source platform before writing the extraction script, and handle pagination correctly.
- Most social platforms refresh their data after about 9 AM Eastern, so scheduling pulls earlier can load stale numbers.
- Schedule the scripts with Windows Task Scheduler or AWS Lambda, create the target table with matching data types and column order, and do a few small test runs first.

### [Hosting Applications on VPS vs Docker: Key Differences and Best Practices](https://www.conf42.com/Chaos_Engineering_2025_Vivek_Kumar_apps_vps_docker)

By Vivek Kumar.

- A VPS gives each server a full operating system and stronger isolation, while Docker containers share the host kernel, making them lighter, faster to boot and portable from dev to production.
- The Swoo App moved from 85 dedicated EC2 instances to 67 on Docker and Kubernetes with the same performance, cutting its AWS bill by 20 percent.
- A VPS is enough for a simple application with stable traffic, but dynamic scaling and microservice architectures favour containers with an orchestrator such as Kubernetes.
- On a VPS, use configuration management such as Ansible or Puppet; with Docker, use multi-stage builds to shrink images and update images regularly for security patches.
- Migrate gradually: refactor services for containers, build a small prototype, test multi-container setups with Docker Compose, add CI/CD and monitoring, and run a hybrid period.

### [Mastering Event-Driven Architecture for Resilient and Fault-Tolerant Systems](https://www.conf42.com/Chaos_Engineering_2025_Muhammad_Rizwan_architecture_systems_event)

By Muhammad Rizwan.

- Event-driven architecture has three parts: producers that emit events, brokers such as Kafka or Azure Event Grid that route them, and consumers that act on them.
- Loose coupling isolates failures: in an airline booking system users can still browse flights and fill a cart while the payment service is down.
- Handle eventual consistency with idempotent event handlers, event sourcing, compensating transactions and the saga pattern.
- Trace asynchronous event flows across services with distributed tracing tools such as OpenTelemetry or Jaeger.
- Cut cost by batching events that do not need real-time handling, auto-scaling consumers with serverless functions, and filtering unneeded events at the broker.

### [Chaos Engineering for Resilient Microservices](https://www.conf42.com/Chaos_Engineering_2025_Muhammad_Ahmad_Saeed_chaos_microservices_engineering)

By Muhammad Ahmad Saeed.

- Test a shared authentication service early, since its failure often takes down most of the services that depend on it.
- Cover seven failure types in microservices: service crashes, network latency and partitions, dependency failures, load and scaling, data consistency, misconfiguration and cascading failures.
- Define a steady state from latency, error rate and throughput baselines, form a hypothesis, inject controlled chaos, measure recovery, then automate it in CI/CD.
- Choose tools by need: Chaos Monkey terminates instances, Chaos Mesh targets Kubernetes with a web UI, Gremlin offers a commercial attack library, and Toxiproxy simulates network conditions.
- Start with non-critical services, control experiments with feature flags and a rollback path, and monitor them with Prometheus, Grafana or the ELK stack.

### [Enhancing Resilience with Azure Site Recovery: A Modern Approach to Cloud-Based Disaster Recovery](https://www.conf42.com/Chaos_Engineering_2025_Somaning_Turwale_resilience_recovery_disaster)

By Somaning Turwale.

- Azure Site Recovery continuously replicates workloads from a primary site to a secondary location, fails over during an outage and fails back once the primary is restored, removing the need for a second data center.
- RPO is the maximum acceptable data loss and RTO the maximum tolerable downtime; continuous replication with ASR can bring critical workloads back in as little as 15 minutes.
- Azure-to-Azure protection needs a Recovery Services vault, a replication policy that sets RPO and recovery point retention, a target region with a mirrored VNet and subnets, and managed disks.
- Recovery plans orchestrate failover order for multi-tier apps, bringing Active Directory up first, then databases, then the web tier, with optional Azure Automation runbooks for custom steps.
- Run the Deployment Planner for about a week before VMware or Hyper-V rollout, then schedule regular failover drills and quarterly full-scale recovery simulations; physical servers cannot fail back to physical hardware.

### [Testing Network Resilience in Amazon ECS: Fault Injection Experiments on Fargate](https://www.conf42.com/Chaos_Engineering_2025_Sunil_Govindankutty_network_resilience_experiments)

By Sunil Govindankutty.

- AWS FIS can inject network latency, black hole and packet loss faults into ECS tasks on Fargate; each task needs an SSM agent sidecar container as a prerequisite.
- An FIS experiment template combines actions, targets such as the ECS cluster and service name, an IAM role, and CloudWatch alarms as stop conditions that halt and roll back the experiment.
- Before any experiment, put observability and synthetic load in place (the demo used Artillery), record the steady state from both the system and end-user views, and fix known errors first.
- Adding 200 ms of latency between ECS and RDS roughly doubled end-user P90 latency to about 262 ms with no errors, leaving stakeholders to decide whether that stays within the agreed threshold.
- A black hole on the database port produced API Gateway 500 errors and client timeouts instead of the friendly error the hypothesis expected, exposing missing timeout handling in the application.

### [The QA Ownership Mindset: Driving Startup Success](https://www.conf42.com/Chaos_Engineering_2025_Vitali_Shchur_qa_mindset_startup)

By Vitali Shchur.

- QA ownership makes quality a shared responsibility across the team rather than a final check by one role; under deadline, developers can help run full regression from existing test cases.
- QA should review requirements before development like a business analyst, flagging ambiguous words such as fast or secure, conflicting goals, missing edge cases and wrong business logic.
- Useful requirement techniques are asking what if, mapping user journeys to spot inconsistencies, benchmarking against industry standards, and validating logic with developers and product managers.
- Automate API and UI tests with tools such as Postman, Selenium, Cypress or Playwright and run them at every CI/CD stage, but do not try to automate everything.
- Measure QA with defect leakage to production, coverage of critical scenarios and deployment stability, and learn from postmortems.

### [Development, Customization, and Maintenance of White-Label Android Applications](https://www.conf42.com/Chaos_Engineering_2025_Dmitrii_Nikitin_development_maintenance_applications)

By Dmitrii Nikitin.

- A multi-module Android project with a unified module entry point, such as Decompose or Uber's RIBs, lets brands swap features independently, even at runtime.
- Build the color system from context tokens for surfaces, text, icons and borders, adjusting only HSL lightness so themes switch and whole apps recolor with proper contrast.
- Use trunk-based development with tagged releases, branch on-demand brand releases from a tested tag, and always land fixes in trunk first.
- Fully test only the first brand in a release and run a smaller brand scope for the rest: app identity, social login, push notifications and terms and conditions.
- Avoid enabling Google Play internal or beta tracks you will not keep using, because Google may keep demanding policy updates for them even when paused.

### [Mastering Cloud Cost Efficiency: Strategic Optimization for Cloud-Native Success](https://www.conf42.com/Chaos_Engineering_2025_Hari_Yerramsetty_cost_optimization_success)

By Hari Yerramsetty.

- Use reserved instances for steady workloads such as an always-on Kafka cluster, and spot instances for transient, lower-priority scheduled jobs.
- Enforce tagging and cost allocation policies automatically, for example with AWS service control policies, Cloud Custodian or Terraform, so every resource maps to a team or project.
- A product team that right-sized over-provisioned VMs and an oversized database and held regular FinOps reviews cut its costs by 30%.
- FinOps works when finance, operations and engineering set joint cost targets and review spend together instead of each team provisioning on its own.
- Roll out cost optimization in four steps: audit spend for a baseline, set goals and KPIs with a cross-functional team, implement right-sizing and automation, then monitor and iterate.

### [Revolutionizing Investment Banking: Cloud-Driven Reconciliation for Financial Accuracy and Efficiency](https://www.conf42.com/Chaos_Engineering_2025_Jaya_Krishna_Vemuri_investment_banking_accuracy)

By Jaya Krishna Vemuri.

- Legacy reconciliation suffers from manual spreadsheet work, disjointed vendor systems and batch-only updates, which delay period close and make audits slow.
- Cloud reconciliation ingests trade confirmations, settlements and market feeds through APIs with buffering, so peak volumes are queued instead of breaking the system.
- Let rules and machine learning handle routine matches and escalate only true exceptions to people, with a detailed audit trail of who changed what and when.
- One investment bank cut reconciliation time from 44 hours to under 45 minutes within six months, reducing manual errors by 70% and related operating costs by 40%.
- A $50 billion asset manager shortened its daily regulatory reporting cycle from six hours to 90 minutes and raised accuracy from 96% to 99.8%.

### [Why You Don’t Need That New Library: Sticking to Fundamentals](https://www.conf42.com/Chaos_Engineering_2025_Denis_Ermakov_library_fundamentals_need)

By Denis Ermakov.

- Before adopting a library, separate sunk costs, the code you must write anyway, from the true cost of building the alternative yourself.
- NextAuth.js weighs about 800 KB across some 500 files, yet credential-based login and background access token refresh still had to be written by hand.
- A custom Next.js auth layer with JWT session functions, a context provider and middleware came to about 9.5 KB in three files.
- Reach for an external library only when time is short, the problem is truly complex such as WebRTC, or building it is far more expensive, and count update and breaking-change costs too.
- Once a month, pick one library in the project, estimate the cost of replacing it, and remove it if the alternative is cheap, as was done by swapping Axios for a small fetch wrapper.

### [Revolutionizing SAP SRM Performance: A Chaos-Resilient Migration Framework](https://www.conf42.com/Chaos_Engineering_2025_Gopikrishna_Yeturi_performance_migration_framework)

By Gopikrishna Yeturi.

- A homogeneous SAP SRM migration using HANA backup and restore with full snapshots and incremental backups kept downtime to about 3.5 hours.
- Using SAP Software Provisioning Manager (SWPM) 1.0 with automated validation cut deployment time by 35% with zero critical incidents.
- HANA column storage and parallel processing made complex queries run 5x faster while compression reduced storage needs by 60%.
- IIS thread tuning, caching and HTTP compression cut average page load time from 2.8 to 0.9 seconds and bandwidth use by 45%.
- Automated checksums verified over 2 million records during the migration, keeping a full audit trail and complete data accuracy.

### [Transforming Enterprise Operations: Optimizing Mission-Critical SAP Workloads on Microsoft Azure for Scalability and Efficiency](https://www.conf42.com/Chaos_Engineering_2025_Lurduma_Reddy_Thirumala_Reddy_operations_workloads_scalability)

By Lurduma Reddy Thirumala Reddy.

- Azure M-series virtual machines are built for memory-intensive workloads such as SAP HANA.
- Consumption-based pricing with automated scaling covers month-end and year-end peaks that need extra CPU and memory without permanent over-provisioning.
- Azure Hybrid Benefit and consolidated billing can save 30 to 40% on software licensing for SAP landscapes.
- Microsoft Entra ID gives single sign-on and centralized identity governance across the SAP ecosystem, while Azure Integration Services connects SAP to other enterprise apps.
- Plan the move with a tailored cloud roadmap and a migration timeline that includes milestones, risk mitigation, testing protocols and business continuity measures.

### [Real-Time Personalization at Scale: Neural Ranking Systems and Operational Breakthroughs](https://www.conf42.com/Chaos_Engineering_2025_Vedant_Agarwal_personalization_ranking_systems)

By Vedant Agarwal.

- A two-tier ranking architecture separates fast L1 candidate generation from precise L2 re-ranking, so speed and personalization can be optimized independently.
- L1 projects users and items into a shared embedding space and uses approximate nearest neighbour search to retrieve candidates from over a million items in under 10 milliseconds.
- L2 re-ranks with sequence models such as LSTMs or transformers, using attention to weight recent clicks above older history, which can lift click-through rates by about 20 percent.
- Optimized inference with asynchronous processing and caching can bring end-to-end latency from around 70 ms down to 45 ms, inside a sub-50 ms budget.
- Kafka and Apache Flink feed live clicks into dynamic features, while scheduled retraining counters model drift and canary, blue-green and A/B rollouts ship model updates without downtime.

### [Empowering IoT and 5G with Software-Defined Networking: A Blueprint for Agility, Scalability, and Intelligence](https://www.conf42.com/Chaos_Engineering_2025_Sai_Charan_Madugula_iot_networking_agility)

By Sai Charan Madugula.

- Software-defined networking separates the control plane, which decides how traffic is routed, from the data plane that forwards it, so a central controller can manage and automate the whole network.
- 5G network slicing with SDN carves out virtual networks per use case: ultra-reliable low-latency links for autonomous vehicles, enhanced broadband for 4K video, and massive IoT slices for smart meters.
- SDN-driven traffic management in smart cities can cut congestion by up to 30 percent, and predictive maintenance in industrial IoT can roughly halve equipment downtime.
- Large SDN deployments need distributed controllers and a hierarchical architecture to scale, plus compatibility strategies for integrating legacy hardware networks.
- Edge computing, open protocols such as OpenFlow, and security embedded into the SDN layer are the three main levers for a resilient, interoperable deployment.

### [Chaos Engineering in Mobile Apps: Building Resilient Systems Through Controlled Failure](https://www.conf42.com/Chaos_Engineering_2025_Jaspreet_Kumar_mobile_apps)

By Jaspreet Kumar.

- 53% of users abandon apps that take over 3 seconds to load, and every 100 ms of extra load time can cut conversion rates by 7%.
- Shrink app size by compressing assets, optimizing images and splitting code, which can make initial downloads 40 to 60% faster.
- Client-side caching with service workers and local storage reduces API calls, enables offline use and can cut server load by up to 70%.
- Track cold and warm launch times, API latency, frame rates and crash frequency with APM tools such as Firebase Performance Monitoring or New Relic.
- Run A/B tests on two or three variations at a time, measuring load time and memory use, so each optimization cycle compounds measurable gains.

### [Chaos Engineering Meets AI: Exploring Resilience, Generative Models, and Security in a Rapidly Evolving Landscape](https://www.conf42.com/Chaos_Engineering_2025_Chirag_Gajiwala_resilience_models_security)

By Chirag Gajiwala.

- Reinforcement learning improves a model through rewards and trial and error, which suits adaptive systems that must learn from failures.
- Transformers process sequences in parallel through multi-head attention in an encoder and decoder, which uses GPUs efficiently and scales better than CNNs or RNNs.
- TimeGPT from Nixtla is a pretrained transformer for time series forecasting that needs only a client, an API key and a data frame to produce forecasts.
- Variational autoencoders and recurrent neural networks help detect security anomalies, but their results should be compared against existing SIEM tools such as Splunk before relying on them.
- Before deploying AI models in security, work with compliance and data governance teams to make sure the models do not touch customer data or change the environment.

### [Chaos-Driven Cloud Security: Building Resilient Defense Systems Through Controlled Failure](https://www.conf42.com/Chaos_Engineering_2025_Sandeep_Batchu_security_cloud_defense)

By Sandeep Batchu.

- Perimeter-based security no longer holds in the cloud; zero trust verifies every user, device and application continuously, and adopters report around a 60 percent drop in security incidents.
- Strong multi-factor authentication combining biometrics, hardware tokens or time-based codes is linked to 99 percent fewer account compromises.
- Granular IAM with role-based permissions, just-in-time access and automated privilege management builds a tight perimeter around critical assets.
- Microsegmentation applies security policies at the workload level, shrinking the attack surface and cutting off lateral movement after a breach.
- AI-driven behaviour analytics can detect threats far faster than manual review and reduce false positives by about 76 percent, letting teams focus on genuine attacks.

### [Transforming Multi-Cloud Security: DevSecOps Strategies for Resilient and Compliant Operations](https://www.conf42.com/Chaos_Engineering_2025_Vamsi_Anumolu_security_devsecops_operations)

By Vamsi Anumolu.

- Shift security left by scanning code during development instead of just before release, when there is too little time left to fix vulnerabilities.
- Policy as code turns security requirements into executable checks that enforce the same standards across AWS, Azure and Google Cloud without manual errors.
- Embed SAST, DAST and container scanning as pipeline stages that run before any deployment; adopters report around 40 percent fewer compliance violations.
- Counter multi-cloud challenges with platform-independent architectures and standard APIs against lock-in, a unified security framework across providers, and governance that enforces GDPR and HIPAA automatically.
- Core tooling is cloud security posture management for misconfiguration detection, a SIEM to correlate events across clouds, and runtime protection for Docker and Kubernetes workloads.

### [Transforming Financial Workflows: Harnessing Automation in Multi-Cloud Ecosystems](https://www.conf42.com/Chaos_Engineering_2025_Naveen_Gowda_financial_automation_ecosystems)

By Naveen Gowda.

- Sync tax rates, product categories and exemptions in real time between Salesforce, NetSuite and Avalara through an iPaaS layer instead of entering them by hand.
- An ETL pipeline that loads Salesforce and NetSuite data into a central warehouse and compares it with SQL and Python resolved thousands of invoice mismatches in two hours instead of 10 to 15 days.
- In an API-led flow, an invoice created in Salesforce triggers one call to NetSuite to update the financials and another to Avalara to calculate the right tax.
- Spreading workloads across cloud providers with API-led failover keeps financial workflows running when one provider has an outage.
- Automation cut manual effort by 50%, reached 98% tax accuracy and sped up revenue recognition by 30%, following a 90-day plan of audit, real-time tax sync, then multi-cloud resilience.

## Conf42 DevOps 2025 (2025-01-23)

### [Revolutionizing DB OPS with Rapydo](https://www.conf42.com/DevOps_2025_Matan_Nataf_db_ops_rapydo)

By Matan Nataf.

- Applications in the cloud can autoscale 1000x, but a relational database stays a single shared-everything component, so fleets of MySQL and Postgres instances become the bottleneck.
- Per-instance tools like RDS Performance Insights keep teams reactive across thousands of databases; a fleet-wide view of slow queries, CPU, connections, locks and deadlocks is needed.
- Modern database operations rest on three pillars: observability across the fleet, resiliency guardrails that need no code changes, and keeping database cost from tracking CPU spikes.
- Killing a runaway query only helps briefly when the application resends it; a proxy-level throttling rule that limits the query to two parallel runs stopped the CPU and connection exhaustion.
- Query caching with table-based invalidation can offload repetitive reads safely, but it does not suit queries that use the current date, where throttling is the better guardrail.

### [Culture is Still a Challenge](https://www.conf42.com/DevOps_2025_Mandi_Walls_culture_challenges_devops)

By Mandi Walls.

- Culture shows in what an organization rewards, tolerates and punishes, and McKinsey found that about 70% of change initiatives fail, 70% of those for cultural reasons.
- At the Battle of Crecy the French had no cultural scaffolding to adapt when the Welsh longbow changed the rules, a reminder that rigid cultures fail when circumstances shift.
- Edgar Schein's model splits culture into basic assumptions, stated values and visible artifacts, and occupational cultures such as software engineering can outweigh the organizational one.
- The Westrum model of pathological, bureaucratic and generative cultures gives individual contributors concrete moves: bridge to other teams, share postmortems and treat failure as inquiry.
- Technical teams tend to reach for tools, but the C in CALMS is the hardest part; improving the microculture of a team or a group of related teams is far more achievable than changing a whole company.

### [Mastering Cloud and Serverless Automation: The SDET’s Guide to Success](https://www.conf42.com/DevOps_2025_Saili_Maliye_serverless_automation_success)

By Saili Maliye.

- Validate infrastructure as code before deployment with Terratest, lint it with Checkov for security standards, and check regularly for configuration drift.
- Layer serverless API tests from functional checks to integration, contract testing, fault injection, security checks and OpenAPI schema validation, using tools like Rest Assured or Karate.
- Performance tests for serverless must cover cold starts, concurrency limits and scaling under sudden spikes, using tools like Gatling, JMeter, Artillery or AWS X-Ray inside CI/CD.
- Automate environment cleanup with scripts, lifecycle policies and resource tagging so unused cloud resources do not pile up cost after test runs.
- Mitigate cold starts with warm-up scripts or caching, and use ephemeral infrastructure from Terraform or CloudFormation to keep test environments consistent.

### [Secure Integration of Private Testing Infrastructure with Public GitHub Repositories](https://www.conf42.com/DevOps_2025_Bianca_Popu_github_infrastructure_testing)

By Bianca Popu.

- Self-hosted CI such as Jenkins is still needed when artifacts are too large for cloud limits, builds need licensed third-party tools, or builds are too resource-intensive for hosted runners.
- A firewall blocks GitHub webhooks from reaching a private Jenkins server, so an ngrok tunnel with end-to-end encryption can forward webhook events without opening the firewall.
- The Jenkins GitHub plugin handles push events at the github-webhook endpoint, the GitHub Pull Request Builder plugin handles PR and comment events, and the Generic Webhook Trigger plugin accepts any HTTP request.
- Never let the commit status link point at the Jenkins server, since it can expose a private IP or require anonymous read access; publish sanitized results as a Markdown gist via the GitHub CLI instead.
- Use a dedicated bot account with read and write rights to post commit statuses, so every commit and pull request carries test results from the same controlled environment.

### [DevOps Test Management Strategies](https://www.conf42.com/DevOps_2025_Clara_Ramos_Gonzalez_test_management_strategies)

By Clara Ramos Gonzalez.

- Write test plans at three levels: an organizational plan for shared tools, compliance and quality goals, a project plan for scope, test cases and risks, and an SDLC plan tying test activities to each DevOps phase.
- The organizational and SDLC test plans can be reused across projects, while the project-level plan is unique and builds on the organizational standards.
- Shift-left testing starts with static testing, using tools such as SonarQube and peer reviews of requirements, code and test scripts, since a defect fixed in development is about 15 times cheaper than in production.
- In risk-based testing, set each risk level by combining likelihood and impact, so a low-likelihood but critical-impact risk is still rated high, and identify risks through stakeholder workshops and interviews.
- Run tests depth-first in strict descending risk order for robustness, then switch to breadth-first, the highest-risk script per feature, when time or budget runs short.

### [Leveraging AI in DevOps: Next-Generation Strategies for Enhanced Efficiency and Innovation](https://www.conf42.com/DevOps_2025_Alejandro_Mercado_ai_devops_efficiency)

By Alejandro Mercado.

- Every phase of the DevOps loop, from plan and code to deploy, operate and monitor, now has open source or commercial AI tools that act as an assistant rather than a replacement for engineers.
- AIOps uses correlation across logs and metrics to spot failure patterns such as rising resource use or latency and find the root cause before users notice an outage.
- An experimental Alexa skill integrated voice control with Kubernetes management, allowing hands-free cluster creation, deletion and node failure alerts.
- Gartner studies cited report AI in DevOps cutting mean time to recovery by about 25% and raising deployment frequency by about 30%.
- AI adoption brings hallucinations and depends on data quality, so expect a long journey of experimentation and treat DevOps maturity as ongoing rather than a one-off automation project.

### [AI in the Machine Room: How Smart Algorithms Transformed Our Data Center Operations](https://www.conf42.com/DevOps_2025_Ashok_Jonnalagadda_ai_datacenter_operations)

By Ashok Jonnalagadda.

- AI and ML predictive maintenance cut critical equipment failures by 47%, giving 72 hours of warning with 96% prediction accuracy.
- AI-driven resource optimization improved utilization by 31%, letting the data centers handle 40% more workloads without new hardware, while load balancing cut latency by 38%.
- Smart thermal management that optimizes airflow in real time raised cooling efficiency by 42% and brought PUE below 1.25, with 23% lower cooling costs.
- A deep learning security framework reached 98.5% threat detection accuracy with 0.08% false positives and cut incident response from five minutes to 45 seconds.
- Capacity planning ran four steps: collect real-time server metrics, analyse over 500 million data points with ML, forecast 12 months ahead with 96% accuracy, then scale infrastructure automatically.

### [Optimizing Real-Time IP Monitoring with Human-Assisted AI: Transforming DevOps for Precision and Scalability](https://www.conf42.com/DevOps_2025_Hemang_Shah_ai_monitoring_devops)

By Hemang Shah.

- Embedding-based search with models such as CLIP finds semantically similar images and text far better than keyword search for spotting IP infringement.
- BERT and RoBERTa disambiguate trademarks in text, YOLO and vision transformers detect unauthorized logos in images, but models fail on brands they were never trained on and LLMs can hallucinate.
- In active learning, domain experts review model outputs before action and their labels become a golden dataset to fine-tune the next model version, improving precision about 20% and recall about 25%.
- Scale the human side by automating decisions in categories where the model is already accurate and routing only low-confidence categories to prioritized human review, offloading 40% of work at about 95% precision.
- Run the ML side on auto-scaling cloud compute and store audit data in a cloud NoSQL database wired straight into the retraining pipeline.

### [Integrating Generative AI into Cloud-Native DevOps](https://www.conf42.com/DevOps_2025_Sai_Sandeep_Ogety_ai_cloud_devops)

By Sai Sandeep Ogety.

- Generative AI eases modern DevOps pressures: fast-moving technology, growing application complexity, shorter delivery cycles and rising security and compliance demands.
- Tools like GitHub Copilot complete code, generate whole functions from prompts and suggest refactorings, freeing developers to focus on business logic and reducing technical debt.
- In CI/CD, AI can generate tests for broader coverage, analyze performance data to recommend deployment and scaling strategies, and predict failures before they happen.
- AI-driven monitoring detects anomalies and bottlenecks early and can draft root cause analyses after an outage, cutting troubleshooting time.
- Adopting AI in DevOps requires governance: responsible data handling for compliance, mitigating model bias, and transparency to keep trust and accountability.

### [AskDataAI: Democratizing Enterprise Data Access Through Context-Aware AI Agents](https://www.conf42.com/DevOps_2025_Praveen_Payili_ai_data_enterprise)

By Praveen Payili.

- AskDataAI gives 15,000+ DoorDash employees a natural-language interface to enterprise data, with context-aware agents specialized for different data domains.
- A hybrid search combining Qdrant vector search with traditional search raised accuracy by 20%, and reciprocal rank fusion re-ranking on popularity and certification improved relevance by 40%.
- Qdrant JSON filtering restricts each team agent to its own datasets, for example only finance data for the finance assistant, alongside role-based access control.
- Caching prompt responses cut latency and LLM cost for repeated questions, and limiting chat history to eight turns or the token limit kept latency and cost down.
- Thread-safe logging with user ID propagation gives full traceability of every request, supporting auditing and compliance for AI data access.

### [Building Trust in Generative AI: Accuracy Evaluation and Automation](https://www.conf42.com/DevOps_2025_Nirhoshan_Sivaroopan_ai_accuracy_trust)

By Nirhoshan Sivaroopan.

- Every change to an AI feature should pass an automated accuracy evaluation in addition to code review and unit tests, so a set accuracy level is kept before it reaches production.
- With the Ragas library, evaluate a RAG retriever with context recall and context precision, and the generator with faithfulness and answer semantic similarity.
- Low context precision means the most relevant document is not ranked first; adding a re-ranker or changing the indexing or search strategy can fix it.
- Run the evaluation in a GitHub Actions workflow on each pull request, check each metric against its own threshold, and publish an accuracy CSV to inspect which questions failed.
- Results depend on a test set covering easy, hard and combined questions with carefully written ground truth, and LLM-based metrics add API cost and small run-to-run variation.

### [AI-Powered Cloud Architectures: Redefining Cost Optimization and Operational Excellence in DevOps](https://www.conf42.com/DevOps_2025_Babita_Kumari_ai_cloud_devops)

By Babita Kumari.

- AI-driven predictive resource management reaches up to 91% allocation accuracy, and ML-based automated scaling during peak use improves efficiency by 67%.
- Multi-cloud frameworks put most workloads on public clouds such as Azure and AWS for scale and uptime, while private clouds hold credit-sensitive data for compliance and control.
- A modern cloud architecture has four layers: data processing, AI and ML integration, a zero trust security framework, and real-time monitoring and analytics.
- A global manufacturer losing 12.3 million dollars a year to supply chain inefficiency used AI predictive analytics and real-time monitoring to cut downtime by 47% and save 4.2 million annually.
- Assess infrastructure regularly, migrate workloads gradually to reduce risk, and track clear KPIs such as cost reduction, reliability and uptime.

### [Money-saving tips for the frugal serverless developer](https://www.conf42.com/DevOps_2025_Yan_Cui_serverless_saving_tips)

By Yan Cui.

- Set up AWS billing alarms first: a one-line change that broke secret caching made Lambda call Secrets Manager on every invocation, and the alarm caught it within days.
- Cut CloudWatch Logs costs with structured logging at info level in production, sampling around 5 to 10 percent of debug logs, and retention of 7 to 30 days instead of never expire.
- Lambda unlocks a second CPU core at about 1.8 GB and has six at 10 GB, so single-threaded Node.js code gains nothing from maximum memory; right-size with Lambda Power Tuning.
- Synchronous Lambda-to-Lambda calls pay for two functions at once; merge them inside one service and expose an HTTP API across service boundaries instead.
- Request-priced services like EventBridge or API Gateway win at low throughput, while uptime-priced ones like Kinesis or ALB get cheaper at thousands of requests per second.

### [Scaling DevOps Infrastructure: Lessons from HPC Architecture for Cloud-Native Performance and Efficiency](https://www.conf42.com/DevOps_2025_FNU_Parshant_devops_cloud_performance)

By FNU Parshant.

- HPC interconnects have moved from about 100 Gbps with millisecond-scale latency to 400 Gbps with sub-microsecond latency, a fourfold bandwidth gain that cuts large AI model training from weeks to days.
- Low-power SoC designs can save up to 75% power versus traditional architectures, as with AWS Graviton processors, while integrating CPUs, GPUs and FPGAs on one chip.
- Advanced packaging such as 3D stacking, used in HBM memory on NVIDIA GPUs, and chiplet designs like AMD Ryzen give about 40% improvement over conventional 2D designs.
- Next-generation HPC targets exascale performance within a power envelope under 30 megawatts, exemplified by Frontier and the Arm-based Fugaku.
- Key open challenges are thermal management, where liquid immersion cooling cuts power use by up to 30%, interconnects beyond 1 Tbps via silicon photonics, and software such as CUDA and ROCm for heterogeneous hardware.

### [Impostor syndrome in Tech](https://www.conf42.com/DevOps_2025_Pawel_Zajaczkowski_tech_impostor_syndrome)

By Pawel Zajaczkowski.

- Impostor syndrome, first described by Pauline Clance and Suzanne Imes in the late 1970s, is a lasting belief that you do not deserve your role despite clear evidence of competence, and it affects 50 to 90% of people.
- The impostor cycle runs from anxiety to over-preparation or procrastination, then success that gets explained away as luck or extra hours, reinforcing the feeling each time.
- IT magnifies it because the work is intangible, the field grows faster than anyone can learn, and half of developers have less than five years of experience.
- Compare yourself only with your own earlier snapshots, since others show only their public state, and keep a written list of achievements to reread on bad days.
- Team leads can normalize imperfection by sharing their own mistakes, and the 20-question Clance IP scale offers a way to measure impostor feelings over time.

### [The power of quiet engineers](https://www.conf42.com/DevOps_2025_Tomasz_Manugiewicz_engineers_power_quiet)

By Tomasz Manugiewicz.

- Carl Jung described introversion and extroversion as attitudes on a continuum, so most engineers are ambiverts who shift along the spectrum depending on the situation.
- Jonathan Cheek's four types of introversion, social, thinking, restrained and anxious, help quiet engineers see which situations drain them and how to stretch step by step.
- Quiet engineers bring deep technical focus, high code quality, persistence on hard bugs and thoughtful leadership that grants autonomy instead of micromanaging.
- Before big meetings, protect mental energy, arrive early, plan an exit strategy, skip coffee and prepare a few conversation openers to make socializing easier.
- Leaders should name quiet team members' strengths in calibrations, offer private workspace and multiple channels like Slack, email and pull requests, and value quality over speed.

### [Architecting Real-Time Analytics: Building Scalable Data Pipelines for Customer Experience Excellence](https://www.conf42.com/DevOps_2025_Amarnath_Immadisetty_analytics_data_customer)

By Amarnath Immadisetty.

- A real-time analytics pipeline has five parts: continuous data collection, processing, storage, delivery, and monitoring and resilience built into every component.
- Processing cleans duplicates and incomplete records, transforms raw clickstreams into usable aggregates such as most-clicked products in 10 minutes, and feeds ML models; Apache Flink and Apache Spark handle over a million events per second.
- Match storage to access pattern: Redis or Memcached for instant recommendations, NoSQL such as Cassandra or DynamoDB for large-scale data, InfluxDB or TimescaleDB for time series, and Amazon S3 or HDFS data lakes for history.
- An end-to-end recommendation flow sends search events to a Kafka topic, processes them with Apache Flink, stores results in DynamoDB for millisecond delivery, and monitors the whole pipeline with Prometheus.
- AI sentiment analysis on support tickets and chats was cited as speeding customer support request handling by 67% and reaching 90% first-contact resolution.

### [Bring your DataOps to the Data Lakehouse: What are the benefits and how to navigate the common challenges](https://www.conf42.com/DevOps_2025_Jorge_LoaicigaRodriguez_dataops_lakehouse_challenges)

By Jorge Loaiciga-Rodriguez.

- Keeping all data in a single lake removes the hard copies between workflow steps and makes centralized metadata, orchestration, monitoring and access control possible.
- Open table formats such as Iceberg or Delta Lake avoid vendor lock-in, perform well thanks to their binary layout and support ACID reads and writes.
- Refining raw data through small, well-defined staging, intermediate and curated stages makes failures easy to locate, with dbt orchestrating the dependencies between models.
- Instead of separate dev, test and prod copies, treat every table as production and roll out changes as versioned models (V2), communicating deprecations to downstream consumers.
- Wide tables in the warehouse are intuitive for analysts and can query faster than joins, but need catalog, glossary and lineage metadata so duplicated metrics stay understandable.

### [Modern Data Warehousing in Banking: How Smart Architecture Drives 60% Faster Analytics](https://www.conf42.com/DevOps_2025_Bharath_Gaddam_data_banking_analytics)

By Bharath Gaddam.

- Banking data warehouses evolved from 1990s batch reporting repositories, through 2000s BI-driven risk modeling, to today's hybrid cloud platforms with real-time analytics.
- A financial data warehouse ingests transaction systems, market feeds and regulatory platforms into a staging area for validation and cleansing, then loads a core warehouse modelled with star or snowflake schemas.
- End-to-end data lineage, role-based access, encryption and automated validation support compliance with Basel III, Dodd-Frank, SOX and GDPR.
- Modern warehouses let banks produce reports 40 to 60% faster and cut reconciliation effort by about 30%, but initial deployments cost 5 to 50 million dollars.
- Schema design should handle slowly changing dimensions and clear grain, with indexing and partitioning to keep query latency low on high-volume financial data.

### [Refining the Release Strategy of a Custom Linux Distro](https://www.conf42.com/DevOps_2025_Andreea_Andrisan_linux_distro_release)

By Andreea Andrisan.

- The old Kuiper Linux release built every software component during image creation and shipped them only inside the image, so a bug in one component delayed the whole release.
- A dedicated next-stable branch cut from master for each release lets the team stabilize and test while master keeps taking features, with fixes pushed to both branches.
- Breaking the monolith into independent components released as Debian packages in a Linux package repository lets each one ship on its own schedule and makes install and rollback easy.
- A modular configuration file lets users build custom images by choosing only the components and versions they need, plus a script to add other compatible tools.
- Moving CI from Jenkins to GitHub Actions made build logs public, published fresh images on every merge, added 64-bit and basic or full builds, and used PR templates and code owners for reviews.

### [Unlocking Efficiency: Sharded Synchronization in High-Frequency Write-Heavy Systems](https://www.conf42.com/DevOps_2025_Aleksander_Iskhakov_sharded_synchronization)

By Aleksander Iskhakov.

- A single std::mutex around a shared container serialises all operations, so under heavy load threads in the pool spend more and more time waiting for the lock.
- A readers-writer lock using std::shared_mutex with std::shared_lock lets reads run concurrently, which works well for read-heavy workloads but brings no benefit when writes dominate.
- For write-heavy caches keyed by user ID, split the container into a fixed number of shards, each with its own mutex, and route keys with a modulo function to spread active users evenly.
- The shard array itself needs no extra synchronization because the shard maps always stay at the same addresses; only each shard needs its own lock.
- Benchmarks showed sharding nearly eliminated lock waiting at about 2,000 writes per second, gains plateaued around the machine's concurrency, and at low load a simple mutex was enough, so avoid premature optimization.

### [Smart Data Pipelines: Revolutionizing Data Engineering with AI Automation](https://www.conf42.com/DevOps_2025_Srinivas_Murri_smart_data_pipelines)

By Srinivas Murri.

- Traditional pipelines break on basic issues like data type mismatches against the schema, which once meant hours of manual debugging and constant firefighting.
- ML-driven pipelines flag data quality anomalies in real time and learn from manual corrections, so the same failure is handled automatically next time.
- AI-managed pipelines scale ingestion resources automatically during unpredictable spikes such as Black Friday or Boxing Day sales, avoiding manual capacity guesses.
- NLP lets pipelines repair messy records, for example filling a missing city from the postcode or correcting a misspelled name based on learned patterns.
- Adopt AI in data engineering by assessing current pain points and ROI, choosing tools that fit the architecture, starting with a small project and iterating.

### [Combatting Antibiotic Resistance in UTI Treatment: Phase 3 Insights on Sulopenem vs. Ciprofloxacin](https://www.conf42.com/DevOps_2025_Karthik_Akinapelli_antibiotic_treatment_resistance)

By Karthik Akinapelli.

- In a phase 3 double-blind trial of 1,672 women with uncomplicated UTIs, a five-day course of oral sulopenem was compared with a three-day course of ciprofloxacin.
- E. coli caused about 85% of infections, 27% of them were not susceptible to ciprofloxacin, and around 13.5% of all isolates produced ESBL.
- Against ciprofloxacin-resistant pathogens, sulopenem was clearly superior, with an 83% clinical response at day 12 versus 62.6% for ciprofloxacin.
- After ciprofloxacin, 41.7% of initially susceptible pathogens developed resistance, while sulopenem MIC distributions stayed stable, pointing to a low risk of resistance.
- Empiric ciprofloxacin should be avoided where local resistance exceeds 10%, weighed against sulopenem's higher rate of mild, mostly self-resolving diarrhea (12.4% vs 2.5%).

### [DevOps Excellence in Healthcare: Orchestrating a Large-Scale CRM Implementation that Slashed Response Times by 83%](https://www.conf42.com/DevOps_2025_Anirudh_Peri_healthcare_crm_devops)

By Anirudh Peri.

- Across Salesforce Health Cloud implementations studied from 2022 to 2024, patient satisfaction scores rose from 78 to 91 within the first year.
- Care coordination time dropped by 75%, from 48 hours to 12 hours, and response times between providers and patients fell by 83%.
- Comprehensive staff training raised system adoption by 85% within six months, and a phased rollout starting with pilots cut disruption by 75% compared with traditional big-bang methods.
- A 360-degree patient view, automated alerts and reminders for care gaps, secure team messaging and built-in analytics drove the clinical gains.
- Automation reduced operational overhead by 32%, while HIPAA-compliant data management and role-based access controls kept patient data protected.

### [Mastering the Chaos: A DevOps Engineer's Journey to Cost-Effective Cloud Monitoring and Logging](https://www.conf42.com/DevOps_2025_Pradeep_Gaddamidi_cloud_cost_monitoring)

By Pradeep Gaddamidi.

- Check every requirement before picking open source: free Elasticsearch could not send Slack alerts, so a Python script filtered the Kibana server log and posted alerts through a Slack webhook.
- Size hardware per role: Elasticsearch master nodes run fine on small VMs, while data nodes doing heavy indexing and search need high-CPU instances.
- Provision with Terraform and Ansible, deploy Grafana, Prometheus, Mimir and InfluxDB with Helm, and keep Grafana dashboards in Git with CI/CD so they can be recreated anytime.
- At a startup, set up basic alerts before fancy dashboards and start SLIs with saturation (CPU, memory, network) before error rate, availability or throughput.
- Under time pressure, tell management openly when a system is a single point of failure, track toil in tickets, and use blameless postmortems with the five whys.

### [Don't Panic! Effective Incident Response](https://www.conf42.com/DevOps_2025_Daniel_Afonso_incident_response_effective)

By Daniel Afonso.

- Write short, standard definitions of an incident and a major incident, such as any incident needing a coordinated multi-team response, ideally tied to a threshold like 100 errors per minute or 5% of customers affected.
- Monitor business-impact metrics such as orders or stream starts per second rather than host CPU, so incident severity can be judged and incidents triggered automatically.
- Make manual incident triggering easy for everyone, for example with a chat command, then follow a triage, mobilize, resolve and prevent sequence.
- Based on the Incident Command System, the incident commander has final say and needs no technical knowledge, supported by a scribe, a deputy, internal and customer liaisons, and subject matter experts.
- Practise with low-severity incidents treated as major or Failure Friday drills, use checklists, send internal updates every 30 minutes, and handle executive swoops by asking whether they wish to take command.

### [Shaping the Future of System Resilience: A DevOps Journey into Advanced Site Reliability Engineering](https://www.conf42.com/DevOps_2025_Nagarjuna_Malladi_devops_resilience_engineering)

By Nagarjuna Malladi.

- In most large organizations engineers own both DevOps and SRE work: building CI/CD pipelines, deploying, then monitoring CPU, memory and disk of what they shipped.
- Kubernetes keeps applications available during deployments by rolling pods one by one, while Terraform, Ansible or CloudFormation remove error-prone manual server changes.
- Prometheus exporters can monitor URLs, certificate expiry, services and system performance, with Grafana visualizing the data and sending alerts to Slack, Webex, email or ticketing tools.
- Capacity planning based on historical data doubles as cost management, answering why CPU or storage is scaling and where resources can be reused.
- Automated remediation, such as restarting a full database while saving its error logs for later debugging, keeps services running until engineers fix the root cause.

### [DevSecOps at Scale: Multi-Agent System for Automating Build Failures with LLMs in Large Enterprise IT Ecosystems](https://www.conf42.com/DevOps_2025_Rajeshwari_Ganesan_Chidambaram_Ganapathy_Sundaram_devsecops_automation_systems)

By Rajeshwari Ganesan & Chidambaram Ganapathy Sundaram.

- Five years of build logs, around 500,000 across 100 applications, yielded about 10,000 failure logs that were stripped of PII and turned into an evaluation dataset.
- The approach evolved from prompt engineering on GPT-3.5 to RAG, then to a multi-agent system with an orchestrator and a build agent split into log analysis, diagnosis, resolution and notification sub-agents.
- Changing models breaks prompts: moving to a cheaper GPT-4o mini dropped accuracy until prompts were reworked, so an LLM hub for model swapping and prompt evaluation is essential.
- Human evaluation does not scale, so an evaluation chassis using an LLM as judge scores outputs with supporting evidence; a model's ability to judge correlates with its ability to solve the task.
- Across 100 applications from January to September 2024, mean time to resolve dropped from about 4 hours to 2.2 hours, resolution quality rose about 30% and cost fell 25%.

### [Leveraging LLMs in DevOps](https://www.conf42.com/DevOps_2025_Ajay_Krishnan_Prabhakaran_llms_devops_strategies)

By Ajay Krishnan Prabhakaran.

- LLMs fit every DevOps phase: analysing historical data during planning, generating and reviewing code while coding, and automating test runs and deployments.
- LLMs can generate infrastructure as code templates for Terraform and Ansible across AWS, Azure and GCP, making provisioning consistent and repeatable across environments.
- Beyond writing code, LLMs can translate code between languages, produce boilerplate, and generate unit and integration tests to reduce bugs reaching production.
- Analysing logs and metrics with LLMs enables predictive maintenance, flagging likely issues before they cause downtime.
- An LLM-backed chatbot or knowledge base answers questions about code, systems and processes and keeps documentation current, which speeds onboarding and bridges dev and ops teams.

### [AI-Powered Fraud Detection: Revolutionizing Financial Security with Advanced Machine Learning Techniques](https://www.conf42.com/DevOps_2025_Vinod_Upputuri_ai_fraud_machine)

By Vinod Upputuri.

- AI-powered fraud detection reaches about 97 percent accuracy while cutting false positives by 63 percent, protecting both revenue and customer trust.
- Supervised learning on labeled history catches known fraud patterns in real time, while unsupervised learning flags new tactics, improving fraud identification by 42 percent.
- A real-time prevention system processes 100k transactions per second and scores each one in under 50 milliseconds, running around the clock.
- Behavioral biometrics such as typing rhythm and mouse movement, combined with device fingerprinting, reduce account takeover attempts by 89 percent.
- NLP models scanning a million daily interactions for urgency cues and requests for personal data block about 98 percent of phishing attempts.

### [Kubernetes Minus the Blind Spots](https://www.conf42.com/DevOps_2025_Amir_Krayden_kubernetes_blind_spots)

By Amir Krayden.

- Kubernetes troubleshooting is hard because the line between application and infrastructure issues blurs, pods are ephemeral, networking abstractions hide traffic, and noisy neighbours distort metrics.
- Metrics lack context, logs are fragmented across components, and traces need instrumentation that legacy code rarely gets, so each alone leaves blind spots in distributed systems.
- Real-time topology maps clusters, namespaces, pods, services and the APIs between them continuously, mirroring how engineers backtrace an error from the failing API to its root cause.
- eBPF runs safe instrumentation in the Linux kernel to trace network sessions, kernel calls and application calls with low overhead, making it a natural source for building real-time topology.
- Avoid incomplete instrumentation and stale maps, enrich the topology with Kubernetes labels, events and config maps, and start with the 20% of components that matter most before expanding.

### [15 NGINX Metrics to Monitor](https://www.conf42.com/DevOps_2025_Dave_McAllister_nginx_metrics_monitor)

By Dave McAllister.

- NGINX Open Source exposes eight metrics plus a health check through the stub_status module enabled with one line in nginx.conf, while NGINX Plus adds an API with around 130 metrics.
- Core NGINX metrics to watch include active connections, request rate, request and upstream response time, 4xx and 5xx error rates, SSL handshake time, bytes sent, blocked requests and cache hit ratio.
- A sudden spike in active connections may be a traffic surge or a DDoS attack, so cross-check 403 and 404 rates; a gradual rise usually signals growth that needs capacity planning.
- A tenfold jump in blocked requests usually means an attack or a recent firewall or WAF change causing false positives, while erratic blocked counts suggest intermittent probing by bots or scripts.
- The native OpenTelemetry module for NGINX costs about 10% request performance versus about 50% for older modules, and the NGINX Prometheus Exporter makes metrics scrapeable by Prometheus.

### [The future of Observability - the next 10 years](https://www.conf42.com/DevOps_2025_Shyam_Sreevalsan_observability_future_years)

By Shyam Sreevalsan.

- Observability problems fall into three overlapping traps: too little visibility, stacks that grow too complex to maintain, and platforms too expensive for smaller teams.
- A new observability equation replaces metrics, logs and traces with data, context and intelligence, where rich metadata like anomaly flags and deployment events tells the story.
- High fidelity data means collecting every metric at one-second resolution without artificial limits on samples or retention, catching micro spikes that 60-second sampling misses.
- Centralized observability creates a single point of failure plus egress and storage costs, while a distributed architecture can cut data transfer costs by up to 90 percent.
- Specialized AI agents for reasoning, memory, planning and RAG-based runbooks will drive a new KPI: the share of routine incidents resolved without human intervention.

### [Serverless Workflow Orchestration on AWS](https://www.conf42.com/DevOps_2025_Bharat_Vishal_Tiwary_aws_serverless_workflow)

By Bharat Vishal Tiwary.

- Orchestration uses a central service to coordinate microservices with explicit control and centralized error handling, while choreography relies on an event broker and needs distributed error handling.
- AWS Step Functions Standard workflows run up to a year with exactly-once execution for long, non-idempotent flows like human approvals; Express workflows run up to five minutes at high volume for idempotent tasks.
- Combine both workflow types: a Standard parent can call Express children synchronously, but an Express workflow cannot start a Standard one.
- Amazon States Language sets no default timeout, so add TimeoutSeconds, use HeartbeatSeconds for task-token callbacks, and split errors into retriable and non-retriable categories.
- Pass large payloads as S3 ARNs instead of inline data, keep Lambda tasks idempotent, and watch CloudWatch metrics such as throttled transitions, execution duration and task failures.

### [AI-Powered Mobile App Performance: From Data to Delightful User Experiences](https://www.conf42.com/DevOps_2025_Jaspreet_Kumar_ai_mobile_performance)

By Jaspreet Kumar.

- More than half of users are likely to abandon a mobile app that takes over three seconds to load, so aim for about 30% smaller app size and 50% faster loading.
- Shrink apps by compressing images and video, minifying code, auditing redundant libraries and tree shaking unused code.
- Load critical UI within the first second, defer the rest with IntersectionObserver, and use skeleton screens and blur-up images for progressive loading.
- Smart memory and disk caching can cut server requests by up to 40% and load times from 2.5 to 1.5 seconds, while background threads keep the UI at 60 FPS.
- Track startup time, HTTP requests and frame rates with Firebase Performance Monitoring and New Relic, add AI anomaly detection, and validate changes with A/B tests.

### [Scaling: from 0 to 25 million users](https://www.conf42.com/DevOps_2025_Josip_Stuhli_scaling_users_performance)

By Josip Stuhli.

- Varnish in front of the backend gives full-page caching plus request coalescing, so a cache miss under heavy load sends only one request to the origin instead of a stampede.
- Separate the caching layer from the app servers and shard it with consistent hashing across two Varnish layers, so cache capacity grows linearly and hit rates stay high.
- Moving Varnish to rented bare metal cut bandwidth costs about 10x, and moving everything else off AWS still gave roughly a 5x saving while over-provisioning by double.
- Cache-Control headers such as s-maxage, stale-while-revalidate and stale-if-error keep the site up when backends are slow or unhealthy, and small TTL increases cut origin traffic a lot.
- Geo-routed cache servers outside Europe cut Australian latency from about half a second to 80 ms, while Kubernetes with Longhorn volumes provides multi-datacenter resilience on bare metal.

### [Mobile Application Security Assessments Automation with MobSF and Jenkins pipeline](https://www.conf42.com/DevOps_2025_Sheshananda_Reddy_Kandula_mobile_security_automation)

By Sheshananda Reddy Kandula.

- Users now keep 80 to 100 apps installed and teams ship mobile updates monthly, so manual security assessments cannot keep pace without automation.
- The 2024 OWASP Mobile Top 10 highlights improper credential usage, inadequate supply chain security, insecure communication and insecure data storage.
- Running MobSF from its Docker image avoids the Python and Java version struggles of building the open source tool from source.
- MobSF's REST API automates the flow: upload the APK or IPA, take the returned hash, start the scan with it, then fetch the scorecard and PDF report.
- A Jenkins pipeline can trigger MobSF scans on each new build, fail the job on policy violations and email the report for early detection.

### [Environment as a service: unlock innovation and speed up products development](https://www.conf42.com/DevOps_2025_Caio_Medeiros_Pinto_environment_products_innovation)

By Caio Medeiros Pinto.

- Agile, DevOps and platform engineering journeys often optimise only the flow after commit, while teams still wait three to six months for an environment just to start a small proof of concept.
- An environment is everything a team needs to run software: infrastructure and configuration, secrets, promotion processes and standards, permissions, reusable assets and documentation, not just a VM or namespace.
- Make environment costs visible to create shared responsibility, and offer short trial environments that teams can get in minutes or an hour to try a new technology.
- Treat environment as a service as an internal platform product with training, observability, clear SLAs and delivery lead time as a key measure.
- Crossplane can define custom environment APIs across infrastructure providers, Testkube adds on-demand test environments and continuous testing, and OpenCost gives real-time FinOps visibility.

### [Securely Unifying Deployments in an Organization for Increased Governance](https://www.conf42.com/DevOps_2025_Hariharan_Ragothaman_deployments_governance_securely)

By Hariharan Ragothaman.

- Teams deploying their own way to EKS, ECS or homegrown setups left no unified place to set rules or fix vulnerabilities, so the organization moved everyone to one Kubernetes-based DevSecOps deployment flow.
- Supply chain threats include source, dependency and build compromises, malicious code hidden in public ML models, and hallucinated package names that attackers publish for developers to install.
- Shift security left with IDE plugins such as JFrog Xray that flag vulnerable dependencies while coding, plus SAST, DAST and artifact scans in CI.
- In the unified pipeline, Jenkins builds to Artifactory, Xray scans and produces an SBOM, an orchestrator asks an Open Policy Agent compliance service with Rego rules, then commits manifests to a GitOps repo applied by Argo CD or Flux CD.
- Governance needs auditability through immutable logs such as versioned S3, RBAC and IAM ownership, policy enforcement via OPA and Kubernetes admission controllers, centralized logging and continuous review.

### [How to Start a Successful DevSecOps Program](https://www.conf42.com/DevOps_2025_Josh_Hankins_devsecops_program_start)

By Josh Hankins.

- Frame secure coding as a form of code quality and get it written into engineering managers' yearly goals, with sample SMART goals, so DevSecOps becomes a graded priority.
- Secure a separate training budget from finance so neither the security nor the engineering team pays, and gate on-site classes behind a short OWASP prerequisite to find engaged developers.
- Courses on writing secure code, taken asynchronously, worked better than web app pentesting training, because developers should be treated as developers, not pentesters.
- A simple Grafana dashboard of SAST build-breaker compliance, linking each red dial to the tool and to colleagues who fixed similar issues, got 100% of revenue-generating apps compliant in year one.
- Word choice matters: call pipeline checks evaluation points instead of tollgates, and pair them with automated, time-limited exceptions logged in the ticketing system.

### [Threat Modeling in DevOps: A Practical Guide for Developers](https://www.conf42.com/DevOps_2025_Krishna_Chaitanya_Rudraraju_threat_modeling_developers)

By Krishna Chaitanya Rudraraju.

- Threat modeling is a cycle: define security requirements, diagram the system with trust boundaries, identify risks, implement mitigations and validate them with testing.
- The STRIDE framework (spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege) gives developers the right questions to ask about every component.
- Add threat modeling work to the planning phase so time is allocated for it, and automate code and dependency scanning both in the IDE and in the CI/CD build.
- For a React and Node.js e-commerce app, mitigate spoofing with OAuth2, tampering by signing code and Docker images, and API flooding with rate limiting, throttling and autoscaling.
- Microsoft Threat Modeling Tool or the open source Threat Dragon visualize data flows and boundaries, while tools like Snyk or Checkmarx scan for vulnerabilities; start small with critical areas.

### [Beyond the Perimeter: Next-Generation Cloud Security Strategies in an Era of Evolving Threats](https://www.conf42.com/DevOps_2025_Sandeep_Batchu_cloud_security_threats)

By Sandeep Batchu.

- Zero trust treats every user and device as untrusted by default, combining MFA, continuous authentication based on behavior and device health, and adaptive access policies.
- Micro-segmentation with VLANs, software-defined networks and network access controls applies least privilege to data flows and limits lateral movement after a breach.
- Prepare for quantum threats with NIST-approved post-quantum algorithms, hybrid cryptography pairing RSA or ECC with lattice-based schemes, HSM key management and crypto agility.
- Secure serverless with granular IAM per function, API gateways using OAuth, rate limiting and a WAF, and continuous scanning of third-party dependencies.
- Continuous compliance turns regulations into machine-readable rules in infrastructure as code, with real-time monitoring, automated remediation in CI/CD and audit-ready reports.

### [How to hack a cloud production environment with external Terraform manipulation](https://www.conf42.com/DevOps_2025_Uri_Aronovici_cloud_terraform_hack)

By Uri Aronovici.

- HashiCorp's own documentation warns that Terraform providers and modules get full access to variables and state, and Terraform cannot stop a malicious one from exfiltrating data.
- An analysis of 10 widely used providers and modules found critical vulnerabilities in all three tiers, with community providers holding almost 60 percent of them.
- A 2021 Terraform Vault provider CVE left GCE bound labels empty, letting an attacker with a read-only JWT authenticate as admin despite a correct configuration.
- A malicious module can create a normal-looking EC2 instance while hiding a Base64-encoded backdoor in user data, so every third-party module needs code review before use.
- Pin provider versions, track the .terraform.lock.hcl file, enable state locking, use temporary credentials and alert in CloudWatch on any read or write to the state file.

### [Securing Embedded Systems in IoT: A Practical DevOps Approach](https://www.conf42.com/DevOps_2025_Victor_Oriakhi_iot_embedded_devops)

By Victor Oriakhi.

- Embedded IoT devices face risks at three levels: physical hardware tampering, outdated firmware with weak encryption, and interceptable Wi-Fi and Bluetooth protocols.
- Automated security testing in the CI/CD pipeline can simulate attacks on IoT devices to find vulnerabilities before deployment, not after.
- Security belongs in the design stage: TLS-encrypted communication, secure boot so only trusted software starts, and trusted platform modules to protect hardware integrity.
- After deployment, log-based automated alerts and remote firmware patch management keep devices secure without physical intervention.
- Regular threat modeling at every lifecycle stage plus clear, actionable incident response protocols build the user trust that drives IoT adoption.

### [Cloud-Powered Open Banking: Revolutionizing Financial Services with 71% Higher Consumer Engagement and Enhanced Security](https://www.conf42.com/DevOps_2025_Narendra_Bhargav_Boggarapu_cloud_banking_security)

By Narendra Bhargav Boggarapu.

- 87% of financial institutions are implementing or planning open banking, linked to a 71% rise in customer engagement and a 43% drop in customer acquisition costs.
- Cloud platforms securely handle around 2 billion monthly API calls between banks and third parties, extending financial product access to underserved groups by 34%.
- Open banking relies on strong encryption, transparent customer consent and compliance with regulations such as PSD2 to keep customer trust.
- Legacy system integration is handled with middleware, while data privacy rests on encryption and strict access controls.
- Next steps include AI-driven predictive analytics, blockchain for transaction transparency and global API standards for cross-border financial services.

### [Practical Coding Principles for Sustainable Development](https://www.conf42.com/DevOps_2025_Denis_Ermakov_coding_sustainable_development)

By Denis Ermakov.

- Treat coding as communication: the best code is no code, as shown by an auto-updating copyright year that created a bug that never needed to exist.
- Avoid over-engineering CI: a GitHub Actions workflow that recursively reverts and rebuilds commits to find a healthy one risks an infinite loop, when simply fixing the broken commit is enough.
- The best library is no library: formatting a duration with well-named variables replaced Moment.js in the same number of lines and saved about 145 KB of dependency code.
- Encode team agreements as tooling, such as Prettier and ESLint config in the repository, and write a definition of done in the README with coverage targets, documentation and sign-off, then automate it.
- Shorten feedback loops with daily pair or mob programming instead of once-a-day pull request reviews, and adopt a full set of principles plus steady team routines.

### [Isn't Test Automation a Silver Bullet? The most common pitfalls](https://www.conf42.com/DevOps_2025_Mesut_Durukal_agile_automation_test)

By Mesut Durukal.

- Automated tests are not write-once assets: frequent agile changes and A/B or canary deployments returning different results demand continuous maintenance and more robust assertions.
- When a feature depends on a subsystem you cannot control, ask developers for test-only APIs or interfaces to trigger the condition, or use mocks and simulators for hardware and integrations.
- Automation is the baseline but never yields bug-free software; a team bug bash still found many functional and usability issues the automated suite had missed.
- Long-running suites block merge requests, so cut duration with parallel runs, profiling slow steps and removing redundant ones, and move repeated steps into shared helper classes.
- An email relay that forwarded messages matching an address pattern to one managed inbox removed the need to create unique accounts and credentials for every notification test.

### [Tackling Flaky Tests: Strategies for Reliability in Continuous Testing](https://www.conf42.com/DevOps_2025_Mike_Morgan_testing_flaky_strategies)

By Mike Morgan.

- A flaky test passes and fails without code changes; order dependency is the most common cause, cited at 59% of flaky tests, followed by test infrastructure problems at 28%.
- Make tests atomic: independent of other tests, tightly scoped, deterministic with static predefined data, and cleaned up between runs, using mocks and stubs instead of downstream services.
- Run every CI job in a fresh environment, such as ephemeral runners or a Docker container built from the same base image as production, to stop polluted workspaces causing failures.
- Separate infrastructure failures from app failures by scanning build logs for known error strings and correlating job IDs with resource metrics, then route each to the right team.
- Quarantining a flaky test should be temporary because the code it covered is now untested; assign it to an owner, fix or delete it, and swarm only when red builds block everyone.

### [Advanced Test Harness Infrastructure for Validating ARM and FPGA-based Systems](https://www.conf42.com/DevOps_2025_Stefan_Raus_arm_fpga_testing)

By Stefan Raus.

- Hardware Test Harness unifies system-level testing across AMD and Intel FPGA, Raspberry Pi and NXP platforms running the Kuiper Linux distribution.
- Build binaries go to JFrog Artifactory first, which shares them across physical test locations, buffers concurrent builds from many repositories and keeps versions organized.
- Jenkins agents must be physical machines because they control power, UART, Ethernet and JTAG; running agents in Docker containers lets one host drive several hardware setups.
- NetBox tracks every device under test and generates the YAML configs that the in-house Nebula Python tools use to manage connections, PDUs and SD card muxes.
- Golden boot files from the last passing run let the harness recover boards hung by faulty CI builds, leaving only physically damaged hardware for manual fixes.

### [Give Your managed kubernetes Troubleshooting Skills a Superpower with AI and K8sGPT](https://www.conf42.com/DevOps_2025_Kosseila_Haddalene_kubernetes_ai_troubleshooting)

By Kosseila Haddalene.

- K8sGPT is a CNCF open source tool that scans a cluster with 19 built-in analyzers encoding SRE knowledge, then uses an AI backend to turn findings into readable fix suggestions.
- Run k8sgpt analyze alone for free issue listing; only the explain flag calls the AI backend and costs money, so narrow runs with the filter and namespace flags.
- The anonymize flag masks resource names before sending them to the AI, but events, ReplicaSets, pods and PVCs are not fully masked, so a local model via Ollama is the fully private option.
- The CLI stores AI API keys in plain text in its k8sgpt.yaml config, so restrict file permissions or run a local inference server that needs no key.
- Activating the Trivy integration adds vulnerability and config audit reports, and the in-cluster operator stores AI suggestions as Result custom resources that can feed a Grafana dashboard.

### [API-First Development: Supercharging Your Software's Potential](https://www.conf42.com/DevOps_2025_Tiago_Barbosa_api_development_software)

By Tiago Barbosa.

- In code-first development the API contract is agreed mid-way, after frontend teams have built on mock data, which leads to tickets, waiting and costly refactoring.
- API-first moves collaboration to the start: backend, frontend and product owner agree the contract, then a published API mock lets teams build in parallel with no wait times.
- Treat the API as a product, even when it is internal, guided by three principles: design first, cross-functional collaboration and a focus on the developers who consume it.
- A well-designed REST API let Rely.io add a Kubernetes operator, VS Code extension, Terraform provider, Raycast integration and AI agents without changing the API.
- Follow existing standards, keep APIs simple, generate OpenAPI docs, automate API tests and monitor latency and usage to discover new integration trends.

### [Unlocking Developer Efficiency: AI-Enhanced Tools for the Future of DevOps](https://www.conf42.com/DevOps_2025_Kartheek_Medhavi_Penagamuri_Shriram_devops_efficiency_tools)

By Kartheek Medhavi Penagamuri Shriram.

- AI coding assistants such as GitHub Copilot reduce cognitive load by suggesting functions, documentation and tests in context, acting as a second opinion rather than replacing developers.
- AI added to package managers like npm, Yarn, Maven or NuGet can resolve version conflicts, scan for vulnerable packages and warn before a risky library is imported.
- Code embeddings let tools find similar functions across a large codebase far better than keyword search, which promotes reuse and avoids duplicate implementations.
- Retrieval-augmented generation over team docs, codebase history and style guides makes AI suggestions follow the project's own naming, architecture and coding standards.
- Specific prompts that state project context, desired outcome and coding style cut hallucinations, while periodic audits for bias and documented model versions keep AI use accountable.

### [The Impact of Internet of Things on Supply Chain Cyber security](https://www.conf42.com/DevOps_2025_Nathalie_Takpah_iot_supply_chain_security)

By Nathalie Takpah.

- IoT transforms supply chains through RFID and GPS shipment tracking, sensor-equipped warehouse shelves for automated inventory, temperature logging for pharmaceuticals and predictive machine maintenance.
- Companies surveyed reported IoT improving operational efficiency by about 45%, productivity by over 30% and cutting downtime by 27%.
- Billions of non-standardized connected devices widen the attack surface, as shown by the SolarWinds backdoor in 2020 and the 2016 Mirai botnet attack on cameras and routers.
- Protect IoT supply chains with a zero trust approach: assume every device may be compromised, enforce strict access control, encrypt endpoints and keep devices updated.
- Security has to be funded alongside innovation, with vendors collaborating on secure design, AI-based anomaly detection and shared threat intelligence across the industry.

### [Military Digital Transformation: Accelerating Strategic Advantage through Cloud-AI Integration and Smart Workflow Orchestration](https://www.conf42.com/DevOps_2025_Sushil_Prabhu_Prabhakaran_military_cloud_transformation)

By Sushil Prabhu Prabhakaran.

- Cloud-AI integration reportedly sped up battlefield data processing by 85 percent, shortening mission response times for commanders.
- Predictive analytics in military logistics and supply chains delivered about 70 percent greater efficiency in getting resources to frontline units.
- AI-driven decision support reached 91 percent threat detection accuracy and, through optimized resource use, a 38 percent cost reduction.
- AI-powered simulations and personalized training programs improved personnel readiness by 61 percent while shortening training time.
- The main adoption challenges are data security, an ethical framework that prevents misuse of AI, and seamless integration with existing systems.

### [Transforming IoT Data Management: Scalable Architectures and Security Innovations](https://www.conf42.com/DevOps_2025_Gokul_Balaguruswamy_Naidu_iot_data_security)

By Gokul Balaguruswamy Naidu.

- IoT architectures flow through four layers: perception with sensors and RFID, network using lightweight protocols like MQTT and CoAP, processing at edge and cloud, and application dashboards.
- Fog computing lets local gateways preprocess data before it reaches the cloud, cutting bandwidth and latency where milliseconds matter, as in manufacturing.
- Hybrid storage places time-sensitive data such as security camera footage at the edge and archives history in the cloud, using ML to balance cost and access time.
- Combine batch processing for historical trends with in-memory real-time stream processing, and apply ML to sensor data for predictive maintenance and anomaly detection.
- Quantum computers threaten RSA and ECC, so IoT needs lightweight post-quantum schemes such as lattice-based, hash-based and code-based cryptography plus migration paths for existing devices.

### [Intelligent Connectivity: Unlocking the True Potential of IoT in Transforming Industries](https://www.conf42.com/DevOps_2025_Abdul_Hameed_Mohammed_iot_connectivity_industries)

By Abdul Hameed Mohammed.

- The IoT market is projected to reach 1.39 trillion dollars, with about 15 billion connected devices today and connections expected to nearly double to 29.4 billion by 2030.
- An IoT system rests on four components: sensors that collect data, actuators that act on it, gateways that process and secure data at the edge, and cloud platforms for analytics and scale.
- Edge gateways process about 75% of IoT data locally, enabling real-time decisions and cutting cloud transmission costs by around 40% through filtering and compression.
- Reported IoT gains include 35% lower patient monitoring costs in healthcare, 28% higher crop yields in agriculture and 23% energy savings in smart homes.
- Adopt IoT in four steps: assess which inefficiencies it can address, choose reliable scalable components, implement strong security protocols, then analyse the data for continuous improvement.

### [From Patchwork to Picasso: Refactoring 80+ Angular projects and what went wrong](https://www.conf42.com/DevOps_2025_Muhammad_Ahsan_Ayaz_angular_refactoring_projects)

By Muhammad Ahsan Ayaz.

- Moving 150+ separate Angular projects into one repository with two Nx workspaces (start and final) turned an upgrade from Angular 12 to 16 into work on two workspaces instead of 150.
- A custom Nx plugin with a generator to create each app and an executor to rename it let readers run any recipe with a short npm run serve command, without the long chapter-based project name.
- Putting shared fonts, Material icons and a toolbar layout into the generator templates, plus a shared SCSS library, gave every generated app a consistent look.
- Generators only affect new apps, so when the Angular logo changed, Nx migrations rewrote the hard-coded header in every existing project to a shared header component and added its imports.
- Nx migrations can be versioned with the plugin, giving a repeatable, workspace-wide way to apply future changes rather than editing each project by hand.

### [Revolutionizing Business Intelligence with AI-Powered Data Quality: Metrics, Case Studies, and Strategies for Success](https://www.conf42.com/DevOps_2025_Shashank_Reddy_Beeravelly_ai_data_strategies)

By Shashank Reddy Beeravelly.

- Data teams spend about 40% of their time on quality issues; enterprise systems run at 75 to 80% completeness, 25 to 30% of customer and vendor records are duplicates, and corporate data decays about 23% a year.
- AI-based data quality tools can detect and fix inconsistencies automatically, standardize data across languages with NLP and fill gaps with machine learning instead of manual entry.
- In financial services, machine learning sped up transaction validation and fraud detection by 250x and cut compliance-related data errors by 92%.
- In manufacturing supply chains, automated harmonization of supplier data and ML-based delivery predictions replaced weeks of manual matching with minutes.
- Start a data quality program with a baseline assessment and quantifiable goals, plan for about 42% yearly data growth, and pilot for 10 to 14 weeks with multi-layer validation.

## Conf42 Cloud Native 2024 (2024-03-21)

### [Monolith to Microservices - Accelerate your Modernization with AWS App2Container and Amazon Q](https://www.conf42.com/Cloud_Native_2024_Richard_Lees_Jorge_Alvarez_monolith_microservice_modernization)

By Richard Lees & Jorge Alvarez.

- Customers modernize for speed and agility, security and resilience, and cost, usually via four pathways: cloud native, managed containers, managed databases and open source.
- Monoliths are simple to start, deploy and test, but tight coupling forces full redeploys, lets one memory leak take down the app and blocks scaling components independently.
- A two-step approach works for undocumented legacy apps: containerize first to gain cost, resilience and deployment benefits on AWS, then refactor into microservices.
- AWS App2Container is a CLI for Java and .NET apps that discovers running applications without source code, generates the Dockerfile and deployment artifacts, and deploys to ECS on Fargate or EKS.
- Amazon Q in the IDE can explain unfamiliar classes, suggest refactoring, list security issues in a pom.xml and upgrade a Java 11 application to Java 17.

### [Practical AI with Machine Learning for Observability in Netdata](https://www.conf42.com/Cloud_Native_2024_Costa_Tsaousis_practical_ai_machine)

By Costa Tsaousis.

- Netdata collects per-second metrics with over 800 auto-discovered integrations and a built-in time series database, and can stream to as many parent nodes as needed.
- In a test with 2.7 million samples per second, Netdata used a third less CPU and half the memory of Prometheus, at about 0.6 bytes per stored sample.
- A model trained on one server does not transfer to an identical one, because it learns that server's workload, so Netdata trains models per metric on each node.
- Netdata trains 18 unsupervised models per metric and stores an anomaly bit with every sample, but a single anomaly is noise you should not be paged for at 3 a.m.
- When many metrics turn anomalous together, the host anomaly score flags a real issue, and highlighting a time window ranks the most anomalous metrics to speed up root cause analysis.

### [Mastering Generative AI: Harnessing AWS GenAI for Your Solutions](https://www.conf42.com/Cloud_Native_2024_Samuel_Baruffi_mastering_generative_aws)

By Samuel Baruffi.

- Amazon Bedrock exposes many foundation models from providers like Anthropic, Cohere, Meta, Mistral AI, Stability AI and Amazon Titan behind one API, priced per input and output token on demand.
- SageMaker JumpStart deploys open models with one click, but you pay for the whole EC2 instance while it runs, so it can cost far more than per-token Bedrock calls for experiments.
- Bedrock Knowledge Bases automate retrieval augmented generation: documents in S3 are embedded with Titan or Cohere and stored in a vector store such as OpenSearch Serverless.
- Fine-tuning should be a last resort after prompt engineering and RAG; Bedrock can customize models privately from data in your own S3 bucket.
- Agents for Bedrock call your APIs through Lambda using an OpenAPI spec, while Guardrails filter denied topics like investment advice on both input and output.

### [Build and orchestrate serverless generative AI applications](https://www.conf42.com/Cloud_Native_2024_Mohammed_Fazalullah_build_orchestrate_serverless)

By Mohammed Fazalullah.

- Amazon Bedrock exposes foundation models from AI21 Labs, Anthropic, Cohere, Stability AI, Meta Llama 2 and Amazon Titan through one API, so models can be swapped per use case.
- AWS Step Functions integrates with over 220 services and 10,000 API actions, replacing glue code such as a Lambda that only reads one DynamoDB item.
- The Bedrock InvokeModel integration enables prompt chaining in a workflow, passing each response back as context, while large payloads above 256 KB go through S3.
- Parallel states can call a Bedrock model and a Hugging Face model via the HTTPS endpoint integration, with retries and backoff, and Redrive restarts failed executions.
- Human review uses the callback pattern: a task token is emailed to a reviewer and the workflow resumes on SendTaskSuccess, then generates an avatar image with Stability.

### [Architecting Resilient Microservices: A Deep Dive into Building a Service Mesh with Envoy](https://www.conf42.com/Cloud_Native_2024_Manik_Kashikar_architecting_resilient_microservices)

By Manik Kashikar.

- A service mesh moves service-to-service concerns such as discovery, routing, retries, encryption, tracing, circuit breaking and rate limiting out of application code into proxies.
- Envoy, created at Lyft and now a CNCF project, is a layer 4 and layer 7 proxy whose configuration updates dynamically without restarts or downtime.
- Envoy handles traffic through four building blocks: listeners on an IP and port, routes matching paths and headers, clusters of upstream services, and endpoints.
- For a European government stack, an Envoy security server in front of each building block enforces authentication, authorization and data exchange policies.
- An Envoy control plane receives policy changes and pushes access rules to proxies over the xDS protocol at runtime, while Envoy can run as a gateway, sidecar or external-facing proxy.

### [Architectural Best Practices for Large-Scale Data Systems](https://www.conf42.com/Cloud_Native_2024_Santosh_Nikhil_Kumar_architectural_largescale_data)

By Santosh Nikhil Kumar.

- Pick a storage engine by its underlying data structure: B-trees for read-heavy range queries, quadtrees for maps and proximity search, LSM trees for write-heavy workloads.
- LSM trees buffer writes in an in-memory table, flush immutable sorted SSTables to disk, and run background compaction with merge sort to keep reads fast.
- Search engines rely on an inverted index that maps each keyword to the documents containing it, so queries return matching documents without scanning everything.
- Local secondary indexes force scatter-and-gather queries across every partition, while a global secondary index avoids that cost at the price of maintaining a separate index.
- Multi-leader replication can produce conflicting concurrent writes, which conflict-free replicated data types (CRDTs) resolve by merging updates deterministically.

### [Event-Driven Architectures: Orchestrating Cloud Native Workflows](https://www.conf42.com/Cloud_Native_2024_Md_Mostafa_Al_Mahmud_eventdriven_architectures_orchestrating)

By Md. Mostafa Al Mahmud.

- Make event consumers idempotent by including a unique idempotency key in each event, so automatic retries such as Lambda re-invocations do not create duplicate orders.
- Choose the messaging pattern by need: queues like Amazon SQS for point-to-point, SNS topics or EventBridge buses for publish-subscribe, and Kinesis or Amazon MSK for streaming.
- Use choreography between bounded contexts and orchestration with AWS Step Functions inside a context where call order, state and retries must be controlled.
- Step Functions Standard workflows run up to a year with exactly-once execution, while Express workflows run up to five minutes at least once for high-rate streaming and IoT.
- When order matters, such as order updated after order created, use Kinesis Data Streams per shard or SQS FIFO per message group ID to guarantee sequencing.

### [Scalable and Secure Deployments with Cloud-Native AWS CodePipeline](https://www.conf42.com/Cloud_Native_2024_Prithvish_Kovelamudi_scalable_secure_deployments)

By Prithvish Kovelamudi.

- AWS CodePipeline is a fully managed CI/CD service with native integration to Lambda, EC2, S3 and CloudFormation, where Jenkins needs third-party plugins.
- CodePipeline scales automatically and AWS handles updates and patches, while Jenkins needs agent nodes added and manual backups and patching.
- Security comes from native IAM service roles and Secrets Manager, and pay-as-you-go pricing can beat the hidden upkeep cost of self-hosted Jenkins.
- A pipeline has a source stage, an optional build stage such as CodeBuild, and a deploy stage such as CodeDeploy or an ECS blue-green deployment.
- CodeDeploy deployment groups select target EC2 instances by tags such as Env set to prod, and the pipeline deploys the S3 source artifact to them.

### [Hono: Multi-Runtime Web Framework for the Edges](https://www.conf42.com/Cloud_Native_2024_Nikolay_Pryanishnikov_hono_multiruntime_framework)

By Nikolay Pryanishnikov.

- JavaScript runtimes such as Node.js, Deno, Bun, AWS Lambda, Cloudflare Workers and Vercel Edge expose different APIs, so code often cannot move between them unchanged.
- WinterCG pushes runtimes toward Web Standard APIs like fetch Request and Response, and returning a Response object prevents bugs from a forgotten return after sending data.
- Hono is built on Web Standard APIs, so the same code runs on Node.js, Deno, Bun, Lambda, Lambda@Edge, Cloudflare Workers and Vercel, even embedded in a Next.js API folder.
- Hono's SmartRouter picks between RegExpRouter and TrieRouter, and with the Node.js adapter it is about three times faster than Express.
- Hono is fully type-safe: the RPC client infers every endpoint's inputs and outputs, the Zod validator checks requests, and the OpenAPI module serves docs with no build step.

### [Enterprise flight off Azure Landing Zone](https://www.conf42.com/Cloud_Native_2024_Atif_Siddiqui_enterprise_flight_azure)

By Atif Siddiqui.

- Start every Azure journey with the Cloud Adoption Framework, tying cloud motivations such as data center exits, cost savings or innovation to clear business outcomes.
- Stakeholder alignment and a skills readiness assessment in the planning phase are underrated but decide whether the cloud program succeeds.
- An Azure landing zone covers eight design areas, including billing and tenant, identity and access, hybrid connectivity, resource organization, security, management, governance and automation.
- Separate a platform landing zone for shared networking and identity from application landing zones, with online and corporate groups plus decommissioned and sandbox management groups.
- Microsoft's landing zone accelerators can be deployed through the Azure portal, Bicep or Terraform, with official Terraform modules suiting multi-cloud enterprises.

### [Cloud agnostic & multi tenant application challenges and solutions](https://www.conf42.com/Cloud_Native_2024_Abhay_Dutt_Paroha_cloud_agnostic_application)

By Abhay Dutt Paroha.

- Running every database, cache, broker and object store as containers on Kubernetes to stay cloud agnostic quietly rebuilds a worse data center and adds maintenance work.
- Data center locations, GDPR limits, egress pricing and provider-specific Terraform code are leaky abstractions that make moving between clouds far from free.
- A facade with per-cloud adapters, such as one messaging interface over Pub/Sub, Azure Service Bus or SNS, keeps microservice code untouched when switching providers.
- Practice strategic lock-in: use managed services that have counterparts on other clouds, like Cloud SQL or Azure Database for PostgreSQL, and run only your services on Kubernetes.
- Flow the tenant ID through JWT claims or a header via a shared library into logs, OpenTelemetry metrics and billing, then choose silo, bridge or pool data partitioning.

### [Enriching the data vs Filtering in Spark](https://www.conf42.com/Cloud_Native_2024_Gokul_Prabagaren_enriching_datasets_apache)

By Gokul Prabagaren.

- Filtering data with Spark inner joins at each pipeline stage silently drops non-matching rows in memory, making it hard to trace why a record was excluded.
- Adding counts at every Spark stage is costly at millions or billions of rows and still only tells how many records dropped, not why.
- The enriching approach uses left outer joins so the row count never changes and each stage adds columns such as account status or transaction category.
- Capturing eligibility flags as columns at each stage gives a regulated business a full audit trail of why each transaction did or did not earn rewards.
- Capital One moved its Spark-based credit card rewards platform from filtering to enriching soon after going live, and it processes millions of transactions daily.

### [Scalability and Cloud Native Architecture on AWS](https://www.conf42.com/Cloud_Native_2024_Gaurav_Raje_scalability_cloud_native)

By Gaurav Raje.

- Of efficiency, scalability, availability, security, cost and simplicity, a system can realistically optimize only three or four, so an architect must choose the trade-offs.
- Efficiency gets more out of the same resources, while scalability adds resources, and scaling out usually costs simplicity and money.
- Vertical scaling needs no code change and suits early stages but hits instance limits, while horizontal scaling requires an application redesigned to benefit from extra servers.
- Auto Scaling triggers on metrics like 90% CPU reduce over- and under-provisioning, but they add logic and still scale in steps.
- Pick Aurora's mode by demand shape: fixed capacity for flat load, scheduled auto scaling for predictable peaks like lunchtime, and serverless for unpredictable bursts.

### [Embracing Platformless: A Revolutionary Approach to Enterprise Software Engineering](https://www.conf42.com/Cloud_Native_2024_Asanka_Abeysinghe_embracing_platformless_engineering)

By Asanka Abeysinghe.

- Many enterprise teams spend their energy running Kubernetes and service meshes instead of shipping applications, so the business misses the value it expects.
- Competitive advantage comes from digital experiences and the business platform, not the internal developer platform, whose capabilities are common to every enterprise.
- Platformless rests on four pillars: API-first design, cloud native middleware, a rich self-service developer experience, and platform engineering as the foundation.
- Cell-based architecture groups runtime components into cells connected by a mesh and secured with authentication and authorization to build a zero trust environment.
- Whether you build a platform or buy one, treat it as a product run by a dedicated team, just as companies now consume Google Workspace instead of running mail servers.

### [Chidori - AI/ML Cluster Management Platform](https://www.conf42.com/Cloud_Native_2024_Ahmed_Gaber_Nadine_Khaled_chidori_ai_ml_cluster)

By Ahmed Gaber & Nadine Khaled.

- Spark on Kubernetes saves money with cluster autoscaling, dynamic allocation and Spot nodes, and fast local SSD scratch space eases shuffle bottlenecks.
- In cluster mode the Spark driver runs as a naked pod with no controller, so it is a single point of failure and scattered drivers can stop nodes from scaling down.
- The default kube-scheduler suits scale-out microservices but lacks batch scheduling, multiple queues and gang scheduling needed for AI and ML workloads.
- Chidori hosts Spark drivers inside a managed Kubernetes deployment, queues jobs through RabbitMQ or cloud queues, and caps concurrent jobs, memory and CPU.
- Chidori exposes a REST API instead of the spark-submit CLI, targets Kubernetes, Databricks or Incorta, and adds job history monitoring with shareable signed links.

### [Forget Developer Platforms, Think Developer Productivity!](https://www.conf42.com/Cloud_Native_2024_Christian_Denich_Robert_Hoffmann_developer_productivity_platforms)

By Christian Denich & Robert Hoffmann.

- Platform teams fall into a downward spiral when they run undifferentiated services like their own Kubernetes or Kafka clusters instead of composing ready-made cloud and SaaS.
- Teams that define themselves as the Kubernetes team resist change, so make improving developer productivity the platform team's core identity.
- The DevEx framework models productivity through feedback loops, cognitive load and flow state, measured with perception surveys, workflow metrics and KPIs.
- Apply Amazon's working backwards process to developers: find the prevailing friction, write a press release and FAQ, then test a minimum lovable product.
- Developers code a median of about 52 minutes a day, so AI companions help most across the lifecycle: docs, user stories, troubleshooting and upgrades such as Java 7 code.

### [Scaling Secrets in Kubernetes: A Secure Multi-Cluster Approach](https://www.conf42.com/Cloud_Native_2024_Gianluca_Mardente_scaling_secrets_kubernetes)

By Gianluca Mardente.

- A secrets management system stores keys, passwords and certificates encrypted in one place, with audit logs showing who accessed what and when.
- External Secrets Operator syncs secrets from stores such as Google Cloud Secret Manager into Kubernetes Secrets and keeps them in sync when the source changes.
- Installing External Secrets Operator in every cluster of a fleet does not scale, because credentials and configuration must be updated in each one.
- Sveltos runs in a management cluster and uses ClusterProfile label selectors to deploy Helm charts, Kustomize output and raw resources to matching clusters.
- Running External Secrets Operator only in the management cluster and letting Sveltos propagate the synced secret updates every managed cluster from one source.

### [Leadership 2.0: Adapting to Tech-Driven Paradigms](https://www.conf42.com/Cloud_Native_2024_Tanvi_Mishra_leadership_techdriven_paradigms)

By Tanvi Mishra.

- Product development runs in seven phases: idea generation, market research, conceptualization, design and planning, prototyping, testing and refinement, and launch with post-launch monitoring.
- Visionary thinking, adaptability, clear communication and empathy for customers and teammates are the core traits of a modern product leader.
- Prioritize the roadmap by business impact, strategic alignment and user feedback, sorting features into non-negotiable P0 items and P1 items that can wait six to twelve months.
- Measure products with business-relevant metrics such as user engagement, click-through rate, conversion rate, customer satisfaction and retention.
- After launch, manage the lifecycle by sunsetting products like the Kindle Voyage, pivoting as the Echo did into a smart home hub, or iterating continuously like Prime.

### [Integrating Gamification Into Daily Plant Practices](https://www.conf42.com/Cloud_Native_2024_Ruslan_Zaripov_integrating_gamification_practices)

By Ruslan Zaripov.

- Conventional industrial safety relies on static procedures, periodic checklist inspections and past incident statistics, leaving employees outside the safety process.
- Safety crowdsourcing makes every worker a risk hunter: spot a hazard, photograph it in a mobile app, categorize it, and earn points once a risk manager validates it.
- Non-material rewards such as hunter levels and badges work better long term than vouchers, and seasonal hunting campaigns focus everyone on one risk type like electrical hazards.
- Competitions between plants and teams, daily safety quests and location-based safety briefings keep engagement up, but reporters must be notified when their risk is eliminated.
- Over three years the platform logged more than 150,000 risks, nearly 600 of them potentially fatal, cutting injuries by 25% and fatalities by almost 50%.

### [So You Want To Build An Event Driven System?](https://www.conf42.com/Cloud_Native_2024_James_Eastham_event_driven_system)

By James Eastham.

- Event-driven architecture reverses dependencies: producers publish immutable business events such as order confirmed and never need to know their consumers.
- Sparse notification events push consumers to call back to the producer for details, which can overload it as subscribers grow; fat events carry the state instead.
- Treat event schemas as your API: use an RFC process for breaking changes, the metadata-data pattern or CloudEvents, and publish v1 and v2 side by side until consumers migrate.
- Put a queue at each consumer's boundary to buffer sudden 100x spikes from upstream producers and validate incoming event schemas.
- Embrace eventual consistency, pass trace or correlation IDs in every event, use thin synchronous APIs at the edges, and start small by adding events to an existing system.

### [Securing the Sky: Strategies for Protecting Against Cloud Hacking](https://www.conf42.com/Cloud_Native_2024_Sena_Yakut_securing_sky_cloud)

By Sena Yakut.

- Orca Security data shows 91% of organizations have at least one vulnerability older than ten years, and containers, storage buckets and virtual machines are the top malware targets.
- Avoid publicly accessible resources such as S3 buckets, container registries, databases and SageMaker notebooks unless truly needed; large public files invite denial-of-wallet attacks.
- Keep an inventory of resources, misconfigurations and external endpoints; CSPM tools and CIS benchmark scores are a good start but not enough on their own.
- Alert on anomalies and configuration changes such as a new IAM user, and analyze every alert, including likely false positives.
- Encrypt in transit and at rest, track deprecated protocols like old TLS and SSL versions, and avoid isolating teams so security knowledge is shared.

### [Best practices to manage AWS streaming data pipeline at scale](https://www.conf42.com/Cloud_Native_2024_Akshay_Jain_aws_streaming_pipeline)

By Akshay Jain.

- The pipeline carried about 950 million DynamoDB inserts and updates a day, with batch jobs causing bursts that the Kinesis shard count and Lambda concurrency had to absorb.
- Turn on Kinesis enhanced shard-level monitoring, a paid feature, to check whether records spread evenly and to spot hot and cold shards.
- Even out shard load by using a hash of the record or a random value as the partition key, or by assigning explicit hash keys round robin from the stream's shard ranges.
- Each shard accepts about 1 MB per second of writes, so compress growing records with Gzip or a format like Avro, or move descriptive fields to S3 and pass references.
- Use the AWS Glue Schema Registry for versioned data contracts, and publish canary dummy events with CloudWatch metrics on both ends to alert on lag or loss.

### [Designing streaming data pipelines: Best Practices and Considerations](https://www.conf42.com/Cloud_Native_2024_Ankit_Virmani_streaming_data_pipelines)

By Ankit Virmani.

- Streaming data arrives late and out of order, so event time differs from processing time and you must trade correctness against completeness, unlike bounded batch data.
- Watermarks mark completeness, triggers decide when a window's results are emitted, and accumulation mode decides whether panes add up or only the final result counts.
- Apache Beam expresses what is computed, which event-time window applies (fixed, sliding or session), and how late data is allowed through triggers.
- Streaming infrastructure should support in-flight horizontal and vertical autoscaling and dynamic work rebalancing, since the stream cannot be stopped to resize.
- Prefer CombineByKey over GroupByKey to cut shuffle, cap retries and send failures to a dead letter queue, and size files between 100 MB and 1 GB.

### [Building a Modern Enterprise Data Ecosystem on Cloud: Challenges and Opportunities](https://www.conf42.com/Cloud_Native_2024_Raja_Chattopadhyay_building_modern_enterprise)

By Raja Chattopadhyay.

- A bare data lake such as S3 fails when every publisher writes its own format, so standard data writer and reader components authenticate users and organize data by sub-organization and dataset.
- Store datasets partitioned as delta files and aggregates in Parquet, using table formats like Apache Iceberg or Apache Hudi when transactional capabilities are needed.
- A data pipeline orchestrated with a tool such as Airflow should run governance checks for schema, quality and sensitive data, apply light transformations and route data to the right sinks.
- Publishers register datasets in a central catalog through a data portal, with tiers from publish-only to schema and then data quality and lineage, to reduce publishing friction.
- In the cloud, tag every service with the sub-LOB's identity for billing, scan and mask or encrypt sensitive data, consider CDMC for governance, and plan for account capacity limits.

### [Just don’t do it – Databases in Kubernetes](https://www.conf42.com/Cloud_Native_2024_Jan_Karremans_databases_kubernetes)

By Jan Karremans.

- Postgres is a multi-model data platform speaking relational and JSON document approaches, and its open source rise mirrors how Linux replaced proprietary Unix systems.
- In cloud native delivery, continuous integration is harder than continuous delivery because the application must always be in a deployable state.
- Agile development, microservices, DevOps with idempotent automation and CI/CD have matured past buzzwords, and DORA metrics measure deployment frequency and time to restore.
- Modernise a monolith piece by piece, carving out specific functions such as a truck driver app for finding a loading bay, rather than switching to cloud native overnight.
- The CloudNativePG operator, now a CNCF project, runs Postgres the Kubernetes way, handling high availability, switchover and day-two operations like a DBA in a box.

### [Ephemeral Environments 101](https://www.conf42.com/Cloud_Native_2024_Natalie_Lunbeck_ephemeral_environments)

By Natalie Lunbeck.

- A few shared static environments bottleneck testing, and one broken staging environment can take down coupled environments and delay fixes by days.
- An ephemeral environment is a short-lived, full-stack copy of the application spun up through GitOps on every pull request and updated on each new commit.
- Pointing CI end-to-end and integration tests at each branch's environment surfaces bugs within minutes, and teams report testing up to 40 times more often and shipping about 50% faster.
- Per-branch environments let developers, product and QA review a production-like feature before merge, so staging tests only catch conflicts between already-tested branches.
- Keep ephemeral environments isolated, use sanitized data without PII, protect them with SSO, and have them shut down automatically to control cloud costs.

### [Discover the Unseen: Tracking SES with CDK and TypeScript](https://www.conf42.com/Cloud_Native_2024_Marcos_Henrique_unseen_tracking_cdk)

By Marcos Henrique.

- Amazon SES offers little built-in observability, so tracking deliveries, opens, clicks, bounces and complaints has to be set up deliberately.
- SES configuration sets attached to verified identities define how emails are tracked, including reputation metrics and event destinations.
- Watch delivery rate, open rate, click-through rate, hard and soft bounces, complaint rate and rendering failures, which signal a template missing a parameter.
- With AWS CDK in TypeScript, send SES events to an SNS topic for downstream processing and to CloudWatch dimensions for metrics.
- Create CloudWatch alarms per event type with thresholds, statistics, evaluation periods and missing-data handling, notifying a separate topic such as one for Slack.

### [Supply and demand in social marketplaces: how to solve cold-start problem?](https://www.conf42.com/Cloud_Native_2024_Igor_Sedachev_supply_demand_marketplaces)

By Igor Sedachev.

- Marketplaces mature through cold start, growth and dominance, and most new products and features die in the cold start stage.
- A social marketplace needs answers for four media areas: authors, content types, distribution and audience, since content type also shapes storage costs.
- Start with an underserved segment, because creators who grow with a new platform stay emotionally and economically attached instead of being lured from big incumbents.
- Supply matters more than demand for content platforms, so build supply first and stack several growth loops, like sharing and challenges, to drive network effects.
- Measure density per isolated submarket, such as language or topic, and focus marketing and partnerships on a few submarkets before scaling outward.

### [Develop and Productionize the AI and ML algorithm in Cloud Environment](https://www.conf42.com/Cloud_Native_2024_Deepak_Karunanidhi_development_productionize_cloud)

By Deepak Karunanidhi.

- Start every ML project by defining the problem and the metrics, such as precision, recall and accuracy from the confusion matrix, before any training.
- Split data into training, validation and test sets, for example 80/10/10 or 70/15/15, and clean text with special character removal, stop words, stemming and lemmatization.
- Hugging Face's AutoTokenizer and AutoModelForSequenceClassification let you fine-tune a pre-trained BERT on GPUs for tasks like sentiment classification, tuning learning rate, epochs and batch size.
- MLflow tracks each experiment's parameters and metrics, stored for example in S3, so you can tell which code version and settings produced a result.
- Package the model as a TorchServe MAR file, store it in S3, push a Docker image to ECR and run it on ECS with Jenkins CI/CD as a cheaper alternative to SageMaker endpoints.

### [E-commerce: is there any future for traditional shopping?](https://www.conf42.com/Cloud_Native_2024_Dmitry_Bardysh_ecommerce_future_shopping)

By Dmitry Bardysh.

- E-commerce passed $6 trillion in global sales in 2022 with about an 18% share of retail, yet in-store sales grew almost 8% to nearly $21 trillion after the pandemic.
- Speed decides online sales: 47% of shoppers expect a page to load in 2 seconds or less, 40% abandon after 3 seconds, and 88% are less likely to return after a bad experience.
- Shoppers still choose stores to examine products, avoid shipping costs and delays, get human interaction and enjoy the store atmosphere.
- Walmart, Starbucks and Sephora show the omnichannel model works, for example Starbucks with 31 million monthly app users and 41% of US sales from its rewards program.
- Future retail combines personalized mobile shopping, sustainability practices and immersive tech such as IKEA's AR app, with consumers setting the balance between online and in person.

### [Building Internal Developer Platforms with Kubernetes Operators](https://www.conf42.com/Cloud_Native_2024_George_Hantzaras_Dan_Mckean_internal_developer_kubernetes)

By George Hantzaras & Dan Mckean.

- An internal developer platform composes capabilities like observability, managed databases and secrets behind golden paths, exposed through a CLI, GitOps or a portal like Backstage.
- Kubernetes became the platform of platforms through declarative management, autoscaling, portability and extension points such as CSI, CRI and CNI.
- Custom controllers pair with CRDs and run the same get desired state, get current state, reconcile loop as built-in controllers, giving self-healing and consistency.
- Operators bundle controllers, CRDs, manifests and domain knowledge for an application's whole lifecycle, and external operators manage resources outside the cluster.
- With the Atlas Kubernetes Operator and Argo CD, a git push of YAML creates MongoDB Atlas projects, clusters and users, and the operator writes connection strings into Kubernetes secrets.

### [The Art of Complex Deployments in Kubernetes Using Argo Rollouts](https://www.conf42.com/Cloud_Native_2024_Karan_Jagtiani_complex_deployments_kubernetes)

By Karan Jagtiani.

- Kubernetes natively offers recreate deployments, which cause downtime but avoid two versions writing to one data source, and rolling deployments that replace pods gradually.
- Canary releases route a controlled subset of traffic, such as 20%, to the new version for real-world feedback and quick rollback, at the cost of complex routing and monitoring.
- Blue-green deployments keep two full environments and swap them after testing, giving zero downtime and instant rollback but doubling resource usage.
- Argo Rollouts adds blue-green with active and preview services and auto-promotion disabled, plus canary steps with weights and manual or timed pauses.
- Common pitfalls are missing rollback procedures, insufficient load testing, ignored database migrations that break one environment, and inconsistent user experience mid-rollout.

### [Journey Beyond: AWS Quest for Excellence](https://www.conf42.com/Cloud_Native_2024_Dmytro_Hlotenko_aws_quest_excellence)

By Dmytro Hlotenko.

- Before refactoring an inherited AWS workload, talk to the people who built it, study CloudWatch metrics, and use AWS Fault Injection Service to find blind spots safely.
- Amazon SES has no delivery logging out of the box, so EventBridge, Lambda and CloudWatch Logs can process bounces and complaints and send weekly reports to non-AWS colleagues.
- Keeping EC2 with one on-demand instance under a Savings Plan plus Spot instances, often 60 to 80% cheaper, beat Fargate, which would have cost about 473% more here.
- EC2 Image Builder, cached Docker images, EFS for shared data and warm pools cut a roughly 500-second node boot, while an automated pipeline rebuilds and tests images.
- Use gp3 instead of gp2 to avoid burst credit stalls, enable RDS Performance Insights, and consider Aurora Serverless v2, which cost about 35% less here with no code changes.

### [The good, the bad, the native](https://www.conf42.com/Cloud_Native_2024_Gregorio_Palama_good_bad_native)

By Gregorio Palama.

- A simple Spring Boot app started in about 6.6 seconds on the JVM but in about 0.8 seconds once compiled with GraalVM Native Image, using less memory too.
- The HotSpot JVM warms up through tiered compilation from the interpreter to the C1 and C2 JIT compilers, while Native Image compiles everything ahead of time.
- Native Image builds take much longer and more resources, because points-to analysis, initialization and heap snapshotting loop until nothing new is found.
- Reflection and dynamic proxies break the closed-world assumption, so run the GraalVM tracing agent during end-to-end tests to generate reachability metadata.
- Missing metadata compiles fine but fails at runtime, so always test the native executable, avoid shaded libraries and exclude duplicate logging implementations.

### [Tracing Triumph: O11Y in CI/CD](https://www.conf42.com/Cloud_Native_2024_Siddhartha_Khare_tracing_triumph_o11y)

By Siddhartha Khare.

- Treating the CI/CD pipeline as observable infrastructure helps isolate faults, shorten MTTR, raise release rates and improve team transparency.
- Jenkins can emit traces through its OpenTelemetry plugin: configure an OTLP endpoint on port 4317 and pass the backend's ingest key as an authentication header.
- Each pipeline stage becomes a span, so slow steps such as a Docker image push show their exact duration and how much slower they ran than average.
- Filtering traces by errors pinpoints the failing stage, such as a checkout cloning from the wrong repository, together with the full exception stack trace.
- Pipeline dashboards track build counts, failed builds, average job duration, queue time and the slowest or most failing steps without opening individual traces.

### [Observability Maturity Model for AWS – From Reactive to Autonomous](https://www.conf42.com/Cloud_Native_2024_Indika_Wimalasuriya_observability_maturity_model)

By Indika Wimalasuriya.

- The maturity model has four levels: reactive (keeping the lights on), proactive, predictive and autonomous, where systems self-heal from their own telemetry.
- Not every system needs to be autonomous: most are well served between proactive and predictive, while mission-critical systems justify predictive and autonomous levels.
- On AWS, start with CloudWatch RUM for front-end experience, then add APM and distributed tracing with OpenTelemetry to follow requests down to SQL queries.
- Enable CloudWatch log and metric anomaly detection, which baseline normal behaviour and alert on new errors instead of relying on static thresholds.
- Track MTTD, MTTR, MTBF and SLO attainment at each level, and avoid short log retention, coarse metrics, forgotten critical systems and siloed telemetry.

### [Journeying through the Tales of Telemetry - A Dive into the OpenTelemetry Framework](https://www.conf42.com/Cloud_Native_2024_Siddhant_Khisty_journeying_tales_telemetry)

By Siddhant Khisty.

- Observability rests on three pillars: logs as timestamped events, metrics like CPU, memory and HTTP request counts, and traces made of spans that time calls between functions.
- OpenTelemetry unified roughly 14 to 15 competing observability standards and is becoming the de facto framework for instrumenting code and infrastructure.
- Applications are instrumented with OpenTelemetry SDKs and APIs, or with auto-instrumentation in supported languages such as Node.js; Kubernetes gets an operator installed via Helm.
- The OpenTelemetry Collector runs receivers, processors and exporters in configurable pipelines, for example receiving OTLP over HTTP on port 4318 and batching before export.
- The Collector stores nothing itself, so telemetry must be exported to a backend such as Grafana, Loki or SigLens or it is lost.

### [Why repair a burning house? A guide to incident management](https://www.conf42.com/Cloud_Native_2024_Richard_Finlay_Tweed_repair_burning_house)

By Richard Finlay Tweed.

- During an incident, mitigate rather than fix: developing and testing a code fix takes too long and may make things worse, so isolate the problem and restore service first.
- Assign an incident manager who coordinates and never fixes anything, plus an operations lead on the keyboard, to avoid both the bystander effect and too many heroes.
- Hand over roles explicitly, beat decision paralysis by proposing an action and asking who disagrees, and write down what was done and why.
- Treat incidents as learning: they reveal issues like silence and escalate buttons placed too close together or runbooks that use a service's old name.
- If you are wondering whether to declare an incident, declare it, and use the five whys on false alarms such as misconfigured dashboard thresholds.

### [How to set up reliable monitoring and alerts for cloud applications](https://www.conf42.com/Cloud_Native_2024_Israel_Heringer_reliable_monitoring_alerts)

By Israel Heringer.

- Monitor both business metrics such as KPIs and user behaviour and technical metrics such as response time, error rate, CPU, memory and I/O.
- Use time series to spot spikes against seasonality, for example an error rate jumping from 0.1% to 1% during a rollout, which may mean stopping the rollout.
- Dashboards should be simple and actionable, with expected-range guide lines, alert thresholds, filters by platform and drill-down to stack traces.
- Alert only on critical metrics with clear severity levels, add trend alerts like a disk projected to fill by next week, and give each alert an escalation path.
- After an incident keep asking why until the root cause is found, then add the dashboards and alerts that would have caught it earlier.

### [Architecting Resilient Cloud Native Applications: A Practical Guide to Deployment and Runtime Patterns](https://www.conf42.com/Cloud_Native_2024_Ricardo_Castro_architecting_resilient_cloud)

By Ricardo Castro.

- Blue-green deployments keep two identical production environments and switch the load balancer from v1 to v2, with instant rollback by switching back.
- Rolling updates replace instances gradually, one or a percentage at a time, so a rollout can be paused or reversed when monitoring shows errors.
- Canary deployments shift a growing percentage of users to the new version while watching key metrics, and dark launches hide features behind flags or headers for selected users.
- Timeouts stop waiting on slow dependencies, for example failing after 3 seconds instead of 5, and retries with increasing intervals avoid overwhelming a struggling service.
- Rate limiting returns too-many-requests responses to protect fairness, bulkheads isolate replicas or features, and circuit breakers block calls to a failing service until it recovers.

### [Synergizing Threat-Informed Defense: When Cloud Attack Emulation Meets Detection Engineering](https://www.conf42.com/Cloud_Native_2024_Kennedy_Torkura_threat_informed_defense)

By Kennedy Torkura.

- Threat-informed defense rests on three pillars that form a feedback loop: defensive measures, cyber threat intelligence, and testing and evaluation.
- MITRE ATT&CK Enterprise v14 has 14 tactics and 234 techniques, so use threat intelligence and the ATT&CK Navigator to narrow coverage to the actors that target your sector.
- Adversary emulation mimics real threat actor behaviour safely and repeatably, revealing whether you collect the right logs and run the right detection queries.
- Emulating AWS Secrets Manager theft showed a detection catching single GetSecretValue calls but missing the newer BatchGetSecretValue API until the rule was updated.
- Detection engineering follows a lifecycle like software development, with rules such as a Sigma rule that alerts when CloudTrail logging is stopped, updated or deleted.

### [Securing CI/CD runners through eBPF agent](https://www.conf42.com/Cloud_Native_2024_Mert_Coskuner_Cenk_Kalpakoglu_securing_ci_cd_runners)

By Mert Coskuner & Cenk Kalpakoglu.

- Malicious packages rose sharply year over year, with attackers using typosquatted packages, compromised pipeline tools and tampered artifacts to reach CI/CD pipelines.
- A North Korea-linked npm package copied a legitimate profiling library to steal browser credentials and then download a Python script for remote control.
- eBPF lets a security tool hook kernel calls without writing kernel modules, and its compile-once-run-everywhere model fits the newer Linux kernels on CI runners.
- Since most supply chain attacks need the network, hooking tcp_v4_connect and ip4_datagram_connect and deciding in a user-space policy engine can block exfiltration.
- The open source runner agent ships as a single binary or Docker image for GitHub Actions, blocking unapproved hosts while allowing GitHub meta IP ranges and artifact uploads.

### [Patterns for efficient serverless development](https://www.conf42.com/Cloud_Native_2024_Yan_Cui_patterns_efficient_serverless)

By Yan Cui.

- Local tests against mocks only check your assumptions; remote code testing runs Lambda code locally against real AWS services, keeping debuggers and avoiding full redeploys.
- Write tests that a test-mode environment variable can switch between remote code tests and end-to-end tests, so one suite also covers IAM, API Gateway schema validation and Cognito auth.
- Avoid Lambda layers for sharing code: they lack semantic versioning, evade security scanners, cap at five per function and still count toward the 250 MB limit.
- Prefer zip packages with managed runtimes, share code within a project through folders and across projects through a private npm registry.
- Use one AWS account per stage, or per team per stage, and spin up ephemeral environments per feature or CI run, letting CloudFormation name resources or suffixing names with the stage.

### [Unlock the Power of Serverless Computing with Cloud Functions](https://www.conf42.com/Cloud_Native_2024_Neel_Shah_unlock_power_serverless)

By Neel Shah.

- Serverless computing hands scaling and maintenance to the provider, with event-driven execution, automatic scaling and pay-per-execution pricing.
- Google Cloud Functions supports Node.js, Python, Go, Java and .NET, and can be triggered by HTTP requests, Cloud Storage, Firestore or Pub/Sub events.
- Typical uses include webhooks such as GitHub events posted to Slack, real-time polls during live matches, resizing uploaded images and IoT automation.
- Design stateless functions, keep dependencies lightweight and scanned, set up monitoring and logging, and tune execution time and timeout values through testing.
- Grant functions least-privilege IAM roles and keep secrets out of code in a key management service or Vault, and plan for cold starts before traffic spikes.

### [The Future of the Cloud is WebAssembly](https://www.conf42.com/Cloud_Native_2024_Sohan_Maheshwar_future_cloud_webassembly)

By Sohan Maheshwar.

- Containers are provisioned for peak load while average use is far lower, so they sit idle and waste money, and serverless functions add cold starts of roughly 250 to 500 ms.
- WebAssembly is a portable bytecode that runs in any compatible runtime such as Wasmtime, and WASI adds files, clocks and networking for server-side use while keeping a sandbox by default.
- With the open source Spin CLI, spin new, spin build and spin up create and test a serverless Wasm app locally, and spin deploy pushes it to the cloud.
- Wasm modules are tiny, about 2 MB for a Rust HTTP API, and start in about a millisecond, enabling far denser multi-tenant workloads than microVMs like Firecracker.
- SpinKube runs Spin apps on Kubernetes through a containerd shim, a runtime class manager and a Spin operator, and the enterprise version ran 5,000 apps on one node.

### [Cloud Computing and Serverless Programming](https://www.conf42.com/Cloud_Native_2024_Artem_Lebedev_cloud_computing_serverless)

By Artem Lebedev.

- AWS, Microsoft Azure and Google Cloud each offer 100 to 200+ services, with comparable building blocks such as EC2, Azure VMs and Compute Engine, and managed Kubernetes.
- Serverless platforms like AWS Lambda and Azure Functions bill only for actual executions, which absorbs traffic spikes and costs nothing when traffic is idle.
- Supercell runs its game infrastructure on AWS EC2 across multiple availability zones, storing up to 10 TB of game event data a day and scaling with player demand.
- Protect sensitive data in serverless apps with provider security guidelines, regular audits and strong identity and access management to meet HIPAA and GDPR.
- Limit vendor lock-in with containers and microservices, and control spend with AWS Cost Explorer or Azure Cost Management, budget alerts and resource cleanup.

## Conf42 Chaos Engineering 2024 (2024-02-15)

### [Enhancing Hypothesis Development Through Resilience Modeling](https://www.conf42.com/Chaos_Engineering_2024_Gunnar_Grosch_hypothesis_development_resilience_modeling)

By Gunnar Grosch.

- A resilience model documents the scenarios that could impact a system and the controls guarding against them, and AWS customers estimate it would have avoided over 65 incidents if built before go-live.
- Model the whole system, not just the architecture diagram: include automation like autoscaling and circuit breakers, CI/CD, monitoring and the human operators who can change the stack.
- Focus on critical user journeys and write failure modes from the business view using five templates: no function, over function, under function, intermittent function and unintentional function.
- Map each failure scenario to detective, preventive, corrective and testing controls; gaps such as a missing recovery procedure, as in the 2012 ELB control plane event, become visible.
- Turn scenario plus control into a testable if-then hypothesis, for example: if the cache evicts recent user sessions, operators are notified and the cache is right-sized.

### [Chaos Engineering in the Fast Lane: Accelerating Resilience with AI and eBPF](https://www.conf42.com/Chaos_Engineering_2024_Francesco_Sbaraglia_Michele_Dodic_accelerating_resilience_ebpf)

By Francesco Sbaraglia & Michele Dodic.

- eBPF makes the Linux kernel programmable without kernel changes, reboots or crashes, so every system call on a node can be observed, including inside containers and during chaos experiments.
- System calls captured by eBPF during a real production incident can be replayed to build chaos experiments that reproduce the incident far more accurately.
- Cilium network policies and eBPF programs can inject network isolation, I/O and pod resource exhaustion faults without killing pods or deploying extra tools, and the same signals can drive the big red stop button.
- Tetragon tracing policies for loaded libraries, capabilities, processes and TCP connections expose privilege escalation attempts and unexpected lateral connections during security chaos experiments.
- A generative AI chaos copilot fed with postmortems, incident history, eBPF data and live observability can draft hypotheses and experiment steps, which should always be validated with a dry run first.

### [Smart Chaos : Leveraging Generative AI in Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2024_Indika_Wimalasuriya_smart_chaos_generative_AI)

By Indika Wimalasuriya.

- Outages at Facebook, Fastly and Datadog show that heavy testing still misses failures, because QA teams test what they know and distributed systems fail in unknown ways.
- Measure everything during chaos experiments: observability, SLOs and the four golden signals of latency, traffic, errors and saturation, ideally in a production-identical environment.
- Using AWS PartyRock, a generative AI model given only an EV charging system's architecture diagram produced dependencies, steady-state definitions, hypotheses, experiments and blast radius estimates.
- Feeding live service maps such as CloudWatch X-Ray alongside architecture diagrams improves AI answers, since diagrams are often outdated, and picking a stronger model gives clearer output.
- An autonomous smart chaos workflow in CI/CD combines AI-generated hypotheses with a library of small experiment templates, starts with a small blast radius and keeps humans in the loop.

### [Resilient and well-architected apps with chaos engineering](https://www.conf42.com/Chaos_Engineering_2024_Kiranpreet_Chawla_resilient_apps)

By Kiranpreet Chawla.

- The reliability pillar of the AWS Well-Architected Framework recommends regularly injecting failures into pre-production and production environments, which is chaos engineering.
- After each experiment ask what happened, what the customer impact was, whether notifications held enough detail, and what could cut time to detect or remediate by 50%.
- Even a single EC2 instance benefits from an application load balancer and an Auto Scaling group, which add health checks and automatic replacement and make scaling out easier later.
- Stopping the only instance with AWS Fault Injection Simulator exposed both a full outage and missing alarms, fixed by adding a CloudWatch Synthetics canary and multiple instances behind the load balancer.
- Rerun the same experiment after each improvement to confirm the fix, then continue with multi-AZ deployment, better RDS availability and CI/CD.

### [MightyMeld Architecture 101: Crafting the Future of Frontend Development](https://www.conf42.com/Chaos_Engineering_2024_Opemipo_Disu_mightymeld_architecture_frontend)

By Opemipo Disu.

- MightyMeld is a visual development tool for React apps where components are dragged, dropped and edited while the source code is updated locally.
- The architecture has three parts: the Studio visual environment, the Scribe that generates and updates code, and the lightweight Envoy that launches and manages the app.
- Scribe and Envoy communicate over HTTPS and secure sockets, and the Studio sends edit requests to Scribe, which applies them to the local codebase.
- The MightyMeld plugin attaches to the Envoy, exposes the browser API, and works with build setups such as SWC, Remix and Next.js.
- MightyMeld works with any CSS library, such as Chakra UI or Tailwind, but users still need a solid understanding of JavaScript and React.

### [Chaos in the cloud](https://www.conf42.com/Chaos_Engineering_2024_Bent_Krause_Oliver_Steenbuck_chaos_cloud)

By Bent Krause & Oliver Steenbuck.

- In-process and agent-based chaos tools test application code well, but cloud-level experiments also reveal service limits, scaling failure points and whether disaster recovery to another region works.
- Availability zones have independent power and networking, so spreading load balancer targets and a primary and standby database across zones makes an app resilient to a single zone failure.
- AWS Fault Injection Simulator added cross-region connectivity disruption and availability zone power interruption scenarios for testing multi-region and zonal resilience.
- In the demo a single EKS pod failed completely when its zone's subnets were cut off; two replicas with an anti-affinity rule across zones limited the outage to a few seconds of load balancer health checks.
- Start with single-action templates, test in an environment architected like production, and limit blast radius with least-privilege IAM and alarm-based stop conditions.

### [Bring Chaos Engineering to Your Organization in a Fun and Continuous Way](https://www.conf42.com/Chaos_Engineering_2024_Long_Zhang_Kristina_Kondrashevich_organization_fun_continuous)

By Long Zhang & Kristina Kondrashevich.

- Electrolux first consolidated teams using different monitoring tools across AWS, Azure, IBM and Google Cloud into one observability platform, Datadog, for end-to-end tracing from appliance to mobile app.
- A capture-the-flag chaos game day in staging used injected log lines, metrics or exception methods as flags, with failures reported from the end user's view and hints that lower the score.
- The first game day involved 41 developers from 12 teams in four countries, seven experiments and 181 submissions, and even surfaced resilience issues nobody had injected.
- After the game day teams added real user monitoring, monitors and alerts on their own, and incidents dropped by 33%, helped also by better incident management.
- To make chaos continuous, experiments became a feature of the Backstage internal developer platform, using the Litmus Chaos Backstage plugin with LitmusChaos 3 for multi-tenant fault injection.

### [Chaos engineering war games – prepare for the unexpected](https://www.conf42.com/Chaos_Engineering_2024_Gabor_Gerencser_war_games)

By Gabor Gerencser.

- Chaos engineering war games are fire drills for software organizations, and Vodafone UK runs them as tabletop exercises and as environment-based games lasting up to 6 hours.
- Tabletop exercises are a cheap way to start: one to two hours, no environment needed, ideally under 30 people, with a scribe instead of a recording so participants speak openly.
- Do not war-game known issues or move to production too early: fix known problems first, use a test environment until incidents are rare, and never let people without domain knowledge play in production.
- Keep scenarios simple, such as a slow API response that leads to adding a circuit breaker, using Chaos Toolkit or manual console changes, plus primary and backup participants from each team.
- Gamification like timed contests, chance cards that break the CI/CD pipeline or chat tool, and leaderboards keeps people engaged, while reports, tracked fixes and retests turn findings into lasting improvements.

### [Implementing Chaos Engineering in a Risk Averse Culture](https://www.conf42.com/Chaos_Engineering_2024_Kyle_Shelton_risk_averse_culture)

By Kyle Shelton.

- Define and observe a steady state before any chaos work; without a solid observability foundation to score the system, experiments will not succeed.
- Use published AWS and Google service events as a starting list of real-world failures to test, then automate experiments and keep the blast radius small.
- Recognize the conservative mindset: bottom-line-first leadership, teams worn out by constant paging, and slow change boards with weeks-long maintenance windows.
- Sell chaos engineering through total cost of ownership and business language, and ask for a small pilot in a sandbox to show controlled, early wins before bigger experiments.
- At Splunk, a $5 million duplicate environment with 4 PB of data let a team rehearse and break a migration of the largest customer, which then went flawlessly and returned about a 10x margin on Graviton instances.

### [Chaos Validation Made Easy: Plug & Play with Resilience Probes](https://www.conf42.com/Chaos_Engineering_2024_Neelanjan_Manna_Sayan_Mondal_chaos_validation_resilience_probes)

By Neelanjan Manna & Sayan Mondal.

- Resilience probes are reusable checks written once and attached to any number of chaos faults, so validation logic is not rebuilt for every experiment.
- Probe modes control timing: SOT runs before chaos, EOT after it, Edge both before and after, On Chaos during the fault, and Continuous throughout the whole run.
- Kubernetes probes include HTTP, CMD, Kubernetes, Prometheus, Datadog, Dynatrace and SLO types, the last one able to validate an error budget during chaos.
- In a pod-delete demo on the cart service of the Online Boutique app, a Prometheus probe expecting at least 90% success read 88.33% and failed, giving a resilience score of 75.
- Developers should start chaos experiments early in development while SREs make them scale through CI/CD pipelines into staging and production.

### [Shaping Tomorrow: Exploring the Advancements and Persistent Effects of Industrial Equipment Modeling](https://www.conf42.com/Chaos_Engineering_2024_Eugene_Lykov_shaping_tomorrow_advancements)

By Eugene Lykov.

- Rotary equipment such as compressors and pumps is hard to simulate because each machine has unique performance curves that shift with rotation speed, impeller design and parallel or series operation.
- Most process simulation software is proprietary and closed, oversimplifies rotary equipment, and leaves companies waiting years for vendor changes or building their own models.
- A custom Python model of 16 MW gas-turbine-driven compressors approximated performance curves to calculate precise fuel gas consumption across the whole operating range.
- The model was plugged into the existing Petroleum Experts modeling stack through its OpenServer interface, which had originally been used only to extract reports.
- Deducting a fixed percentage for own fuel use over a 20-year oil and gas production profile can cost up to hundreds of millions of dollars a year and can miss the right moment to abandon production.

### [Security Chaos Engineering: How to Fix Things (you didn't know were broken) and Make Friends While Doing It](https://www.conf42.com/Chaos_Engineering_2024_David_Lavezzo_security_fix_things)

By David Lavezzo.

- The Verizon DBIR repeatedly shows misconfigurations, not vulnerabilities, as the leading cause of breaches, so validate that security tools actually work instead of assuming a purchase covers the gap.
- Do not measure detection through real incidents or blame users for clicking links; build systems resilient enough that one click or one untrusted macro cannot bring down the environment.
- Build experiments from threat intel such as The DFIR Report using safe stand-ins like EICAR or Mimikatz, never real malware, and score which layers of defense produced telemetry.
- A blocked payload at the endpoint still means every earlier layer failed; use MITRE ATT&CK and D3FEND to map coverage, then automate experiments to baseline and detect drift.
- Security chaos results help hunt, architecture, operations and product teams, and make compliance a byproduct: compliant because you are secure, not secure because you are compliant.

### [Chaos Engineering and Service Ownership at Enterprise Scale](https://www.conf42.com/Chaos_Engineering_2024_Jay_Hankins_service_ownership_enterprise)

By Jay Hankins.

- Moving to Hyperforce removed shell access and made service owners responsible for end-to-end health, so Salesforce shifted chaos engineering left to a self-service platform for service owners.
- With the core CRM product spread across about 80 AWS accounts and multi-tenant Kubernetes clusters, the platform must run attacks across many accounts, namespaces and clusters at once without owners needing cluster internals.
- Use SSO, RBAC and a consistent tagging scheme so service owners can only attack resources they own, keeping shared services and worker nodes out of the blast radius.
- Integrate the chaos platform with change and incident management to refuse attacks during incidents or maintenance, and measure experiments with the same SLOs and monitors used in production.
- Central game day teams still add value with organizational chaos, such as making the first person paged unavailable or taking the runbook wiki offline, and by helping owners scope attacks.

### [Chaos Engineering at Citi Bank](https://www.conf42.com/Chaos_Engineering_2024_Charles_Akl_citi_bank)

By Charles Akl.

- Citi runs a monthly production game day that uses Ansible playbooks for a one-touch failover and serves the whole day from a single data center to find the ecosystem's real threshold.
- Wheels of misfortune gather incident management, problem management, product, SRE and performance teams to role-play major outages, with one recorded exercise per quarter.
- In lower environments Gremlin attacks such as high CPU are injected partway through a steady load test, for example 100 transactions per second over 30 minutes, to compare response times.
- Cover resource attacks (CPU, memory, I/O), state attacks (process kill, time travel) and network attacks (latency, packet loss, black hole), and check what end users see when a core database goes down.

### [Selling your Company on Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2024_Andrew_Benoit_selling_company)

By Andrew Benoit.

- Enterprise software purchases are now election-like processes with many stakeholders, so map each persona and focus on the mobilizers: go-getters, teachers and skeptics.
- Do not avoid the skeptic: skeptics who feel skirted around can delay a deal at the last minute, while persuading them with data often wins over the whole group.
- Pitch measurable business outcomes such as higher availability or lower mean time to resolution, and avoid the loaded word chaos, which delayed one company's funding by six months.
- Attach fault injection to initiatives that already have budget and visibility, such as cloud migrations, observability spend, disaster recovery testing and engineer education.
- Build a conservative ROI case, for example using $5,000 per hour of downtime against an enterprise average near $9,000, plus an implementation plan with starting apps, success metrics and resources.

### [Chaos multi-domain scenarios and its business impacts](https://www.conf42.com/Chaos_Engineering_2024_Tejendra_Bhandari_multidomain_scenarios)

By Tejendra Bhandari.

- Drive chaos experiments from business requirements and start with the organization's most painful area, found through teams that work across many services.
- Convert findings into revenue terms, for example showing that 30% of transactions are rejected during a high-availability failover and pricing the lost sales and engineer days.
- Publish impact artifacts across the organization repeatedly so teams on the same platform, such as AWS, learn about risks they did not know they faced.
- Package generic, easy-to-run experiments into CI/CD pipelines so teams run them without editing them, which reduces friction and grows adoption.
- Chain experiments in depth, hitting infrastructure, then the network layer, then the API and application layer, to get an end-to-end view of resilience.

### [Embracing Resilience: Unleashing the Power of Chaos Engineering in CD Pipelines](https://www.conf42.com/Chaos_Engineering_2024_Saranya_Jena_Sarthak_Jain_embracing_resilience_power_cd_pipelines)

By Saranya Jena & Sarthak Jain.

- Downtime costs about $5,600 per minute on average according to Gartner, and 39% of customers avoid a product after a bad experience.
- A chaos step in the CD pipeline gives continuous validation; running chaos once or twice is like going to the gym on New Year's Day and expecting to stay fit all year.
- Set an expected resilience score on the chaos step, chosen from the scores of earlier experiment runs, so the step fails when the actual score falls short.
- Configure a failure strategy on the chaos step: in production roll back to the last healthy deployment, while in QA it can be ignored, retried or marked as success.
- The pipeline can be triggered automatically by a webhook on deployment changes, and the chaos step can also run from GitLab through the available APIs.

### [Building Resilient Systems with Serverless Web Development](https://www.conf42.com/Chaos_Engineering_2024_Olumide_Akinremi_resilient_systems_serverless_web_development)

By Olumide Akinremi.

- Deliberately inject failures into the frontend, such as a backend that returns no data or a request that times out, to see how the user-facing app responds.
- Adding features does not make an app more resilient; each new feature adds interactions that can break what users already rely on.
- Map which services each part of the app depends on, so a down authentication service still lets users stream and browse recommendations.
- Hide UI elements that make no sense without their data, such as a follow button when the profile name and picture failed to load.
- When the core data a page depends on, like the main user profile, cannot be fetched, fail the whole page gracefully instead of showing confusing partial sections.

### [Revolutionizing Software Development: Integrating Chaos Engineering and Feature Flags for Enhanced Reliability and Agile Response](https://www.conf42.com/Chaos_Engineering_2024_Matthew_Schillerstrom_feature_flags_reliability_agile_response)

By Matthew Schillerstrom.

- Run a tabletop incident exercise on a whiteboard before any chaos experiment to map every step a team takes to get back to the happy path.
- Separate deploy from release with feature flags, so a single bad feature is switched off instead of forcing a full rollback of a deployment holding many features.
- Cloud infrastructure spending rose 23% in 2023, and incidents drive it up further as teams over-provision servers to recover.
- Use chaos engineering to answer concrete questions: where the single points of failure are, what happens when a Kubernetes pod restarts, and whether dashboards and paging work.
- Open source CNCF tools LitmusChaos and OpenFeature let teams combine chaos experiments and feature flags in one release workflow.

### [Chaos Engineering for Developers: Breaking Systems for Resilience](https://www.conf42.com/Chaos_Engineering_2024_Dhiraj_Kumar_Jain_developers_breaking_systems)

By Dhiraj Kumar Jain.

- Chaos testing only injects failures; chaos engineering adds observability, hypotheses and fixes, and a Gremlin survey links it to 45% lower MTTR and 41% lower MTTD.
- Developers should think chaos while designing and coding small modules, injecting failures early so resilience compounds into more nines for the whole system.
- Run a controlled experiment in five steps: set the boundary and scope, build a failure model of dependencies, list external and internal dependency failures, inject failures, then monitor and evaluate.
- For a CRUD microservice, replicate the database across zones and regions, add a cache to serve stale data during outages, and run at least three instances across three zones to survive an AZ plus one failure.
- Add randomness to fault injection, such as intermittent outages that spread like a data center fire, and run a post-incident analysis after every experiment.

### [Pushing Your Streaming Platform to the Limit](https://www.conf42.com/Chaos_Engineering_2024_Elad_Leev_pushing_streaming_platform)

By Elad Leev.

- Vendor benchmarks are marketing; run your own on the same machine types, cluster size and JVM as production, because message size, traffic pattern and client configs change results completely.
- Benchmark against your peak traffic plus a buffer, ideally with N-1 nodes, and define SLOs such as acceptable end-to-end latency and what counts as downtime before you start.
- Use Brendan Gregg's USE method, checking utilization, saturation and errors for CPU, memory, disk and network, to find the limiting factor quickly.
- The Linux Foundation's OpenMessaging Benchmark runs the same portable workloads against Kafka, Pulsar, RabbitMQ or NATS, with a driver assigning tasks to scalable worker pods deployed by Helm chart.
- Stress tests also validate that Grafana or Datadog dashboards survive extreme load, show how much adding brokers helps, and let you tune settings like linger.ms and batch size for latency.

### [Unix shell - We can do better now](https://www.conf42.com/Chaos_Engineering_2024_Ilya_Sher_unix_shell)

By Ilya Sher.

- The Unix shell has two separate problems: an outdated programming language with arcane syntax, weak error handling and no structured data, and a user interface still built on the telegraph's text-in, text-out paradigm.
- Terminals moved from teleprinters to video displays without rethinking the model; the VT52's cursor movement around 1975 inspired full-screen editing, but the shell still treats the screen like paper.
- An interactive shell could render outputs as semantic objects, like links on the web, where plugins supply context menus and default actions for types such as an AWS CodePipeline pipeline.
- Interactions should be recorded at the highest semantic level, like the pipeline with status failed instead of a specific instance ID, so replays still work tomorrow.
- Understanding command output is feasible: shells already interpret exit codes, and command line completion needed per-program semantic plugins of similar scale.

## Conf42 DevOps 2024 (2024-01-25)

### [The 2024 Kubernetes Benchmark Report](https://www.conf42.com/DevOps_2024_Joe_Pelletier_kubernetes_benchmark_report)

By Joe Pelletier.

- 37% of organizations have 50% or more of their containers over-provisioned, largely because developers guess resource requests and limits without feedback loops.
- 78% of organizations have at least 10% of workloads missing CPU requests, up from about 50% the year before, a gap that pull request or admission-time guardrails can close.
- About 66% of liveness and 69% of readiness probes are missing in deployments, and missing replicas or risky settings often spread when teams copy and paste manifests.
- Running as root is declining: 30% of organizations run 70% or more of containers as root, down from 44%, while near-complete image scan coverage rose from 64% to about 84% of organizations.
- Network policy adoption is split: about a third of organizations have under 10% of workloads without one, but most still leave over half their workloads able to talk to any pod.

### [Elevating Excellence of Kong Gateway: Performance Enhancement and Best Practices](https://www.conf42.com/DevOps_2024_Wenchao_Xiang_kong_gateway_performance_enhancement)

By Wenchao Xiang.

- The Prometheus plugin in Kong 3.4 cut P99 latency with large route counts by pooling temporary tables, yielding the CPU in hot paths and replacing functions LuaJIT cannot compile.
- The rate limiting plugin buffers counters in an in-memory batch queue and flushes them to external storage asynchronously at a configurable sync rate instead of on every request.
- The expression-based ATC router written in Rust, with smarter conditional rebuilds, reduced P99 latency from 1.5 seconds to 0.1 seconds in a test with 10,000 routes.
- Moving configuration from shared memory to LMDB lowered memory use and added transactional storage, and a pure Lua publish-subscribe event library removed shared memory lock overhead between workers.
- Daily benchmarks on dedicated bare metal compare results statistically to catch regressions, then flame graphs pinpoint the cause; for large payloads, raise the request and response buffer sizes to avoid disk buffering.

### [Developers, don't toil, Automate!](https://www.conf42.com/DevOps_2024_Dylan_Etkin_dont_toil_automate)

By Dylan Etkin.

- Developer toil shows up as repeated manual steps, context switches like pinging everyone involved before a deploy, and keeping state in sync across Jira, Slack and wikis.
- Good developer experience automations enforce agreed team norms, are low lift so they can be treated as experiments, and work across the existing toolchain from issue tracker to CI/CD and PagerDuty.
- Guardrails set binary boundaries, such as requiring an issue key in every pull request title or capping changed files per pull request to keep batch size small.
- Notifications should nudge behavior at the right moment, for example warning at day eight when draft pull requests should close by day ten, or before a 10-hour review goal expires.
- Using PagerDuty as the source of truth to block merges in GitHub during an incident stops developers from deploying on top of a fire, which Slack announcements alone fail to do.

### [AI Integration for Developers: Leveraging ChatGPT and Copilot in Your Long-Term Projects](https://www.conf42.com/DevOps_2024_MihaelaRoxana_Ghidersa_integration_leveraging_chatgpt)

By Mihaela-Roxana Ghidersa.

- Effective prompting needs clear instructions, specific criteria, the desired format such as JSON, and often a persona like an experienced software architect to shape the answer.
- ChatGPT keeps conversation context, so follow-ups like make it shorter or a presentation outline for the first principle build on earlier answers without restating them.
- GitHub Copilot reads surrounding code and comments to suggest completions, explain selected code, write unit tests and generate sample data, but gives generic output in projects with little context.
- Integrate AI tools gradually: try them on small projects first, check they fit the team's expertise and existing systems, and apply quality control to every output.
- Use AI to enhance rather than replace developer skills, while addressing data privacy, bias, security risks and the environmental cost of scaling AI infrastructure.

### [AI as a Catalyst: Redefining Resource Management in DevOps](https://www.conf42.com/DevOps_2024_Saurav_Panda_catalyst_resource_management)

By Saurav Panda.

- AI can turn a natural language request into infrastructure as code, for example identifying the DynamoDB table, Lambda functions, API Gateway and IAM policies for a serverless API and producing a roughly 400-line Terraform file.
- Feeding historical usage patterns and performance metrics to AI helps anticipate demand and right-size resource allocation with minimal human intervention.
- AI can generate least privilege IAM policies from a plain description of the services and permissions needed, and analyze how services connect to tighten access.
- AI speeds security and compliance work by scanning large codebases for vulnerabilities and automating both standard and custom compliance checks.
- Self-healing systems combine predictive analytics and anomaly detection to flag or fix issues before they escalate, reducing downtime and manual intervention.

### [Player Piano - The World of ADW & ATP](https://www.conf42.com/DevOps_2024_Rich_Niemiec_player_piano_adw_atp)

By Rich Niemiec.

- Oracle Autonomous Data Warehouse uses columnar, in-memory storage suited to analytics and summaries, while Autonomous Transaction Processing uses row format, caching and automatic indexing for fast single-record lookups.
- An autonomous database provisioned in about two minutes in the demo, stopped in 25 seconds and scaled CPUs from a menu, with automatic patching, tuning, backups and encryption built in.
- Real Application Clusters and Active Data Guard give automatic node and cross-region failover, and refreshable clones keep a copy updated from the main database.
- Start machine learning from the business problem, pick a function such as classification or anomaly detection, then an algorithm like a support vector machine, training on 60% of the data and testing on 40%.
- Even with autonomous databases, DBAs and DevOps engineers stay essential: tune before moving to the cloud, watch cloud spend, shut down unused resources and own security policies.

### [Reduce Toil by Improving Your Automation](https://www.conf42.com/DevOps_2024_Mandi_Walls_improve_automation_reduce_toil)

By Mandi Walls.

- Turning cloud ops and FinOps expertise into self-service jobs lets a developer request an environment with one click, with the budget check automated and every run logged for audit.
- Good automation follows software practices: testable, flexible rather than hard coded, kept in version control, consistent across related systems, repeatable and auditable.
- Automation for delegation is an internal product: support how users work, return helpful errors such as being over budget, avoid jargon and keep naming and options consistent.
- Pick what to automate by plotting tasks from simple to complex and from read-only to high impact, or by how often a task runs and how long it takes; rare quarterly jobs benefit too.
- Automation matures from human initiated, to triggered with oversight, to running with a human fallback, and finally to tasks reported only as metrics rather than tickets.

### [Declarative everything: a GitOps/automation-based approach to building efficient developer platforms](https://www.conf42.com/DevOps_2024_Debosmit_Ray_gitops_automation_efficient_platforms)

By Debosmit Ray.

- GitOps keeps environment configuration right next to the application source code, so every stage of the software development lifecycle can be created and torn down automatically from the same golden path.
- Shared pre-production environments cause confusing failures when one engineer's front-end change meets another's database migration; ephemeral per-branch environments test each change in isolation.
- When an ephemeral environment is built from unchanged config, any test failure must come from the engineer's own change, not from drift in shared infrastructure.
- Containerizing the inner dev loop can stretch a 5-minute iteration to 9 minutes, cutting a 6-hour day from 72 to 40 iterations, a 45% loss of productive cycles.
- Production-like environments where a service running in the IDE with a debugger sits inside the real microservice call chain catch issues in the inner loop, before costly context switches.

### [Automated ‘Grenade Testing’ for Platform Components](https://www.conf42.com/DevOps_2024_Jonathan_Mounty_automared_grenade_testing_platform)

By Jonathan Mounty.

- At the scale of hundreds of Kubernetes clusters, version combinations of Terraform, Ansible, Kubespray and Helm tooling become a critical failure point that unit tests and per-team integration environments cannot cover affordably.
- Grenade testing automatically spins up a minimal cluster whenever a core component like the base image or provisioning tool is released, using the latest versions of everything else, and checks the control plane is healthy.
- Automating this pipeline shortens the time to detect incompatible versions from potentially weeks to hours and produces a record of version combinations known to work together.
- Keeping the latest successful grenade cluster running lets new Helm chart versions and plug-in checks be tested against a real cluster, with passing bumps auto-merged into the integration environment.
- Grenade testing complements rather than replaces integration, system and acceptance testing: it does not validate application behavior, and large version deltas still need engineers to pinpoint the faulting change.

### [Efficiency in Motion: Mastering Continuous Delivery without Compromising Stability](https://www.conf42.com/DevOps_2024_Naresh_Waswani_continuous_delivery_stability)

By Naresh Waswani.

- Deploying many microservices together on release day is a distributed monolith, caused by wrong service boundaries, shared data stores, too many shared libraries or a fixed release cadence.
- Separate deployment from release: put every feature behind a feature flag that defaults to off, deploy each service as soon as its code is ready, and turn the flag on when the business is ready.
- Feature flags enable trunk-based development, dark and beta launches for selected customers, and testing in production for a single test user when lower environments cannot cover an integration.
- Testing every flag combination is impossible, so pick core use cases and services and verify they work with their flags both on and off.
- Govern flags with clear naming, a planned lifetime enforced by fitness functions, product owners controlling production toggles, and observability and resiliency built in from day zero.

### [Accelerating Software Delivery: Why Your Team is Slowing Down](https://www.conf42.com/DevOps_2024_Ewald_Verhoeven_software_delivery_team)

By Ewald Verhoeven.

- Warning signs of a slowing team include dedicated bug sprints, backlog items older than twelve months, work piling up in the testing column, and finishing less than 90% of planned work.
- Technical debt falls into a prudent-reckless and deliberate-accidental quadrant; only take it on deliberately with a plan to pay it back, and never ignore debt once discovered.
- Put technical debt items at the top of the sprint backlog every sprint and finish them first, because unpaid debt, like a disabled flaky test, feeds a cycle of more bugs and hotfixes.
- The definition of done is a good place to find automation candidates, such as release notes, manual tests, quality gates and peer review checks.
- An AHP matrix turns pairwise team comparisons into criteria weights, and a Pugh matrix then scores options like Pact, PactFlow and Postman against a baseline to replace opinion-driven decisions.

### [Maximize CI/CD Efficiency: Reusable Templates with Azure Pipelines](https://www.conf42.com/DevOps_2024_Travis_Gosselin_cicd_efficiency_templates_azure)

By Travis Gosselin.

- Most pipeline steps such as versioning, private package access, artifact pushes, tagging and notifications are identical across services, so put them in YAML templates instead of copying them between repositories.
- In Azure Pipelines, stages run in sequence and jobs run in parallel by default; use deployment jobs for deploys so they connect to environments and their checks.
- Know the three variable syntaxes: template expressions render first at compile time, runtime expressions in between, and macro syntax last at task execution.
- Host shared templates in a locked-down repository referenced as a resource, and version them by putting the major version in the file name so each template evolves independently without explicit refs.
- Extending a base template lets the platform team inject required steps into every job and reject disallowed tasks such as raw bash, codifying security and best practices; one company runs over 2,000 pipeline definitions this way.

### [Demystifying Modernisation: True Potential of Cloud Technology](https://www.conf42.com/DevOps_2024_Anupam_Phoghat_demystifying_modernisation_cloud)

By Anupam Phoghat.

- Digital modernization is more than migrating to the cloud: it combines application, infrastructure and data modernization as interconnected parts.
- Infrastructure modernization means containers on Kubernetes, infrastructure as code with Terraform and Packer, and serverless platforms such as Cloud Run and Cloud Functions.
- Data modernization moves workloads to warehouses like BigQuery, data lakes on Cloud Storage with Dataflow and Dataproc, and real-time streaming with Pub/Sub.
- The migration Rs range from retire, retain and rehost (lift and shift) to replatform, repurchase with SaaS, and rearchitect, which costs the most but delivers cloud-native benefits.
- Cloud migration is usually triggered by an expiring data center lease, while application modernization is driven by performance problems or the need for new capabilities.

### [Azure DevOps - Easy to Build Private Agents at Scale](https://www.conf42.com/DevOps_2024_Karol_Pieciukiewicz_azure_devops_private_agents)

By Karol Pieciukiewicz.

- Self-hosted Azure DevOps agents are required when builds must reach network-isolated resources or need more CPU and memory; extra self-hosted licenses cost 15 US dollars a month versus 40 for Microsoft-hosted.
- Azure Container Instances agents are a one-command setup but cannot build Docker images, AKS with KEDA scales on queue length but is complex, and virtual machine scale sets balance ease, Docker support and cost.
- The open source runner-images repository that builds GitHub-hosted runners and Microsoft-hosted agents can be built with Packer into a golden image, including tests that fail the build if a tool breaks.
- Store each golden image as a version in an Azure Compute Gallery so teams can move between agent pools gradually; the scale set needs overprovisioning off and manual upgrade mode.
- Enable tearing down each VM after use so every build gets a clean agent; a pool of up to 15 agents cost about 150 US dollars a month, roughly 10 dollars per agent.

### [Positive and Constructive Feedback - How You Had It All Wrong!](https://www.conf42.com/DevOps_2024_Yasia_Romanets_positive_constructive_feedback)

By Yasia Romanets.

- The standards-devotion matrix places you by how high your standards are and how devoted you are to someone's success; high standards with high devotion is the goal, while most managers swing between severity and fidelity.
- Raise devotion through inquiry: ask people how you can help them succeed and what opportunities you can create, because the currency of care is attention.
- Feedback norms vary by culture, from very direct in the Netherlands to very indirect in Japan, so avoid techniques like the compliment sandwich.
- Reframe feedback as positive reinforcement, catching someone doing well and saying do more of this, and constructive advice: specific, non-judgmental, about ten seconds long and given as soon as possible.
- Keep a five to one ratio of positive reinforcement to constructive advice, so advice given once a day needs reinforcement five times a day to stay credible.

### [Athens to Algorithms: Zeno as a Tech Leader](https://www.conf42.com/DevOps_2024_Andrew_Murphy_athens__algorithms__zeno__tech_leader)

By Andrew Murphy.

- Stoicism, founded by Zeno of Citium, rests on three tenets: the dichotomy of control, taking responsibility for your judgments, and living with arete, which together lead toward eudaimonia.
- Leaders control how they manage and develop their team, but not inherited team dynamics, market conditions or client decisions, so energy belongs where it can make a difference.
- Instead of resenting client decisions, build teams, systems and software that respond well to change.
- Events and the emotions they trigger are hard to control, but the actions and reactions that follow are yours, which is the core of emotional resilience.
- Openly working on your own improvement sets an example and shows the team that admitting flaws and growing is expected.

### [A River Runs Through It: What I Learned About DevOps Ecologies from Standing in Cold Water](https://www.conf42.com/DevOps_2024_Brian_Walter_river_runs_through_it)

By Brian Walter.

- Sociotechnical systems theory treats people, teams, code and infrastructure as one interconnected system, and DevOps has its roots in it.
- A volunteer-run fish hatchery answering to more than a dozen agencies and interest groups shows the same stakeholder politics DevOps teams face, where shared goals and compromise keep work moving.
- Introverts can thrive in collaboration-heavy DevOps work by leaning on asynchronous communication, deliberate writing and real-time context maps instead of large incident bridges.
- Like anglers reading water flow, insects and fish behavior, DevOps teams should view the whole delivery lifecycle as one system and adjust in small steps based on monitoring and user feedback.
- Failures are often human rather than technical, so resilience comes from documenting incidents, learning from them and treating colleagues with empathy.

### [Unlocking Agile Efficiency: DevOps Speedup with GIT](https://www.conf42.com/DevOps_2024_Jhonnatan_Gil_Chaves_agile_efficiency_git)

By Jhonnatan Gil Chaves.

- DevOps only works on top of an agile culture of small requirements, small teams, fast customer feedback and quick releases; it rests on culture, automation, lean, measurement and sharing.
- A version control system is not just for developers: once infrastructure, automation and security live as code in Git, every team can collaborate through the same workflow.
- Continuous integration ends when code pulled from version control is compiled, tested and packaged as an artifact; continuous delivery then deploys that artifact to Kubernetes, Docker or VMs.
- GitHub organizations can be managed as code with OpenTofu, Terraform or Pulumi via the GitHub API, creating template repositories, teams, access and branch protection rules in minutes.
- Pin tool versions per repository with an asdf .tool-versions file and generate module documentation automatically with terraform-docs.

### [0 to 60 on Day 1: The Promise of Software Factories](https://www.conf42.com/DevOps_2024_Murali_Mallina_060_on_day1)

By Murali Mallina.

- A software factory lets a team request a project by name and pick a boilerplate, then get a repository, branch, CI/CD hooks, a deployed environment and a DNS name for the service on day one.
- Cover the full lifecycle, not just build and deploy: add research capabilities like data analytics and policies, and design capabilities like a design system and branding, to knowledge, infrastructure, workflow and governance.
- Start with the catalog: gather scripts, generators, starters and wiki pages into one self-service place, then add automated infrastructure and finally governance guardrails that do not slow innovation.
- Prefer managed and serverless cloud services, such as AWS Service Catalog, over self-hosting many CNCF projects, since each extra service raises total cost of ownership sharply.
- Map the current idea-to-deployment journey with a value stream map, automate the most expensive steps first, and win buy-in by showing a working MVP rather than pitching the whole platform.

### [Looking Back at a Lifetime of Poor Tech Choices](https://www.conf42.com/DevOps_2024_Leon_Adato_poor_tech_choices)

By Leon Adato.

- Some choices really are bad: having no backups, treating replicas, mirrors or RAID as backups, and moving fast and breaking things in production instead of a test environment.
- Skills from seemingly dead-end technology carry forward: learning vi opened a Unix job, and WordPerfect reveal codes made HTML easy to pick up later.
- Struggling with a poorly integrated monitoring stack teaches lasting lessons about integration, data types, transforms and how a tool's underlying architecture limits what it can do.
- When a change breaks production, own it immediately and stay to help; trying to hide a mistake fails because there is always a log file.
- Technical fear of missing out causes hesitation, but working with the technology available now offers more opportunity than waiting for the next thing.

### [Deep Dive into Kubernetes Operators: Learning the "Why", "How" & "What" of DevOps's Best Friend](https://www.conf42.com/DevOps_2024_Rohit_Mishra_deepdive_kubernetes_operators)

By Rohit Mishra.

- Kubernetes control loops watch API objects and reconcile the desired state stored in etcd with the observed state, such as recreating a crashed replica so a deployment keeps three pods.
- Every controller is built from informers that watch state changes, work queues that queue and retry them, and events that represent create, update and delete operations.
- Kubernetes avoids locking through optimistic concurrency: writes carry a resource version, stale updates are rejected, and the controller requeues, refetches and retries.
- An operator pairs a custom resource, defined and validated by a CustomResourceDefinition schema, with a custom controller that encodes operational knowledge like backups and point-in-time recovery.
- Operator SDK, built on Kubebuilder, scaffolds CRDs, RBAC and controller code in Go, Ansible or Helm, and Python developers can use Kopf; set owner references so child resources are deleted with the custom resource.

### [Cocktail of Environments: How to Mix Test and Development Environments and Stay Alive](https://www.conf42.com/DevOps_2024_Aleksandr_Tarasov_Dmitry_Ulianov_cocktail_of_environments_mixtest)

By Aleksandr Tarasov & Dmitry Ulianov.

- Instead of a separate staging cluster, one Kubernetes cluster can hold a stable dev environment mirroring production versions, plus logical environments for release candidates and feature branches.
- A routing header or cookie naming the service and branch lets Istio send requests to a branch version, with a VirtualService merge operator adding routes from each branch's Helm chart.
- For third-party webhooks, either build a fake of the external service or put a smart proxy in between that uses a correlation ID such as an order ID to route callbacks to the right version.
- Event routing uses one topic with a subscription per branch and per release candidate, plus a shared library that propagates the routing key and lets the stable version handle events for branches that do not exist.
- Per-branch databases restored from nightly dumps isolate test data; the approach cuts infrastructure costs by about 10 to 20 percent but raises cognitive load for developers and QA engineers.

### [The CTO DevOps Handbook: Simple Principles and Examples](https://www.conf42.com/DevOps_2024_Michael_Zion_cto_handbook_principles_examples)

By Michael Zion.

- A practical definition of DevOps: developers operate the system, meaning provision, deploy, monitor, secure, configure and scale, while DevOps engineers enable them and operate part of it themselves.
- Balance the DevOps engineer's time between enabler, doer and automator; tools give more leverage than knowledge, and enabling others gives far more leverage than doing tasks by hand.
- The biggest time-saving tools have native state management like Terraform, Kubernetes or Pulumi, a large community with good docs, and multiple interfaces such as API, CLI and UI.
- Set a one-click environment as a goal so anyone can spin up a full copy of the system to test a change, which suits B2B clients needing their own cloud accounts.
- When end-to-end tests per pull request get slow and costly, split deployments into shared resources like the database and cluster and environment-specific resources like the application.

### [Bootstrapping Clusters with EKS Blueprints](https://www.conf42.com/DevOps_2024_Samuel_Baruffi_bootstrapping_clusters_eks_blueprints)

By Samuel Baruffi.

- Amazon EKS runs the control plane for you, with etcd replicated across availability zones and a 99.95% SLA, leaving the data plane to managed node groups, Fargate or Karpenter.
- Karpenter can launch a mix of EC2 instance types, including Spot, based on workload needs, while each managed node group is tied to a single instance type family.
- EKS Blueprints is an open source framework in Terraform or CDK that creates the VPC and cluster, installs add-ons like Metrics Server or Kubecost in a couple of lines, and sets up teams.
- Team definitions give the platform team admin access and dev teams read-only namespaces with resource quotas and limit ranges, leaving writes to GitOps tools like Argo CD or Flux.
- Adding an add-on such as the AWS Load Balancer Controller means uncommenting one line and re-running Terraform, and the same code replicates clusters across accounts and regions.

### [Multiple Terraform Projects in a Mono-Repo. How to Survive a Mess?](https://www.conf42.com/DevOps_2024_Dmytro_Prekrasnyi_multiple_terraform_projects)

By Dmytro Prekrasnyi.

- Mono-repos with many Terraform projects suffer from mixed Terraform versions, inconsistent workspace names and folder layouts, and workspace combinations nobody can see in version control.
- Terraform Cloud is pricey and still leaves workspaces hard to see, while Terragrunt, Terramate and Terraspace add their own required files and structure overhead.
- Borrowing the Docker Compose idea, a YAML config of defaults and per-project aliases can run Terraform inside Docker, so each alias pins its own Terraform version, path, workspace and tfvars file.
- Wrapping plan and apply to chain init, workspace selection, format check and validation shifts checks left and reduces CI validation failures.
- Before and after hooks handle edge cases, such as deleting the .terraform folder when switching between different backend configs for an experimental state.

### [A Centralised Solution for Access Management Across Multitude of Clusters and Tenants](https://www.conf42.com/DevOps_2024_Gianluca_Mardente_centralised_access_management)

By Gianluca Mardente.

- Sveltos runs in a management cluster and deploys add-ons to a fleet of managed Kubernetes clusters, auto-discovering Cluster API clusters and accepting registered ones like GKE or Rancher.
- A ClusterProfile pairs a Kubernetes label selector with Helm charts, Kustomize sources from Git, and ConfigMaps or Secrets holding raw YAML or JSON resources to deploy on every matching cluster.
- Helm values and resources can be written as templates filled from management cluster objects, such as the Cluster API pod CIDR block used when installing Calico.
- To give each tenant its own clusters, assign each tenant a namespace and let them use namespaced Profiles, which only match clusters in that same namespace.
- For clusters shared across tenants, a RoleRequest grants an admin specific roles on selected clusters, and a Kyverno policy labels each ClusterProfile with its creator so unauthorized deployments are blocked.

### [Kube-Nation: Exploring the Land of Kubernetes](https://www.conf42.com/DevOps_2024_Siddhant_Khisty_Aakansha_Priya_kubenation_exploring_k8s)

By Siddhant Khisty & Aakansha Priya.

- A Kubernetes cluster maps onto a country: servers with CPU, memory and storage are the land, each node is a city, and the control plane node is the capital where the authorities live.
- The kube-apiserver is the president and single entry point for every request, the controller manager keeps the cluster healthy, and the kube-scheduler decides which node runs each task.
- etcd is the country's central archive, a database built specifically for Kubernetes that stores the state and history of the cluster.
- Containers are the people, pods are the homes they live in, and Services such as ClusterIP, NodePort and LoadBalancer act as telephones letting pods talk to each other.
- The kubelet builds pods and runs their containers while kube-proxy handles networking, and both run on every node, including the control plane node.

### [K8s Gateway API 101](https://www.conf42.com/DevOps_2024_Gregorio_Palama_k8s_gateway_api)

By Gregorio Palama.

- The Ingress API was designed around a single owner persona and HTTP/HTTPS only, and its vendor-specific annotations make extensions non-portable between implementations.
- Gateway API separates concerns across three personas: the infrastructure provider owns GatewayClasses, the cluster operator owns Gateways and TLS, and application developers own Routes.
- Gateways can restrict which route kinds and namespaces may attach, giving security boundaries Ingress lacks, and routes cover HTTP, TLS, TCP, UDP and gRPC.
- HTTPRoute rules support weighted backends for traffic splits like 90/10 or 20/80, exact header matches, path rewrites and header-adding filters, all configurable by application teams.
- The GAMMA initiative extends Gateway API to east-west mesh traffic by letting a route attach directly to a Service; Ingress will not be deprecated but will not get new features.

### [Bye Kubernetes Ingress, Long Life to Gateway API](https://www.conf42.com/DevOps_2024_Yuri_Bacciarini_kubernetes_ingress_gateway_api)

By Yuri Bacciarini.

- Kubernetes Ingress API has been frozen since October 2023: no new features will be added, in favour of the Gateway API standard, which reached its first stable release on 31 October 2023.
- Ingress lacks native path rewriting and header manipulation, so teams fall back on controller-specific annotations that lock them into one Ingress controller implementation.
- Gateway API is role-oriented: infrastructure providers supply the GatewayClass, cluster operators own the Gateway with hostnames and TLS, and developers only write HTTPRoute rules.
- A Gateway can reference a TLS secret from another namespace and restrict which namespaces may attach routes, letting a separate team manage certificates.
- On GKE, native HTTPRoute filters and rules handle header modification, URL rewrites, header-based canary routing and 50/50 weighted blue-green splits without any annotations.

### [Observability Standardization: the elephant is still in the room!](https://www.conf42.com/DevOps_2024_Costa_Tsaousis_observability_standardization)

By Costa Tsaousis.

- Standards like OpenTelemetry and CNCF projects cover data exchange, but the real complexity of monitoring, such as query languages, cardinality, dashboards and alert design, remains unstandardized.
- Because infrastructures share the same building blocks, monitoring can be opinionated: Netdata collects every metric per second and ships automatic dashboards and 344 dynamic alerts out of the box.
- In a test with 500 servers, 40,000 containers and 2.7 million metrics per second, Netdata used about 35% less CPU, half the memory and 98% less disk I/O than Prometheus.
- Netdata trains 18 unsupervised models per metric at the edge on about 57 hours of data, and flags a sample as anomalous only when all 18 agree, which cuts false positives.
- Highlighting a spike in the host anomaly rate chart ranks every metric by anomaly rate for that window, so the root cause should appear within the top 10 to 20 results.

### [Optimizing Observability with OpenTelemetry Collector for Budget-Friendly Insights](https://www.conf42.com/DevOps_2024_Bruno_Ferreira_observability_opentelemetry_collector)

By Bruno Ferreira.

- Default OpenTelemetry auto instrumentation sends spans you rarely need: the AWS SDK adds HTTP, DNS, TLS and TCP child spans to every S3 call, and Koa creates a span per middleware.
- Tail-based sampling in the OpenTelemetry Collector decides after a trace completes, so you can keep every trace with an error, latency over 100 ms, or a key attribute such as a specific GraphQL operation.
- Synthetic monitor traffic can be sampled at 1% when successful, with an inverted-match failover policy so non-synthetic traces are not silently discarded.
- The AWS Distro for OpenTelemetry lacked the transform processor and log support at the time, so TheyDo moved to the upstream contrib collector; a custom build keeps the image slim and more secure.
- Span-level filters drop individual spans rather than whole traces, so only drop childless spans, like trivial GraphQL field resolvers, to avoid orphaned spans.

### [The Complete Handbook to OpenTelemetry Metrics](https://www.conf42.com/DevOps_2024_Prathamesh_Sonpatki_handbook_opentelemetry_metrics)

By Prathamesh Sonpatki.

- OpenTelemetry has no storage backend of its own; it standardizes APIs, SDKs and semantic conventions so metrics correlate with logs and traces, and Prometheus is the natural backend.
- The OpenTelemetry Collector's Prometheus receiver can replace a Prometheus scraper, reusing the same scrape config and service discovery YAML.
- Collector processors can rename, drop, aggregate and derive metrics, such as pod CPU utilization from usage divided by limit, replacing many recording rules before data reaches storage.
- Prometheus uses cumulative temporality, which tolerates dropped samples, while delta temporality is stateless but loses data permanently when samples drop; Prometheus does not yet accept delta.
- OpenTelemetry metric names use dots and required units while Prometheus uses underscores, so normalization during export can break existing dashboards built on the old names.

### [Maximizing Speed, Costs and UX with AWS ElastiCache Serverless](https://www.conf42.com/DevOps_2024_Indika_Wimalasuriya_aws_elastic_cache_serverless)

By Indika Wimalasuriya.

- Speed ties directly to revenue: Walmart found every 1 second of page load improvement raised conversions by 2%.
- Server-based caches with Memcached or Redis force a capacity plan that ends in either over-provisioning, which wastes money, or under-provisioning, which hurts customers at every traffic spike.
- ElastiCache Serverless creates a Redis or Memcached cache in about a minute with no capacity management, a single endpoint, up to 5 TB of data, 99.99% availability and about 700 microseconds p50 latency.
- Pricing combines data stored, around 0.125 US dollars per GB-hour in us-east-1, with ElastiCache Processing Units, where each read or write consumes one ECPU per kilobyte.
- Avoid caching just because it is easy, handle cache misses, secure the cached data, and use patterns like cache-aside or write-behind with efficient serialization, clear key names and hit-rate monitoring.

### [Web Workers: Handling Heavy Processing on the Client Side](https://www.conf42.com/DevOps_2024_Kevin_Uehara_webworkers_heavy_processing)

By Kevin Uehara.

- JavaScript runs on a single main thread, so a heavy loop such as incrementing a value a hundred million times blocks the page and users cannot click anything until it finishes.
- Web Workers are a browser API that runs heavy operations off the main thread, keeping the UI responsive while the work completes in the background.
- To offload work, move the heavy function into a separate worker file, handle the request in its onmessage listener, and return the result with postMessage.
- In the main script, create the worker with new Worker and the file path, send a named operation with postMessage, and render the result in the worker's onmessage callback.
- A vanilla JavaScript demo with one button for the heavy task and one for changing the background color shows the page stays interactive once the work moves to a worker.

### [Mastering Efficient Code Reviews: A Path to Superior Codebase](https://www.conf42.com/DevOps_2024_Israel_Heringer_efficient_code_reviews_codebase)

By Israel Heringer.

- Before setting review rules, look at the team's seniority, time zones and work style, the code's standards, risky paths and legacy status, and the current goal, which may change over time.
- Code review is not a stamp competition: read the code carefully and leave clear, actionable comments, labeling optional suggestions as nits so authors know what is blocking.
- Automate style checks with auto-formatters, linters and CI warnings so reviewers never spend time on things like tabs versus spaces.
- Authors share responsibility: split work into small meaningful pull requests, write for readers, and attach test evidence, while reviewers phrase feedback as questions like have you considered.
- Avoid gatekeepers, plan workarounds such as on-call fixes with no approver around, and ease adoption by reviewing only critical paths, sampling reviews randomly or allowing non-blocking reviews at first.

### [Load Testing from Multiple Clients with a Pipeline](https://www.conf42.com/DevOps_2024_Kaye_Alvarado_loadtesting_pipeline)

By Kaye Alvarado.

- JMeter, Locust and Gatling offer similar features, so the choice can rest on team preference and familiar languages; this team chose Gatling.
- A Gatling project sets simulation and resource directories in its config file, feeds test data such as credentials from resource files, and defines scenarios with HTTP calls, headers, expected results and open or closed user injection.
- Running the load test as parallel GitHub Actions jobs spins up multiple runners with different IP addresses, simulating distributed real-world traffic better than one heavy client.
- Workflow inputs and simple sed edits select the simulation and target environment automatically, and the Gatling HTML report is uploaded as a workflow artifact.
- Design load tests to approach the system's breaking point or mirror production data, and consider scheduled runs with heavier traffic at peak hours.

### [4 Tricks That Help You Leverage Your Airflow Pipelines](https://www.conf42.com/DevOps_2024_Aliaksandr_Sheliutsin_leverage_airflow_pipelines)

By Aliaksandr Sheliutsin.

- A DAG factory reading a CSV file can generate one Airflow DAG per entity with its own IDs and start date, so adding a pipeline is one config line and data validation picks it up automatically.
- When near-identical pipelines start needing many special cases, a DAG factory turns into a spaghetti of if conditions and separate DAGs become clearer.
- Letting non-engineers define pipelines in a shared Google Sheet removes deployments, but validate the sheet data into a local file first, keep API calls fast, and alert on errors so bad input cannot crash the scheduler.
- DAGs can be generated from Airflow connections with a common prefix by querying the metadata database with SQLAlchemy, keeping credentials out of config files; back up that database.
- For low-volume events, Pub/Sub can trigger a Cloud Function that starts an unscheduled DAG through the Airflow API, avoiding once-a-minute polling runs that bloat the metadata database.

### [Platform Engineering with GitHub Actions: A Prometheus Deployment Example](https://www.conf42.com/DevOps_2024_Karamveer_Kaur_Sangha_platform_engineering_github_actions_prometheus)

By Karamveer Kaur Sangha.

- Bitovi's open source Deploy Prometheus GitHub Action deploys Prometheus and Grafana to an AWS EC2 instance from a workflow that only passes AWS credentials, region, instance type and config paths.
- Keeping Prometheus scrape targets and Grafana data sources in an observability folder of the deployment repository lets a simple commit to main trigger the whole deployment.
- Bitovi's Commons framework, a wrapper around BitOps with Terraform and Ansible baked in as containers, merges the deployment and action repositories so users never install IaC tools themselves.
- Wrapping complex infrastructure as code behind a GitHub Action with exposed inputs is a practical platform engineering pattern for a pleasant developer experience.

### [3 Practices to Ensure a Smooth Platform Engineering Adoption](https://www.conf42.com/DevOps_2024_Caio_Medeiros_Pinto_smooth_platform_engineering_adoption)

By Caio Medeiros Pinto.

- Platform teams, first described in Team Topologies, run the toolchain as an internal self-service product so stream-aligned teams can focus on their own product.
- Without a platform team, teams in one company pick different tools for the same job, such as Jenkins versus Travis CI, and lose the chance to share fixes and lessons.
- Customer-centric leadership means a platform lead with a design thinking mindset who maps internal users with empathy maps or personas and sets priorities from their real needs.
- Practice what you preach: the platform team should use its own platform, track usage metrics, run usability tests and hold demo days and tech talks.
- Form champions instead of hiring expensive experts: build T-shaped generalists with a deep owner per tool, backed by career paths, certifications, game days and chaos engineering sessions.

### [Choosing the Right Messaging Platform for Your Event-Driven Application: RabbitMQ, Kafka, or Pulsar?](https://www.conf42.com/DevOps_2024_Julien_Jakubowski_right_messaging_platform_rabbitmq)

By Julien Jakubowski.

- Data streaming needs strict ordering, high throughput, retention and big catch-up reads, as in Kafka, while message queuing needs dynamic consumers, non-blocking delivery, redelivery and dead letter queues, as in RabbitMQ.
- Apache Pulsar handles both streaming and queuing semantics on one platform, so teams learn one SDK and run one broker instead of two systems.
- Pulsar scales consumers by adding them to a shared or key-shared subscription, avoiding the Kafka need to add partitions and rebalance data.
- Stateless brokers and Apache BookKeeper storage nodes scale separately, so new brokers take load without data movement and new bookies accept messages immediately.
- Segment-based storage enables replication across bookies and transparent offload of old data to cheaper cloud storage, plus built-in geo-replication, multi-tenancy and protocol handlers for Kafka, RabbitMQ and MQTT clients.

### [GitHub as a Platform Engineering Platform](https://www.conf42.com/DevOps_2024_Leo_Diaz_Longhi_github_platform_engineering)

By Leo Diaz Longhi.

- Wrapping Terraform and Ansible in a Docker container with pre and post hooks removes local installs and compatibility issues from repeated infrastructure deployments.
- A GitHub Action works like a Terraform module: the action YAML exposes only chosen inputs and outputs, isolating developers from the infrastructure code underneath.
- Developers can deploy to an EC2 instance or GitHub Pages by adding one more workflow with a few inputs, keeping everything traceable inside their own repository.
- Deriving variables from repository details such as repo name and branch, with sane defaults for the rest, lets a resource come up in minutes with little manual input.
- An environment-per-repository layout with one workflow per resource lets platform engineers copy dev to QA and production by adjusting only a few variables.

### [Architecting for Resilience: Strategies for Fault-Tolerant Systems](https://www.conf42.com/DevOps_2024_Maria_Rogova_faulttolerant_systems)

By Maria Rogova.

- Rank system features against each other, for example checkout above search suggestions in an online shop, to decide which parts are worth making redundant with limited resources.
- Test your tools as well as your system: confirm monitoring actually alerts and recovery scripts actually work, and keep runbooks so an incident never waits on recalling a command.
- After drafting a design, ask what happens if each component fails, including external APIs; any answer other than the system keeps working points to a single point of failure.
- Graceful degradation keeps the system usable with a reduced experience, such as simplified responses under memory pressure or hiding a broken find similar button.
- Diversity adds resilience: a backup chat channel for when internal tools go down, or a second cloud provider, protects against rare events like lightning strikes on a data center.

### [Quality Assurance as a DevOps Touchstone](https://www.conf42.com/DevOps_2024_Mesut_Durukal_quality_assurance_touchstone)

By Mesut Durukal.

- Speed up pipelines by profiling slow tests, removing unnecessary fixed waits, and making tests independent so the suite can run in parallel subsets.
- Flaky tests cost delivery time twice: false alarms force retries and pipeline stops, while silent failures let real bugs pass into production unnoticed.
- Apply quality gates such as static analysis and peer review to test code, and improve maintainability by keeping UI locators out of spec files and removing duplication.
- Reduce escaped bugs by validating against requirements, not just the implementation, and by using equivalence partitioning, boundary value analysis, varied test data and persona-based scenarios.
- Hold post-mortems on bugs and chart their distribution by severity and component to reveal process weaknesses and prevent similar defects later.

### [Why IoT Devices Mandate a Zero Tolerance Security Architecture. Saving Our Toasters, and Possibly the World!](https://www.conf42.com/DevOps_2024_Antoinette_Hodes_iot_devices_saving_toasters)

By Antoinette Hodes.

- IoT devices need preventive rather than detective security controls, because a compromised device becomes a jump host for lateral movement, ransomware or data theft, as in the casino fish tank thermometer hack.
- Default and weak credentials are a top IoT risk, since public lists of default passwords combined with Shodan or Google dorks enable automated attacks.
- Protect all three states of device data: at rest on the device, in transit to the cloud, and in use, which is the most exposed to memory attacks and remote code execution.
- Embedding security in the device itself helps meet regulations such as the US Cyber Trust Mark and the EU Cyber Resilience Act, which share requirements for access control, authentication with brute-force protection, and data protection.
- Recent vulnerability data averages about 72 new vulnerabilities a day, about 11 of them critical, so devices must be hardened from within to stay safe against tomorrow's flaws.

### [Addressing Security Concerns in Every Stage of the Software Supply Chain](https://www.conf42.com/DevOps_2024_Melissa_McKay_addressing_security_concerns)

By Melissa McKay.

- Secure code is not enough: one component in a small project pulled 114 direct and indirect Maven dependencies seven layers deep, and SolarWinds showed builds can be tampered with after compilation.
- Prevent dependency confusion attacks by configuring your artifact manager so internal package names resolve only from internal repositories, since public higher versions win by default.
- Store every build artifact in a local artifact management system instead of relying solely on public registries; the left-pad removal broke React builds through transitive dependencies.
- In Dockerfiles, pin base images and packages to exact versions or SHA digests, copy external install scripts in house, and avoid running as root, which 83% of observed containers still did.
- Enforce least privilege, since about 90% of granted permissions go unused, scan libraries regularly, and keep a tested plan to patch and redeploy quickly when a vulnerability hits production.

### [Mapping the Minefield of Open Source Software Risks](https://www.conf42.com/DevOps_2024_Kyle_Kelly_minefield_opensource_software)

By Kyle Kelly.

- Any project typically uses only about 10% of an imported dependency's functionality, so most reported dependency vulnerabilities never touch code you actually run.
- Code scanning reachability narrows hundreds of version-matched alerts to the few that are actually called; studies found only about 2% of alerts reachable, roughly a 98% false positive cut.
- Prioritize high and critical advisories first; lower severities can usually wait, and EPSS and the CISA KEV catalog mostly cover commercial products rather than open source packages.
- Use semantic versioning to find easy wins: patch and minor upgrades can usually be applied quickly, while major upgrades deserve a changelog review since about 20% of non-major Maven releases still broke things.
- Keep manifest version ranges meaningful and regenerate lock files regularly, and treat transitive vulnerabilities as mostly ignorable since a ten-dependency JavaScript project pulls in hundreds of indirect packages.

### [Who Secures Our Code When an Army of Robots Is Writing It?](https://www.conf42.com/DevOps_2024_Arshan_Dabirsiaghi_army_of_robots)

By Arshan Dabirsiaghi.

- Controlled studies found developers using AI coding assistants wrote more insecure code than a control group, yet believed their code was more secure.
- LLMs mirror the vulnerable human code they were trained on, and cannot reason about multi-step data flows across libraries, frameworks and runtime, so they will not produce secure code on their own.
- Paved roads, such as framework types that enforce authentication or force access-control roles to compile, make secure code the default, and AI assistants tend to follow those patterns.
- Runtime application self-protection (RASP) watches application behavior, like a SQL query crossing a token boundary, and is far more accurate than WAF traffic signatures; it blocked Log4j exploits.
- Codemodder is an open source codemod library for Java and Python that takes findings from tools like Semgrep or Sonar and automatically rewrites code, for example replacing weak random calls with secure ones.

### [Effective Observability in PostgreSQL, MySQL, and Other SQL Databases](https://www.conf42.com/DevOps_2024_Adam_Furmanek_observability_postgresql_mysql)

By Adam Furmanek.

- Unit, integration and end-to-end tests check only that query results are correct, not how fast they run, so performance regressions surface only in production with millions of rows.
- One query joining many tables returned nearly 300,000 mostly duplicate rows and took about 25 seconds; splitting it into eight small queries and joining in code ran in milliseconds.
- Rewriting a query with a CTE for readability made it run 13 seconds instead of 8 on an 8-million-row table, while the returned data and tests stayed identical.
- Schema migrations can rewrite and lock tables, indexes speed up reads but slow writes and may silently stop being used, and lazy ORM loading causes N+1 queries.
- Database guardrails capture OpenTelemetry traces in dev and CI, fetch execution plans with EXPLAIN, and compare them with production statistics to flag slow queries before deployment.

### [The MariaDB Evolution: Just a Fork of MySQL?](https://www.conf42.com/DevOps_2024_Alejandro_Duarte_mariadb_fork_mysql)

By Alejandro Duarte.

- MariaDB was forked from MySQL by its original creator after Oracle acquired Sun, and many original MySQL developers moved to it; both stay GPL-licensed and highly compatible but have diverged.
- MariaDB lets each table pick a storage engine, such as MyRocks for write-heavy comments and Aria or InnoDB for rarely changing categories, and one SQL query can join across engines.
- ColumnStore handles analytical workloads, Spider shards data across nodes, and an S3 engine optimizes storage in the cloud.
- The MaxScale database proxy understands SQL, so it can split writes to the primary and reads to replicas behind one connection string, and promote a new primary automatically when the primary fails.
- MaxScale can also translate MongoDB queries into SQL and stream change data capture through Kafka, while SQL_MODE settings for Oracle, PostgreSQL and SQL Server ease migrations.

### [Enhancing a Distributed SQL Database Engine: A Case Study on Performance Optimization](https://www.conf42.com/DevOps_2024_Alexey_Ozeritskiy_distributed_sql_database_optimization)

By Alexey Ozeritskiy.

- A benchmark-driven approach with TPC-H, data generated by dbgen and stored as Parquet on S3, gives vendor-neutral metrics, exposes bottlenecks and lets you compare against competitors on similar hardware.
- Daily CI runs at scale factor 10 with per-commit comparisons track performance, and each test is run several times, the lowest third discarded and a geometric mean taken.
- perf report exposed forgotten debug atomic counters in the grace join's add-tuple path; removing them roughly halved the time of every join query.
- Frequent mmap calls from a per-query memory allocator were fixed by requesting 32 pages at once and caching the spare pages.
- Running each task's computation in its own container over Unix pipes first took 561 seconds; profiling showed costly per-message statistics with string-keyed hash maps, and removing them brought it to 223 seconds.

### [E2E Test Before Merge](https://www.conf42.com/DevOps_2024_Natalie_Lunbeck_e2e_test_merge)

By Natalie Lunbeck.

- Unit tests run easily on every commit, but end-to-end tests usually wait for staging because they need a production-like environment with the latest changes.
- Testing several merged branches on staging leaves days between merge and test run and makes releases hard to estimate, as QA sends bugs back long after the code was written.
- Attach a full-stack ephemeral environment, including the database, to every pull request so end-to-end tests run on each commit before code review and merge.
- Request peer review only after end-to-end tests pass, so reviewers check best practices instead of hunting for bugs in someone else's code.
- A GitHub Actions workflow can authenticate to a PR environment and run Cypress tests against its URL, while database snapshots reset the environment to an identical state for every run.

### [Shift Left Cloud Chaos Testing on Your Local Machine!](https://www.conf42.com/DevOps_2024_Harsh_Mishra_shift_left_chaos_testing)

By Harsh Mishra.

- Chaos testing managed cloud services usually means deploying to staging or production, which is costly and slow, so cloud emulators let you shift those experiments to the developer machine and CI.
- Mock libraries like Moto and single-service emulators like DynamoDB Local diverge from real cloud behavior or lack integration between services, while a full cloud emulator like LocalStack runs interacting AWS services in one container.
- A global RDS cluster failover that takes over an hour to set up on real AWS can be tested with boto3 assertions against LocalStack in a minute or two, with all resources disappearing on shutdown.
- With AWS Fault Injection Simulator experiments on LocalStack, you can make Lambda unavailable, take down a whole region like us-east-1 or add API latency to see how a serverless app reacts.
- Before chaos experiments, define a steady state from throughput, error rate or latency, write a hypothesis, target known issues first, then run the failover tests repeatedly in CI.

### [Falling in love with Unit Testing!](https://www.conf42.com/DevOps_2024_Joe_Skeen_love_unit_testing)

By Joe Skeen.

- Unit tests should be the base of the testing pyramid because isolating components and mocking dependencies covers every use case with far less code than end-to-end tests.
- Unit testing is aligning requirements with reality: write plain sentences of the form subject, when condition, should outcome, and the outline doubles as a spec you can review with non-technical stakeholders.
- Writing requirements precisely enough for an AI is already about 90% of the unit testing work, so keep the requirement sentences human-owned and only let AI help with the code.
- In Pester, nest Describe and Context blocks with a BeforeEach in each one for arrange steps, define the action as a script block, and keep each It to a one-line assertion run with detailed verbosity.
- Avoid over-testing by covering classes of input, such as null or whitespace, only vowels, no vowels, very large strings and Unicode or emoji, rather than every combination.

### [Green DevOps: Building Sustainable Software](https://www.conf42.com/DevOps_2024_Neel_Shah_green_sustainable_software)

By Neel Shah.

- Hosting in the cloud still emits carbon through data centers; under the GHG Protocol, private cloud usage counts as scope 2 emissions and public or hybrid cloud as scope 3.
- Measure emissions with the AWS, Google Cloud and Azure carbon calculators or the open source Cloud Carbon Footprint dashboard, and prefer regions the providers mark as low CO2.
- Cut energy and cost together by caching static data, deleting unused storage, queueing non-urgent requests, right-sizing instances, using serverless and scaling down idle infrastructure.
- Carbon-aware computing shifts non-urgent jobs to times of low carbon intensity, lowers output quality during high intensity, and routes requests to regions with cleaner electricity.
- Green DevOps overlaps with FinOps: scaling a service from five nodes by day to two or three at night saves money and reduces emissions at the same time.

### [Introduction to ADAS and Autonomous Driving](https://www.conf42.com/DevOps_2024_Rajesh_Reddy_computing_software_vehicles)

By Rajesh Reddy.

- ADAS combines long and short range radars, cameras, infrared cameras, ultrasonic sensors and lidar, each covering a different range, from distant objects to blind spots and parking.
- ADAS functions are grouped into safety, comfort and parking packages, such as automatic emergency braking, lane keeping assist, adaptive cruise control and cross traffic alert.
- Compute needs span three dimensions, CPU, GPU and machine learning inference, with machine learning acceleration the most demanding and several SoCs combined for higher autonomy levels.
- Automotive chips specialize: NVIDIA Orin and Thor for parallel neural networks, Texas Instruments TDA4 for sensor fusion, and Mobileye EyeQ for vision-based functions.
- The software stack covers fusion, perception, planning and middleware such as QNX and AUTOSAR, all built to functional safety standards like ISO 26262 across autonomy levels L0 to L5.

### [Going from Quarterly to Weekly Releases in a Small Startup Company](https://www.conf42.com/DevOps_2024_Daniel_Paulus_releases_weekly_small_startup)

By Daniel Paulus.

- Track all four DORA metrics together, lead time, deployment frequency, time to restore and change failure rate, because any single metric is easy to game.
- Synthetic monitoring, end-to-end tests of critical flows like login run on a schedule, can be set up in days and gives the safety net needed to change and simplify a system.
- Start with easy wins, CI pipelines on GitHub Actions or an existing Jenkins plus removing unused code, branches and dependencies, then automate deploys and make services zero-downtime deployable.
- Trunk-based development with small reviewed changes keeps main stable and makes failures easy to trace; the first weekly deploy took a day and dropped to hours after a retrospective.
- Cross-functional you-build-it-you-run-it teams remove dependency meetings, and manual QA should move from a release gate to exploratory testing; the approach raised velocity by 70% in a 40-person team.

### [CTO View on DevOps Transformation](https://www.conf42.com/DevOps_2024_Tomasz_Manugiewicz_cto_view_transformation)

By Tomasz Manugiewicz.

- DevOps is both a mindset and a toolchain; learning tools is easy, while the hard part is deciding who uses which tool and how development and operations collaborate.
- Use Kurt Lewin's model to transform: unfreeze by creating a climate for change, change by enabling people with tools, training and one-on-ones, then freeze so new ways of working stick.
- Break silos gradually by making deployment, containers and orchestration a shared responsibility of development and operations, built on trust and a no-blame culture.
- The iceberg of ignorance suggests executives know only about 4% of an organization's problems, so building cognitive and emotional trust is what lets problems surface.
- Watch for common executive biases such as choice-supportive bias, conservatism, confirmation bias, overconfidence and groupthink, and help your CTO by bringing alternatives and business context.

## Conf42 Cloud Native 2023 (2023-03-30)

### [Managing k8s: moving from the Openstack Magnum to the Cluster API](https://www.conf42.com/Cloud_Native_2023_Andrei_Novoselov_managing_k8s_openstack_magnum_cluster_api)

By Andrei Novoselov.

- OpenStack Magnum gave users full admin access to the control plane, and a failed create or update left clusters in an error state fixable only by editing the production MariaDB.
- OpenStack Magnum lagged about two Kubernetes versions behind upstream, with the Yoga release topping out at Kubernetes 1.23, which pushed Gcore toward Cluster API.
- Cluster API manages cluster lifecycle declaratively through Kubernetes controllers and custom resources, with a swappable infrastructure provider for each cloud.
- Running each customer's control plane as pods in a shared service cluster removed control plane VMs entirely, with OpenVPN giving the API server reverse access to kubelets and webhooks.
- Cluster API's reconciliation loop retries failed operations automatically, and kubectl get cluster, machinedeployment and machine give instant fleet-wide observability.

### [Beyond Kubernetes Ingress (with Gateway API)](https://www.conf42.com/Cloud_Native_2023_Shane_Utt_beyondkubernetes_ingress_gateway_api)

By Shane Utt.

- Ingress offers only host and path matching to Services with TLS, and its 20-plus implementations rely on non-portable annotations, so new features now go into Gateway API instead.
- Gateway API is role oriented: cluster operators own GatewayClass and Gateway resources while application teams own the HTTPRoutes attached to them, even across namespaces.
- HTTPRoute adds header, method and query matching, request mirroring, redirects, URL rewrites and weight-based traffic splitting, and backendRefs can point beyond Services.
- Conformance levels core, extended and custom let implementations add features portably, and ReferenceGrant explicitly allows references to resources in another namespace.
- The GAMMA initiative applies Gateway API routes to east-west service mesh traffic, and the ingress2gateway tool helps convert existing Ingress resources.

### [Azure Container Apps – serverless container apps in action](https://www.conf42.com/Cloud_Native_2023_Bojan_Vrhovnik_azure_serverless_container_apps)

By Bojan Vrhovnik.

- Azure Container Apps is an application-focused abstraction on top of Kubernetes with no API server access, paying for what you consume, while AKS gives full cluster control and per-node billing.
- A Container Apps environment is a boundary around a group of apps, similar to a Kubernetes namespace, where Dapr, Azure Files, certificates and Log Analytics are set up once.
- Revisions are immutable snapshots of an app, and multiple revision mode can split traffic by percentage, such as 50/50, for blue-green deployments or A/B tests.
- Scale rules such as concurrent HTTP requests scale replicas between a set minimum and maximum, including down to zero, without configuring KEDA yourself.
- Connection strings belong in Container Apps secrets referenced by environment variables, and a Dapr state store lets the app swap storage backends without rebuilding the container.

### [Kubernetes audit log best practices](https://www.conf42.com/Cloud_Native_2023_Kenneth_DuMez_kubernetes_audit_log)

By Kenneth DuMez.

- The Kubernetes audit policy given to the API server controls what is logged, using rules with omitStages, level, resources, verbs, users and namespaces to keep the signal-to-noise ratio high.
- The audit profile for Google's Container-Optimized OS is a good starting point to tailor, rather than copying an example policy unchanged.
- Audit logs should go to dedicated storage such as S3 and be aggregated across clusters, which makes analysis easier and gives auditors one central place to check.
- Audit logs only prevent attacks if actively monitored, so tools like Falco, OpenRaven and the Elastic stack with Kibana help detect anomalies and compliance issues automatically.
- Tying every kubectl command to an identity with short-lived certificates, as Teleport does, removes long-lived secrets and records sessions as JSON for SIEM tools.

### [A better way to SSH: Introducing SSH certificates](https://www.conf42.com/Cloud_Native_2023_Linda_Ikechukwu_introducing_ssh_certificates)

By Linda Ikechukwu.

- SSH keys never expire and cannot be revoked centrally, so keys of people who left the company keep working until someone removes them from every server's authorized_keys file.
- Clicking yes on the unknown host fingerprint prompt is the trust on first use anti-pattern; host certificates signed by an SSH CA let clients verify servers instead.
- An SSH certificate is a public key plus CA-signed metadata: type (user or host), key ID for logs, validity window, principals and extensions such as agent or port forwarding.
- SSH certificates need their own SSH certificate authority, because OpenSSH uses a simpler format than X.509 and a TLS CA cannot issue them.
- Issuing short-lived certificates, for example 16 hours for a workday, after an OIDC single sign-on login means removing a user from the identity provider ends their SSH access.

### [What We've Learned from Scanning 10K+ Kubernetes Clusters](https://www.conf42.com/Cloud_Native_2023_Rotem_Refael_scanning_10k_kubernetes_clusters)

By Rotem Refael.

- In data from more than 10,000 clusters scanned with the open-source Kubescape, DevOps engineers, not security teams, were the main people responsible for Kubernetes security.
- Every scanned cluster had at least one misconfiguration and 65% had at least one high-severity one; top issues were privileged containers, cluster-admin bindings and missing resource limits.
- 63% of clusters exposed workloads outside the cluster without ingress or egress restrictions, and 63% ran workloads with no resource limits.
- 37% of clusters had applications with credentials in configuration files, such as passwords, JWTs or private keys, which simple checks can catch.
- 63% of containers had at least one vulnerability and 46% at least one critical one, so check images and manifests early in CI/CD, before they reach the cluster.

### [Unpacking Open Source Security in Public Repos & Registries](https://www.conf42.com/Cloud_Native_2023_Yiscah_LevySilas_unpacking_open_source_security)

By Yiscah Levy-Silas.

- Kubescape data covered nearly 44,000 container images from about 180 registries plus YAML files and Helm charts from nearly 2,000 Git repositories.
- Many top scanner findings are barely exploitable, such as the BusyBox netstat flaw or the Libgcrypt ElGamal issue in containers that hold only public keys.
- An old protobuf vulnerability topping the CNCF graduated list was a false positive, caused by Grype misreading a Go package as a C package.
- Using eBPF to see which packages are actually loaded in memory filters the SBOM, cutting one NGINX image from nearly 400 reported vulnerabilities to 4.
- CNCF graduated projects are only slightly better: a random workload fails about 35% of Kubescape controls versus 38%, with missing resource limits a top issue.

### [Security Doesn't Have To Be a Nightmare](https://www.conf42.com/Cloud_Native_2023_Wiktoria_Dalach_security_nightmare)

By Wiktoria Dalach.

- Keep access control strict: roles need not mirror the org chart, and neither senior engineers nor the CEO need access to all production data or cloud instances.
- Internal microservices still need authentication and authorization, because an obscure internal address is one of the easiest paths to a data breach.
- Avoid default settings and plain-text credentials, and add SAST to pull requests early in a growing organization so the culture grows with security in mind.
- Every threat fits the CIA triad, so ask how the confidentiality, integrity and availability of the thing you are building could be broken.
- Shift security left into the design phase by adding a CIA section to solution briefs or RFC templates, instead of a security review in the last sprint.

### [Managing Secrets with Confidence: A Comprehensive Guide to Using Hashicorp Vault in Kubernetes Clusters](https://www.conf42.com/Cloud_Native_2023_Alain_Lompo_managing_secrets_hashicorp_vault_kubernetes_clusters)

By Alain Lompo.

- Kubernetes Secrets are only base64 encoded, not encrypted, so anyone who can read them can decode them, which is why a dedicated store like HashiCorp Vault helps.
- Vault encrypts everything before writing to its untrusted storage backend and starts sealed, requiring a quorum of Shamir secret sharing key shards to unseal.
- Vault denies access by default, granting it only through named ACL policies attached to client tokens, which can carry leases that must be renewed.
- The Vault Agent Injector adds a sidecar to annotated pods, so even legacy applications receive secrets without knowing Vault exists.
- The Kubernetes auth method binds a Vault role to a service account and namespace, removing manual token distribution, as shown with a KV v2 engine and a read-only policy.

### [Move fast, build things… Safely!](https://www.conf42.com/Cloud_Native_2023_Mohammed_Aboullaite_move_fast_build_things)

By Mohammed Aboullaite.

- Formula One safety rules map to software practices: one-click harness release to push-button automated deploys, and the 5-second cockpit exit test to chaos engineering.
- Canary deployments test a change on a small subset of servers against error, latency and business thresholds, rolling back automatically when a threshold is crossed.
- Reverse uptime means deliberately replacing nodes after a fixed period, such as a day, so an attacker loses their foothold and patched base images roll out within that window.
- Contain attackers with mTLS between services, micro-segmentation that keeps data far from the internet, least privilege, defense in depth and zero trust.
- IBM's cost of a data breach study puts the average breach above 4 million dollars and over 280 days to detect, so no system should reach production without security monitoring and logging.

### [Cloud Native Posture Management for All](https://www.conf42.com/Cloud_Native_2023_Ben_Rockwood_posture_management)

By Ben Rockwood.

- Compliance is about doing what you say you do, so outdated or irrelevant procedures should be rewritten rather than worked around, with auditors treated as allies.
- Configuration management runs only periodically and lets drift return between runs, so posture needs continuous, Kubernetes-style checking of desired versus actual state.
- Most security issues come from outdated software and misconfiguration, such as an open RDP port, which is one of the most common ways ransomware attacks begin.
- cnquery offers a GraphQL-style query language across operating systems, clouds like GCP, AWS and Azure, Kubernetes and GitHub, and can run one query against a whole fleet.
- cnspec uses the same queries to write assertions, for example verifying offboarded users never reappear or that GitHub two-factor enforcement is enabled.

### [How to implement Security as Code?](https://www.conf42.com/Cloud_Native_2023_Christoph_Hartmann_security_as_code)

By Christoph Hartmann.

- Published CVEs grow about 20% a year, with over 25,000 last year, and most exploitable ones get working exploits within about 30 days while fixes take 246 days on average to roll out.
- Unpatched known vulnerabilities and avoidable misconfigurations enable the large majority of ransomware attacks, so closing those two gaps shrinks the attack surface most.
- Security tools that only scan cloud consoles force teams to deploy vulnerable infrastructure before getting feedback, while developers need checks on Terraform and Kubernetes manifests in the IDE and pipeline.
- Checks are needed at every stage from local development to git, CI and production, because supply chain attacks can alter what was verified earlier.
- One policy-as-code rule, such as no public storage buckets, should have variants for Terraform and AWS so security and platform teams share one rule set, as shown with cnspec.

### [Kubernetes Secret Management The Right Way With Vault](https://www.conf42.com/Cloud_Native_2023_Michael_Levan_kubernetes_secret_management_vault)

By Michael Levan.

- Kubernetes Secrets are stored in etcd as base64 text with no encryption by default, so anyone or any service account with etcd access can read them.
- For production, use a third-party secrets provider; HashiCorp Vault is a strong default because it is free to run and heavily documented for Kubernetes.
- Install Vault with its Helm chart, enabling the UI and a LoadBalancer service in a dedicated vault namespace, so it can be versioned, upgraded and rolled back.
- A freshly deployed Vault pod runs but is not ready until you run vault operator init and enter three unseal keys, after which the initial root token signs you in.

### [Old Services, New Tricks: Cloud Metadata Abuse by Threat Actors](https://www.conf42.com/Cloud_Native_2023_Nader_Zaveri_Brandan_Schondorfer_cloud_metadata_abuse_threat_actors)

By Nader Zaveri & Brandan Schondorfer.

- IMDSv1 on EC2 is a misconfiguration, not a vulnerability, so scanners miss it; one study found it on 93% of EC2 instances and in 95% of organizations.
- An SSRF flaw in an internet-facing app, here a vulnerable Adminer version, lets attackers query the link-local metadata address, steal instance role keys and copy S3 data within hours.
- IMDSv2 requires a PUT request for a session token and rejects requests carrying X-Forwarded-For, which blocked the same SSRF attack in the demo.
- Find IMDSv1 with Security Hub, CloudWatch metrics, Config rules or tools like Prowler and Metabadger, and disable the metadata service entirely where no application needs it.
- Prevent regressions with SCPs or IAM policies that only allow instances with HTTP tokens required, a hop limit of one, and user data scripts free of clear-text passwords.

### [Container and Kubernetes security policy design: 10 critical best practices](https://www.conf42.com/Cloud_Native_2023_Reza_Ramezanpour_kubernetes_security_policy_design_top10)

By Reza Ramezanpour.

- Build container images with only what the app needs and scan them; the same hello world app had two vulnerabilities on an Ubuntu base image and none on a scratch image.
- Banks and government agencies favour private image registries; the Calico operator's installation resource has a registry field to pull every component from one.
- Kubernetes network policies are enforced by the CNI, have no explicit action field, and cannot target nodes or the whole cluster; Calico adds global and host endpoint policies.
- Segment the network so a breach cannot move laterally, starting with a default deny policy that still allows DNS lookups to CoreDNS.
- Monitor both the application and the infrastructure: Calico can expose Prometheus metrics once enabled, and node exporter covers the hosts.

### [Defending Your Cloud Native Apps Against the Serverless Top 10](https://www.conf42.com/Cloud_Native_2023_Shlomi_Kushchi_defending_apps_serverless_top_10)

By Shlomi Kushchi.

- In serverless the cloud provider handles far more of the shared responsibility model, leaving you mainly responsible for application logic, identity, access and data.
- OWASP ZAP attacks web apps and APIs from an OpenAPI spec to find injection, XSS and broken authentication, but it cannot test async flows without an API endpoint.
- Scan dependencies with OWASP Dependency-Check against known vulnerability databases on a daily or weekly schedule, and keep packages updated.
- Gitleaks finds passwords, keys and certificates committed to git; rotate any secret it finds and add it as a pre-commit hook so secrets are never pushed.
- Prowler checks a deployed AWS or Azure account for misconfigurations such as unencrypted data or missing CloudTrail logs, and AirIAM trims IAM roles to least privilege based on actual use.

### [From zero to hero: how platform engineers are Zero Trust rainmakers](https://www.conf42.com/Cloud_Native_2023_Steve_Judd_zero_to_hero_platform_engineers)

By Steve Judd.

- Zero Trust means default deny: never trust, always verify every request using identity, least privilege and contextual signals such as the request's location.
- Every machine, pod and workload needs its own X.509 certificate identity, and at cloud native scale issuing, renewing and revoking them must be automated.
- Kubernetes already offers granular RBAC, network policies through a capable CNI, and Pod Security admission to block pods that lack the required constraints.
- cert-manager, service meshes like Istio and Linkerd for mutual TLS, and policy admission controllers like Kyverno and Gatekeeper extend Zero Trust in clusters.
- Security teams should define the policies while platform engineers, who already own the Kubernetes tooling and automation, implement and enforce them.

### [Supply Chain Security for OpenSource Projects - it's time to prepare!](https://www.conf42.com/Cloud_Native_2023_Sven_Ruppert_supply_chain_security_opensource_projects)

By Sven Ruppert.

- Attackers now move along the supply chain to its weakest link, so even a 20-person supplier to a large company becomes a target, increasingly for political reasons.
- The Linux Foundation's SLSA project documents source, build and dependency threats and defines maturity levels you can use to plan your next security step.
- Start with static application security testing, since it works from the first line of code, and leave DAST, IAST and RASP for later as they need running systems or skilled staff.
- Dependencies make up millions of lines versus your thousands, so store all binaries in one central repository and scan them with tools that understand dependency metadata.
- The SolarWinds hack showed CI is not the only place to scan: check dependencies earlier in the IDE or CLI, and keep an SBOM to match new CVEs to shipped binaries.

### [Scaling K8s Clusters Without Losing Your Mind or Your Money](https://www.conf42.com/Cloud_Native_2023_Yael_Grossman_scaling_k8s_clusters_losing_money)

By Yael Grossman.

- Efficient autoscaling combines scale, density through bin packing, and flexibility across instance types, while keeping the operational overhead low.
- Cluster Autoscaler needs homogeneous instance types in each Auto Scaling group, which forces teams to run and maintain many groups for different pod sizes.
- Karpenter is groupless: it reads pending pods' requests, selectors and topology spread and makes a tailored EC2 Fleet call in seconds from over 600 instance types.
- Karpenter follows Spot best practices by default, using the price-capacity-optimized strategy and handling interruptions, for discounts of up to 90%.
- With multi-architecture images, one provisioner can mix Graviton, Intel and AMD nodes, and Graviton offers up to 40% better price performance.

### [Automatically shard and scale-out your traditional databases on Kubernetes for true digital transformation](https://www.conf42.com/Cloud_Native_2023_Trista_Pan_automatically_shard_scaleout_databases_kubernetes)

By Trista Pan.

- Most distributed databases split compute from storage, so existing MySQL, PostgreSQL or Oracle instances can act as storage nodes behind a separate compute layer.
- Apache ShardingSphere adds that compute layer, turning existing monolithic databases into a sharded, elastic cluster without replacing the infrastructure or DBA tooling.
- ShardingSphere comes as a lightweight JDBC driver for Java applications or as a database proxy, and both offer sharding, distributed transactions and read/write splitting.
- Read/write splitting sends updates to the primary and spreads select queries across replicas with random or round-robin strategies, raising overall QPS.
- On Kubernetes, ShardingSphere on Cloud deploys the proxy with Helm charts, and DistSQL defines sharded tables, such as one logical table split into four shards by hash mod.

### [Just-in-time Nodes for Any AWS EKS Cluster - Auto Scaling with Karpenter](https://www.conf42.com/Cloud_Native_2023_Samuel_Baruffi_aws_eks_cluster_karpenter)

By Samuel Baruffi.

- HPA and VPA scale only the application; Cluster Autoscaler adds nodes but only of the same instance type per Auto Scaling group, which leads to node group sprawl and slow scaling.
- Karpenter is groupless: it bin-packs pending pods by their CPU and memory requests and calls the EC2 Fleet API directly to launch the best-fitting, cheapest instance, aiming for 1,000 pods in 30 seconds.
- With spot and on-demand both allowed in a provisioner, Karpenter favours spot, falls back to on-demand, and handles the two-minute spot interruption notice by rescheduling pods.
- Consolidation replaces underused or oversized nodes with cheaper ones and moves pods first; it is an alternative to removing empty nodes with ttlSecondsAfterEmpty.
- Use a default provisioner with diverse instance types and zones, extra tainted provisioners for GPUs, ttlSecondsUntilExpired to refresh AMIs, and HPA alongside Karpenter.

### [Anomaly Detection with Apache Pinot & ThirdEye](https://www.conf42.com/Cloud_Native_2023_Yoav_Nordmann_anomaly_detection_apache_pinot_thirdeye)

By Yoav Nordmann.

- A string-versus-long data type mismatch at 1 million events per second went unnoticed for 12 hours and lost about $10,000 of billing data, which real-time anomaly detection would have caught.
- Apache Pinot is a real-time distributed OLAP store built at LinkedIn, serving about 200,000 queries per second with sub-second latency through pluggable indexes.
- ThirdEye builds alerts from templates such as threshold, mean variance, percentage and absolute change rules, and lets you plug in your own detector algorithms.
- ThirdEye's root cause analysis compares the anomaly window with a baseline in a heat map, and events for releases or holidays keep baselines from misleading you.
- Anomalies can be routed to email, Slack or webhooks through subscription groups, and user feedback marking false anomalies refines the results.

### [Proactive cluster autoscaling in Kubernetes](https://www.conf42.com/Cloud_Native_2023_Chris_NesbittSmith_proactive_cluster_autoscaling_kubernetes)

By Chris Nesbitt-Smith.

- Every container should define requests and limits, because without them the scheduler is blind and nodes end up oversubscribed.
- Not all node memory is usable by pods: the OS, the kubelet and the eviction threshold all reserve resources, so an AWS m5.large fits fewer pods than its raw size suggests.
- Scaling to a new node takes several minutes end to end: about 90 seconds for the HPA, 30 seconds for the cluster autoscaler, three to four minutes to boot, plus joining and image pulls.
- A low-priority placeholder pod sized to fill a whole node keeps a spare node warm, cutting a new pod's wait from nearly four minutes to about seven seconds in the demo.
- To offset the cost of spare capacity, fill it with low-priority interruptible work such as analytics, housekeeping or machine learning jobs instead of an idle placeholder.

### [Event-Driven Change Data Capture pattern using Apache Pulsar](https://www.conf42.com/Cloud_Native_2023_Mary_Grygleski_eventdriven_data_capture_pattern_apache_pulsar)

By Mary Grygleski.

- Change data capture detects changes in a source of truth, transforms them by filtering, mapping or enriching, and propagates them to downstream derived data stores.
- Batch ETL is synchronous and heavy on network bandwidth; event-driven CDC streams changes as they happen for high-frequency ingestion with low latency.
- Log-based CDC reads the database transaction log in commit order, avoiding the delay of polling and the database-specific limits of triggers.
- A modern CDC system needs guaranteed delivery, preserved message ordering, loose coupling through publish-subscribe, and elastic scaling of nodes.
- Apache Pulsar separates compute from storage with Apache BookKeeper, transforms messages with Pulsar Functions, and offloads cold data to cheaper storage such as S3 or HDFS.

### [One Step Ahead: Modern Application Architecture with AWS Step Functions](https://www.conf42.com/Cloud_Native_2023_Oskar_Neumann_modern_application_architecture_aws_step_functions)

By Oskar Neumann.

- Coordinating serverless functions by direct calls, chaining, databases or queues forces you to hand-build retries, timeouts and error handling; a central workflow orchestrator removes that bookkeeping.
- AWS Step Functions workflows are state machines written in Amazon States Language and can be built in Workflow Studio, raw JSON, the CDK or AWS SAM.
- SDK integrations call over 200 AWS services directly from a workflow without a Lambda function, with request-response, run-a-job and wait-for-callback task token patterns.
- InputPath, Parameters, ResultSelector, ResultPath and OutputPath use JSONPath to filter and reshape data between states.
- Use standard workflows for long-running jobs like order processing and express workflows for high-volume event handling, set timeouts, and pass large payloads as S3 references.

### [AI-Based Containerization: A Framework For Cloud Portability](https://www.conf42.com/Cloud_Native_2023_Kristopher_Francisco_auto_containerization_cloud_portability)

By Kristopher Francisco.

- The BCD framework sorts every part of a software artifact into binary, configuration or data, which makes it portable across clouds, VMs and containers.
- Automated containerization needs only a reference to the software, such as a binary, package or file, then analyzes source and destination to produce a lightweight image, as shown with a GlassFish app moved from a VM.
- K-means clustering separates what belongs inside an application from its external dependencies, and decision trees choose among roughly 3,100 deterministic migration paths.
- Separating configuration from the application lets one container manifest serve several environments, for example pointing customer data to Azure SQL at deploy time.
- Networking and security are usually the biggest migration blockers, so map how each OSI layer behaves in the source and destination and treat operating systems as interfaces rather than black boxes.

### [Why I'm moving Lerna projects to .NET projects?](https://www.conf42.com/Cloud_Native_2023_Bervianto_Leo_Pratama_lerna_net_projects)

By Bervianto Leo Pratama.

- A side project with little maintenance time should use the stack you work with daily, since switching between Vue.js, Node.js and .NET contexts slowed progress.
- A Lerna monorepo with separate front-end and back-end packages left deployment and CI/CD unsolved for about a year because multiple projects were too hard to manage alone.
- Moving to a monolithic two-tier .NET web app kept the monorepo pattern of several projects in one repository while making it manageable for one person.
- The migrated app is containerized with Docker, built in Azure DevOps pipelines, pushed to Amazon ECR and hosted on AWS App Runner.
- Rescoping is fine: start with a monolith, apply clean architecture to separate business logic from infrastructure, and move to microservices step by step only if needed.

### [CI/CD > Build/Deploy Automation](https://www.conf42.com/Cloud_Native_2023_Ricardo_Castro_cicd_builddeploy_automation)

By Ricardo Castro.

- Having a build server and pipelines is build and deploy automation, not CI/CD; CI/CD is the practice of integrating every developer's changes and delivering them to users at least daily.
- Useful time targets: CI under 5 minutes, the whole CI/CD loop under 15 minutes, and DORA elite performers going from commit to production in under an hour.
- Long-lived feature branches with pull request reviews make daily integration impractical, because each change waits on a reviewer and constant reviews interrupt the team.
- Trunk-based development with short-lived branches predicts higher throughput, better stability and less burnout, and pair programming provides review while code is written.
- Fluid pull requests are a middle ground: policies set up front decide which low-risk changes merge automatically and which critical ones need a named reviewer, even after merge.

### [Multi-Cloud Deployments with GitHub Actions](https://www.conf42.com/Cloud_Native_2023_Rob_Earlam_multicloud_deployments_github_actions)

By Rob Earlam.

- Moving to a SaaS headless CMS let the team merge two monolith codebases into one open-source monorepo and host each site head on the best cloud: ASP.NET 6 on Azure, Next.js on Vercel.
- One big GitHub Actions pipeline deploying every site on each commit was too heavy; splitting pipelines per target system gives faster, targeted deployments.
- Use path filters in the on: push and pull_request section so a pipeline runs only when its source folders or its own workflow files change, plus workflow_dispatch for manual runs.
- Reusable workflows named build_ and deploy_ are composed by cicd_ pipelines, which avoids duplicating build and deploy steps across the three Next.js sites.
- Every commit deploys to staging, while an if condition on the main branch gates the production job, so pull requests stop at a testable staging deployment.

### [Modern Development of Distributed Applications With Service Weaver](https://www.conf42.com/Cloud_Native_2023_Robert_Grandl_modern_development_distributed_service_weaver)

By Robert Grandl.

- Google's analysis found teams often split into microservices for weak reasons: most use one language, release all services together, and very few release more than daily.
- Microservices bring versioning, API hardening, complex configs and hard end-to-end testing; Service Weaver lets you write a modular Go binary and deploy it as connected microservices.
- A Service Weaver component is a Go interface plus a struct embedding weaver.Implements, obtained with weaver.Get and called with plain method calls, which become local calls when colocated.
- The same binary runs with go run locally, weaver multi deploy as several processes, weaver ssh deploy on machines, or weaver gke deploy on Google Cloud with blue-green rollouts.
- On the 11-service Online Boutique benchmark, Service Weaver needed less code and a tiny config, and handled the same throughput with fewer resources, cutting cost by up to 4x.

### [Build cloud native open format data lakehouse](https://www.conf42.com/Cloud_Native_2023_Satish_Mane_Rajeev_Jaiiswal_build_open_format_data_lakehouse)

By Satish Mane & Rajeev Jaiiswal.

- Regular data lakes struggle with record-level updates and deletes required by GDPR and CCPA, with change data capture, reprocessing failed jobs, and enforcing schema on write.
- Open table formats Apache Hudi, Apache Iceberg and Delta Lake add ACID transactions, time travel, schema evolution and engine neutrality on top of S3 storage.
- One lakehouse option on AWS keeps a separate Amazon Redshift warehouse and an S3 data lake joined by Redshift Spectrum; the other builds it yourself with an open table format.
- Choose Hudi for streaming and CDC thanks to its indexes and auto file sizing, Iceberg for easy schema and partition evolution, and Delta Lake for Spark-centric platforms.
- Check engine support: Athena reads and writes Iceberg but only reads Hudi and Delta Lake, while EMR and Glue read and write all three formats.

### [Environments as a Service: Increase developer productivity and improve DX](https://www.conf42.com/Cloud_Native_2023_Sorin_Dumitrescu_environments_aas_improve_dx)

By Sorin Dumitrescu.

- Shared or simulated environments push integration bugs late into the process, and QA teams often share a single environment, which limits exploratory testing.
- Environments as a Service lets developers spin up production-like environments on demand for development, preview, UAT and end-to-end testing.
- Bunnyshell can build a full environment from an existing Docker Compose file, Helm chart or Kubernetes manifests, and caches builds to speed up redeploys.
- Availability rules, such as running environments only 9:00 to 18:00 on weekdays, keep on-demand environments cost friendly.
- Remote development syncs local files into the Kubernetes pod with Mutagen and forwards the debugger port, so you keep your usual IDE and breakpoints.

### [Ballerina - A Cloud Native Programming Language](https://www.conf42.com/Cloud_Native_2023_Anupama_Pathirage_ballerina_programming_language)

By Anupama Pathirage.

- Ballerina is a data-oriented language built for integration: JSON and XML are built-in types, and SQL-like query expressions filter and transform data received over the network.
- Responses from network clients bind directly to application-defined record types, removing the casting and conversion boilerplate common in general-purpose languages.
- Services are first-class: attaching an HTTP, gRPC or GraphQL listener sets the protocol, and the developer writes only resource functions like get and post.
- Every Ballerina program has an editable sequence diagram kept in sync with the code in the VS Code plugin, which also offers architecture views and drag-and-drop data mapping.
- Running bal build with the cloud option generates Dockerfiles and Kubernetes manifests from the code, tunable through a Cloud.toml file, and programs are observable through OpenTelemetry out of the box.

### [Application Networking on Kubernetes, where are we now?](https://www.conf42.com/Cloud_Native_2023_Federica_Ciuffo_application_networking_kubernetes)

By Federica Ciuffo.

- Inside a cluster, pods talk through a CNI such as Amazon VPC CNI, Cilium or Calico, while an ingress controller turns Ingress objects into load balancers for client traffic.
- The sidecar proxy pattern decouples networking from application code, so a front end can follow a new back-end version without code changes and logs look the same across languages.
- A service mesh adds a control plane over sidecars to provide traffic routing, retries, circuit breaking, rate limiting, mutual TLS and tracing, with Istio and Envoy as common choices.
- Meshes still require running sidecars at scale, cover only container workloads, and need VPC-to-VPC networking set up first.
- The Kubernetes Gateway API defines role-oriented GatewayClass, Gateway and HTTPRoute objects, and with Amazon VPC Lattice it enables cross-cluster traffic without sidecars or Transit Gateway.

### [API Testing Made Easy](https://www.conf42.com/Cloud_Native_2023_Barkatul_Mujauddin_api_testing)

By Barkatul Mujauddin.

- Recording production traffic and replaying it in a test environment gives high coverage with little code and surfaces real user flows developers never planned for.
- Classic record and replay needs expensive snapshot databases and makes failures hard to debug, so it suits load testing better than functional testing.
- Capturing database queries and responses alongside each API call as mocks keeps test state consistent without replicating the whole database.
- Keploy turns recorded API calls into test cases with dependency mocks, and its denoise option ignores fields like timestamps and random numbers that change on every call.
- With recorded mocks, Keploy tests run even with the Postgres instance stopped and still catch regressions such as a renamed query field returning null.

### [Next-generation Enterprise Workflows: Unlock Observability at Scale](https://www.conf42.com/Cloud_Native_2023_Matt_Morris_nextgen_enterprise_workflows_observability)

By Matt Morris.

- Sending an alert webhook from an observability tool into an ITSM tool such as ServiceNow repeats the old throw-it-over-the-wall problem and strips away the context responders need.
- Keeping a CMDB current for ephemeral cloud resources by hand is near impossible; populate it from telemetry, with service maps built from host attributes and trace parent-child relationships.
- Attach an SLO to each change request and back the change out if the SLO starts burning after deployment, bringing ITSM into SRE practice at no extra cost to developers.
- Every incident, whether detected by an alert or reported by a user, should open the affected service in the observability tool in one click, with severity and assignment group passed in the alert payload.
- A Honeycomb to ServiceNow integration installed from an update set with only an API key can import entities, route SLO burn alerts and show transactions two hours either side of a change.

### [The State of Infrastructure-From-Code 2023](https://www.conf42.com/Cloud_Native_2023_Ala_Shiban_infrastructurefromcode)

By Ala Shiban.

- Infrastructure-from-Code tools analyze application code to infer and provision the cloud resources it needs, unlike Infrastructure as Code where Terraform or Pulumi templates describe them by hand.
- From a plain Python app using FastAPI and the Redis SDK, an IfC tool can generate an API gateway, a Lambda, an ElastiCache instance, VPCs and policies.
- Research cited in the talk found only 63% of engineering capacity in midsized companies goes to feature development, the rest to infrastructure and enabling work.
- The four main IfC approaches are a custom SDK, a new cloud-centric programming language, code annotations, and hybrids, each trading predictability against learning cost and ecosystem reuse.
- Because IfC tools understand the dependency graph statically, many can generate least-privilege IAM policies automatically while platform teams still enforce standards through IaC.

### [What’s next in the HTTP caching world](https://www.conf42.com/Cloud_Native_2023_Sylvain_Combraque_http_caching_world)

By Sylvain Combraque.

- RFC 2616 introduced the Cache-Control header with directives such as no-cache, no-store, max-age, s-maxage, must-revalidate, public and private.
- Caching is only worth it when the cache is faster than the upstream, and today it should also not cost more money or energy than serving from the origin.
- Edge Side Includes let a proxy like Varnish or Caddy cache a page template and fetch only the dynamic fragments, with fallbacks and try/except blocks for errors.
- The stale-while-revalidate directive lets a cache serve a stale response while refreshing it in the background, so clients still get data when the upstream is down.
- The 2022 Cache-Status header reports hit, forward reason, TTL and key, while Targeted Cache-Control headers set different lifetimes for the CDN, Varnish and Caddy layers.

### [An Introduction to Saga Pattern for Distributed Transactions](https://www.conf42.com/Cloud_Native_2023_Dmitry_Khorev_saga_pattern_distributed_transactions)

By Dmitry Khorev.

- ACID transactions are easy within a monolith's single database, but once services are split, a failure in one step can leave stocks transferred while currency balances never changed.
- A saga is a sequence of local transactions where each step publishes an event triggering the next, and a failure runs compensating transactions that undo the earlier steps.
- Choreography lets participants exchange events without a central controller, which suits simple workflows but risks cyclic dependencies and hard-to-track flows as steps grow.
- Orchestration uses a central coordinator that tells each participant what to do, fitting complex workflows at the cost of extra design work and another point of failure.
- Saga implementations must handle transient failures, make operations idempotent, and add observability from the start because sagas are hard to debug.

### [What is a Data mesh for god's sake !?](https://www.conf42.com/Cloud_Native_2023_Ismael_Hommani_CharlesAlban_Benezech_data_mesh)

By Ismael Hommani & Charles-Alban Benezech.

- Central ETL pipelines into one data warehouse couple analytics to operational schemas, and dumping raw data into a data lake without domain structure turns it into a data swamp.
- The real bottleneck is organizational: separate data engineering, DBA and data science teams talking through tickets create delays and shadow IT with multiple sources of truth.
- Data mesh, coined by Zhamak Dehghani in 2019, applies domain-driven design to analytics, with one accountable team per data domain, just like one team per bounded context.
- Data mesh rests on four pillars: domain ownership, data as a product, a self-serve platform, and federated computational governance, and no product makes you data mesh ready out of the box.
- An AWS data domain can combine a catalog of data products, an orchestrator, Spark on EMR for transforms, and S3, Redshift or Aurora PostgreSQL chosen by data volume and query concurrency.

### [AWS CDK - Best Practices From The Trenches](https://www.conf42.com/Cloud_Native_2023_Ran_Isenberg_aws_cdk_best_practices)

By Ran Isenberg.

- Keep one stack per business domain, owned by one team with one pipeline, so a failing deployment of one stack cannot block an urgent fix in another.
- Split stacks into constructs by business domain and share organization-approved constructs, such as an encrypted SNS to SQS pattern, as a versioned library.
- Drive per-environment settings from a profile variable, enabling DynamoDB point-in-time recovery and a retain removal policy in production only, with separate AWS accounts per environment.
- Run cdk-nag before deployment to fail on security misconfigurations, and write least-privilege inline IAM policies instead of grant helpers that add permissions you do not need.
- Refactoring constructs can change logical IDs and delete stateful resources, so add infrastructure unit tests asserting critical resources and their IDs, and review cdk diff output.

### [Your Lambdas, In Rust!](https://www.conf42.com/Cloud_Native_2023_Luciano_Mammino_lambdas_rust)

By Luciano Mammino.

- AWS Lambda bills allocated memory multiplied by execution time, and CPU scales with memory, so Rust's speed and low memory use translate directly into lower cost.
- Rust has no managed Lambda runtime; the AWS Lambda Rust runtime library compiles the runtime and your handler into one binary, so you own recompiling for security patches.
- Cargo Lambda adds new, watch, invoke, build and deploy subcommands and cross-compiles for Linux on ARM, which is usually cheaper and can be faster than x86.
- AWS SAM with experimental features enabled can build Rust functions through Cargo Lambda while managing the rest of the infrastructure as CloudFormation.
- AWS Lambda Power Tuning runs a function at several memory sizes and charts time against cost, which helps find the sweet spot, often around 1024 MB.

### [4 Reasons why a "Digital Transformation" Fails, and How to Succeed](https://www.conf42.com/Cloud_Native_2023_Zach_Gardner_digital_transformation_fails__how_to_succeed)

By Zach Gardner.

- No single tool or architecture transforms a business: SOA, enterprise service buses and microservices all failed when treated as the one answer.
- This time will not be different: the same teams and customers remain, so study why companies like DHL, Disney and Casey's succeeded and work backwards for your own business.
- DHL's mobile-friendly chatbot for tracking, rescheduling and label QR codes raised both customer satisfaction and profit, because customers preferred not to talk to people.
- The end user is the star of a digital transformation, and ride-alongs and watching users on mute build the empathy that a cited Forbes figure puts at a 100 to 1 return on UX spending.
- Leadership must make the transformation a clear priority, and people whose mental model cannot stretch beyond the old way may need to leave the bus.

### [Debugging at Scale in Production - Deep into your Containers with kubectl debug and observability](https://www.conf42.com/Cloud_Native_2023_Shai_Almog_debugging_containers_kubectl_debug_observabilit)

By Shai Almog.

- kubectl exec into a minimal or crashed container leaves you without tools, and installing them can break running processes; kubectl debug instead attaches an ephemeral container that shares process space and file system.
- Never expose a JDWP remote debugging port; use kubectl port-forward to tunnel it to localhost so an IDE like IntelliJ IDEA can debug the remote pod securely.
- Remote debuggers are risky in production: breakpoints stop threads, expensive conditions can crash the app, and writable state lets insiders read credentials or raise their own privileges.
- Observability tools aimed at ops point at endpoints, not code lines; logs alone can exceed 30 percent of cloud spend, so embed SREs in teams and give developers production visibility.
- Developer observability tools add logs, non-blocking snapshots and counters at a source line across tagged server groups, with conditions such as one user ID and CPU throttling.

### [True Kubernetes Observability with eBPF](https://www.conf42.com/Cloud_Native_2023_Shahar_Azulay_kubernetes_observability_ebpf)

By Shahar Azulay.

- Observability spend has reached 20 to 30 percent of infrastructure cost, and volume or cardinality based pricing makes the bill unpredictable as microservice counts grow.
- SDK-based instrumentation ties observability to each team's development cycle, so with around 180 microservices per company SREs end up with blind spots and uneven coverage.
- eBPF runs verified, sandboxed programs in the Linux kernel, letting one agent observe every container on a Kubernetes node out of band without code changes or risk of crashing the app.
- Instead of random sampling and storing raw spans just to compute metrics like p50 latency, compute span-based metrics at the edge and capture full payloads only for failed or slow requests.
- Keeping the data plane inside your own cloud account keeps logs and traces, which may contain PII, private while still offering a hosted user interface.

### [Pairing with a ChatBot: Building DevOps Automations with a little help](https://www.conf42.com/Cloud_Native_2023_Doug_Sillars_pairing_chatbot_building_devops_automations)

By Doug Sillars.

- Runbooks are internal documentation that speed up incident resolution, ease escalation and onboarding, and only stay useful if they are kept current and shared with the team.
- Do-nothing scripting lets you write every runbook step out first, then automate individual steps as time allows until the runbook is fully automated.
- Ops and SRE teams can spend up to 55% of their time on manual toil, which automated runbooks in Jupyter notebooks with Python actions can steadily reduce.
- ChatGPT produced a working boto3 script to tag an EC2 instance after one correction for the missing region, showing chatbots can draft automation code that still needs testing.
- Scheduled runbooks can check Kubernetes pod logs for warnings and post to Slack, flag public Google Cloud VMs, or alert on daily cloud spend increases.

### [The Legend of the Arsonist Firefighter](https://www.conf42.com/Cloud_Native_2023_Einat_Mahat_legend_arsonist_firefighter)

By Einat Mahat.

- Many production fires are set by the developers who later fight them, and constant firefighting leads to burnout, so prevention deserves as much effort as response.
- Monitoring dashboards and push-based alerts should show enough but not too much, since too many false alerts cause fatigue and make real ones easier to ignore.
- A premortem before critical changes imagines the change has already failed, lists the likely causes and their impact, and plans mitigations in advance.
- Critical changes need a rollback plan with clear criteria for when to revert, not just a gradual rollout plan.
- During an incident, a communication plan with assigned roles, regular updates and plain language for non-technical stakeholders keeps everyone aligned.

### [Debugging debugging; why we must approach debugging differently](https://www.conf42.com/Cloud_Native_2023_Elinor_Sapir_debugging_debugging_differently)

By Elinor Sapir.

- A cited study found developers spend about 75% of their time fixing bugs, leaving roughly a day and a quarter per week for new code.
- Debugging suffers from three problems: fixing old code feels less rewarding than building features, bugs come with heavy pressure, and the tools no longer fit cloud native systems.
- Classic step-over debugging assumes a local app you fully control, but production cloud environments and serverless functions cannot be recreated locally.
- Leaders can make bug work more appealing by framing it as a real challenge, sharing ownership across the team, and shielding engineers from nagging stakeholders.
- Teams need tools to debug live environments without waiting weeks for a new log line, trained into the daily workflow before an incident at 3 a.m.

### [Solving Migration Pipelines](https://www.conf42.com/Cloud_Native_2023_Sindhuja_Nagarajan_solving_migration_pipelines)

By Sindhuja Nagarajan.

- Assess before you plan: inventory environments, dependencies, servers, CI/CD pipelines and even small scripts the current system quietly depends on.
- Plan the migration end to end, including how business as usual runs on the target system, how users are onboarded, and with security and governance guiding every decision.
- Test in phases for every persona, from database administrators to end users through user acceptance testing, and follow every migration with a post-migration audit.
- Change data capture is either log based, replaying the source system's logs, or query based, copying changes between timestamps; the target always lags the source, so design for the cutover.
- Assign each system one of the six Rs: rehost, replatform, repurchase, retain, retire or refactor; lift-and-shift rehosting suits moves between equivalent cloud services.

### [Building a self service DBaaS for your Internal Developer Platform](https://www.conf42.com/Cloud_Native_2023_George_Hantzaras_Dan_Mckean_self_service_dbaas_internal_developer_platform)

By George Hantzaras & Dan Mckean.

- About 95% of internal developer platforms are built on Kubernetes, largely because operators and custom resources make it extensible.
- Kubernetes operators can manage resources outside the cluster by mapping custom resources to an external service's API, so remote databases use the same tooling and permissions as local workloads.
- A database-as-a-service is often the most critical IDP component, and many companies limit choices to predefined templates such as T-shirt sizes rather than exposing every setting.
- Loose permissions in pre-production and tight restrictions in production balance developer self-service with central oversight.
- A GitOps DBaaS lets developers push an AtlasDeployment YAML with name, instance size, provider and region to a repo, Argo CD syncs it, and the Atlas Kubernetes Operator calls the Atlas API.

### [Designing Staging Environments: A Blueprint for Pre-production](https://www.conf42.com/Cloud_Native_2023_Lucas_da_Costa_staging_environments_blueprint_preproduction)

By Lucas da Costa.

- A single shared staging environment becomes a bottleneck: when it is down nobody can work, QA tests against dirty state, and designers see changes only after merge.
- Let developers spin up pre-production environments on demand, backed by simple infrastructure abstractions and an embedded infrastructure expert or platform team.
- Cap costs with a per-team resource pool and budgets, and match each environment's profile to its use: functional equivalence for development, scaled-down copies for validation.
- Seed every new environment with a fake dataset generated from the production schema with a library like Faker, which removes PII and lets you test migrations safely.
- Put preview environment links on each pull request, add alerting such as Prometheus and Alertmanager to Slack, and run synthetic and end-to-end tests against them continuously.

### [Patterns of Adoptions and Depreciation](https://www.conf42.com/Cloud_Native_2023_Omer_Kahani_patterns_adoptions_depreciation)

By Omer Kahani.

- Segment engineering teams with the technology adoption lifecycle, innovators, early adopters, majority and laggards, and use a different migration strategy for each.
- Pick innovator teams with low-risk applications and spare sprint time as design partners, and use early adopters to validate the product and its onboarding guides before GA.
- The majority fails to adopt when migration effort is too high; automatically opening pull requests for every team turned a config migration into a review and a merge click.
- Test documentation by having a team member follow the guide word by word, doing nothing that is not written, to find where readers get stuck.
- Build trust by demoing early adopter wins and involving influential staff engineers early, and use sticks like realistic support deadlines of four to eight weeks only after that.

### [How I built a serverless first SaaS startup in 30 days](https://www.conf42.com/Cloud_Native_2023_Sam_Williams_serverless_first_saas_startup_in_30_days)

By Sam Williams.

- A 30-day limit forces focus: if an idea cannot win a paying user within a month, move on; this one reached 300 free users, six paying users and 140 dollars of revenue.
- Validate both sides before building: technical feasibility, and real customer pain, such as creators saying they want to comment on LinkedIn but lack the time.
- Talking directly to potential customers, plus landing page waitlists, presales or surveys, would have given stronger validation than reading social media comments.
- Serverless on AWS let one developer ship a Chrome extension and APIs in about three days while paying nothing for idle servers if nobody signs up.
- Buy a website template and use Stripe instead of building from scratch; posting a demo video early built a waitlist of 69 people before the full launch.

## Conf42 Chaos Engineering 2023 (2023-02-16)

### [Shifting left chaos testing](https://www.conf42.com/Chaos_Engineering_2023_Pablo_Chacin_shifting_left_chaos_testing)

By Pablo Chacin.

- Chaos engineering in production sets a high bar: many teams lack battle-tested procedures, experiment results are hard to predict, and the tools often require deep infrastructure knowledge.
- A study of real-world distributed systems found 92% of catastrophic failures came from incorrect handling of non-fatal errors, and 58% could have been caught by simple testing of error handling code.
- Chaos testing shifts left by verifying known faults during development, guided by incremental adoption, application-centric faults such as latency and error rates, chaos as code, and controlled, repeatable tests.
- With k6 and the xk6-disruptor extension, a load test against the Sock Shop front end injected 100 ms of latency and 10% HTTP 500 errors into the catalog service from the test code itself.
- The front end's error rate rose to almost 12%, showing it did not retry failed catalog requests, and the same test can then validate fixes such as retries without causing retry storms.

### [Reliability in the Face of Uncertainty](https://www.conf42.com/Chaos_Engineering_2023_Benjamin_Wilms_reliability_uncertainty)

By Benjamin Wilms.

- A system is reliable when it is consistently good in quality and performance from the end user's point of view, and that consistency is what builds customer trust.
- An analysis of about 50,000 incidents found even small organizations handle around ten incidents a month, with about 24 hours on average from opening to closing each one.
- Treat past failures as test cases: monitoring showed inventory service spikes from 25 ms to 500 ms, so an experiment injected 500 ms latency during a load test and proved the system could cope.
- Replaying a past incident, latency for the hot deals service in two zones followed by a Kubernetes DNS outage, made the experiment fail and exposed a weakness to fix before it returned.
- Run experiments as end-to-end integration tests after each pre-production deployment, triggered through an API or a GitHub Action, so failed experiments flag risk before release.

### [Continuous Resilience with Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2023_Uma_Mukkara_continuous_resilience)

By Uma Mukkara.

- More than half of developers spend under 3 hours a day writing code, and fixing a bug in production costs over ten times more than catching it in QA, so earlier resilience testing frees real money.
- Cloud native teams ship fast and often skip dependency testing, so they should test their services against faults in APIs, databases, message queues, the network and Kubernetes infrastructure.
- Continuous resilience means automated chaos testing across dev, QA, pre-prod and production, involving all personas instead of only SREs running occasional game days.
- Track a resilience score, the average success of steady-state probe checks, and resilience coverage, the share of possible chaos tests actually run, similar to code coverage.
- In Harness Chaos Engineering a pipeline step can run a chaos experiment with an expected resilience score and roll the deployment back when a probe, such as front-end latency, fails.

### [Streaming Aggregation on Cloud Scale Telemetry](https://www.conf42.com/Chaos_Engineering_2023_Shay_Lin_streaming_aggregation_cloud_scale_telemetry)

By Shay Lin.

- Telemetry is the foundation of chaos engineering: client and broker metrics are what let SREs answer questions like what happens if a region goes down.
- Time series OLAP stores such as Apache Druid give faster diagnostics than a plain data store, but repetitive queries on hot entities get expensive as raw telemetry reaches millions of metrics per second.
- Confluent publishes predefined aggregations asynchronously with Kafka Streams, triggered when Druid segments fill up, so internal and external consumers share one definition of each metric.
- When aggregating telemetry in a stream processor, keep the partitioning strategy aligned with the aggregation keys, or data gets replicated across processing steps at high cost.
- Offline roll-ups such as Apache Pinot star-tree indexes or Druid custom roll-up tasks are alternatives; the more data is compressed, the narrower the set of use cases it can serve.

### [Cloud Chaos Engineering with AWS Fault Injection Simulator (FIS)](https://www.conf42.com/Chaos_Engineering_2023_Samuel_Baruffi_cloud_aws_fault_injection_simulator_fis)

By Samuel Baruffi.

- Keep unit and integration tests, but add chaos experiments for unknowns they cannot cover, such as network errors, cloud provider limits, infrastructure drift and full disks.
- AWS Fault Injection Simulator builds experiments from actions, targets, stop conditions and an IAM role, stored as JSON or YAML templates that can be version controlled and shared.
- Targets can be filtered by tag, availability zone, VPC and instance state, with a selection mode such as a fixed count or a percentage, to keep the blast radius small.
- Always attach CloudWatch alarms as stop conditions and restrict who can run experiments with fine-grained IAM and tag policies, because FIS injects real faults.
- Start with one-off experiments and game days, then move to scheduled, event-triggered and CI/CD pipeline experiments once safeguards are in place.

### [Trust Driven Development - DevOps transformation in practice](https://www.conf42.com/Chaos_Engineering_2023_Tomasz_Manugiewicz_trust_driven_development_devops_transformation_practice)

By Tomasz Manugiewicz.

- Trust combines competence, the cognitive side shown through skills and results, with character, the emotional side shown through openness, honesty and clear intentions.
- DevOps transformation changes team structure, processes and tools, and each change meets less resistance when the people driving it show both knowledge and openness.
- Breaking silos between developers, QA and operations ends the blame game of works on my machine and supports a you build it, you run it model with shared goals.
- Teams earn autonomy, such as deploying without a manual approval click, by repeatedly showing results and good intentions to the people who hold the green light.
- DORA metrics like deployment frequency and mean time to recover are easy to game with tiny stories or hidden feature flags, so honest numbers depend on trust within the team.

### [Building a more robust Apache APISIX Ingress controller with Litmus Chaos](https://www.conf42.com/Chaos_Engineering_2023_Jintao_Zhang_building_robust_apache_apisix_ingress_controller_litmus_chaos)

By Jintao Zhang.

- An Ingress controller translates Kubernetes Ingress rules into proxy configuration, and APISIX Ingress accepts three formats: standard Ingress, the Gateway API and its own custom resources.
- APISIX Ingress separates the control plane from the data plane, so all client traffic goes through APISIX and a control plane failure should not interrupt traffic, with a retry module resyncing routes after recovery.
- Skip experiments whose outcome is certain, such as an API server or data plane outage, and focus on the uncertain case: whether traffic still flows when the Ingress controller hits DNS errors, network loss or pod kills.
- Design experiments in five steps: define the system under test, choose an experiment that mimics real scenarios, state a hypothesis, run it in a controlled environment, and evaluate the results.
- LitmusChaos probes act as pluggable checks that decide an experiment's verdict, and the experiments found a bug where repeated controller pod kills caused configuration failures.

### [Pod Security Policy is Dead, Long Live...?](https://www.conf42.com/Chaos_Engineering_2023_Chris_NesbittSmith_pod_security_policy)

By Chris Nesbitt-Smith.

- Pod Security Policies never left beta; they were deprecated in Kubernetes 1.21 and removed in 1.25, so clusters relying on them need a replacement.
- Leaving a single control open, such as a hostPath volume mount, lets one pod reach the host, reuse the kubelet's credentials, impersonate a node, drain other nodes and take over the cluster.
- PSPs were hard to use because policy follows the identity creating the pod, usually a controller's service account, some fields mutate pods silently, and changes only hit pods when they are rescheduled.
- Pod Security Standards offer three fixed levels, privileged, baseline and restricted, but apply per namespace through a label with no fine-grained exemptions.
- Existing PSPs can be converted to Kyverno, Kubewarden or Gatekeeper policies, but cluster-enforced policy alone does not stop host-level exploits such as Dirty Pipe or PwnKit.

### [Why Chaos Engineering Documents Matter?](https://www.conf42.com/Chaos_Engineering_2023_Yury_Nino_documents_matter)

By Yury Nino.

- A fictional game day where automated recovery reconnected an isolated region shows why missing playbooks and unknown recovery scripts turn a controlled experiment into a customer-facing incident.
- Organize chaos engineering documents by stage: team charters, production readiness reviews and technical designs in general; chaos policies, SLOs and SLAs and on-call policies before the exercise.
- During the exercise use a chaos design document recording hypothesis, domain, duration, load, results and observability strategy, plus playbooks and incident management documents.
- Playbooks with verification, troubleshooting and escalation steps for each alert cut the time to mitigate an incident from hours of searching to minutes.
- After the chaos, write postmortems to learn why failures happened and reliability reports that communicate KPIs, targets and thresholds to management.

### [Building Resilience through Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2023_Shirisha_Vivekanand_building_resilience)

By Shirisha Vivekanand.

- The reliability pillar of the AWS Well-Architected Framework recommends testing systems through failure injection, which is the practice known as chaos engineering.
- Chaos engineering runs in five phases: understand the steady state, form a hypothesis, run an experiment with fault injection, verify the results, and learn to improve the system.
- With AWS Fault Injection Simulator, a CPU stress experiment uses a prebuilt Systems Manager action, and its impact is watched on the ECS or a custom CloudWatch dashboard.
- Terminating 50% of EC2 instances behind an Auto Scaling group tests self-healing, and a CloudWatch Synthetics canary shows how users experience the recovery.
- Run experiments regularly and in CI/CD, because assumptions such as replication times stop holding as data grows, and use game days with people new to the system.

### [Test estimation - how did I become a fortune-teller](https://www.conf42.com/Chaos_Engineering_2023_Grzegorz_Niczyporuk_test_estimation_fortuneteller)

By Grzegorz Niczyporuk.

- Test estimation is a core QA activity: it helps managers share testing capacity across projects, gives the business a clear finish date and builds the tester's professional standing.
- A total estimate is not one test's time multiplied by the run count; it must add setup and teardown, writing and tracing test cases, bug reporting, test reports and a buffer for the unpredictable.
- Factor in the context at estimation time, such as environment and application stability and team availability, and let engaged, experienced testers who know the product do the estimating.
- Communicate the estimate, monitor progress against it and update it as the cone of uncertainty narrows; asking for two extra days two weeks before release is far better than one day before.
- When asked to cut the estimate, point to the project's size and risks, ask which priorities to focus on and record that choice in the test report, or rely on your track record of accurate estimates.

### [Graceful Degradation: Keeping The Lights On When Everything Goes Wrong](https://www.conf42.com/Chaos_Engineering_2023_Tanveer_Gill_graceful_degradation_everything_goes_wrong)

By Tanveer Gill.

- Little's law (requests in flight equal throughput times response time) shows that past a service's concurrency limit requests queue up, and once median latency reaches the timeout availability falls to 50%.
- Autoscaling alone is not load management: it reacts slowly, is capped by shared compute quotas, and can amplify load onto dependencies, as in Pokemon Go's migration to Google Cloud Load Balancer.
- A concurrency limit that sheds excess requests keeps availability near 100% under overload, but a static limit goes stale with every deployment, scaling event and new dependency.
- Aperture adjusts concurrency limits dynamically by comparing response times from Prometheus with their moving average and feeding an AIMD controller inspired by TCP congestion control.
- Prioritized load shedding with weighted fair queuing lets critical paths like checkout or subscribed users win; in the demo subscribers got about four times the acceptance rate of guests.

### [Building confidence through chaos engineering on AWS](https://www.conf42.com/Chaos_Engineering_2023_Narender_Gakka_building_confidence_aws)

By Narender Gakka.

- Under the shared responsibility model for resilience, AWS runs resilient facilities, while customers decide where workloads and data live and how they fail over, which is what chaos experiments verify.
- Do not run an experiment you already expect to fail or that will trigger a known bug; fix the issue first, since every experiment should be tolerable and fail-safe.
- Four prerequisites come first: monitoring and observability across metrics, logs and traces, organizational awareness with executive sponsorship, real-world fault scenarios, and a commitment to fix what is found.
- Write a hypothesis tied to a steady state metric, such as 300 transactions per second with 99% of requests under 100 ms even when 40% of EKS nodes fail, and nodes back within five minutes.
- Use AWS Fault Injection Simulator with CloudWatch alarms as stop conditions, start on a non-critical workload with control and experiment groups, then move to production with a small canary share of real traffic.

### [How Microsoft Shift left using Chaos Engineering practices to prevent outages and improve services quality?](https://www.conf42.com/Chaos_Engineering_2023_Ravi_Bellam_Chris_Ashton__Rohith_Gundreddy_certificate_outages_resilient_dist)

By Ravi Bellam, Chris Ashton & Rohith Gundreddy.

- Azure Chaos Studio offers agent-based faults such as CPU, memory and disk pressure on VMs, service-direct faults such as Cosmos DB failover, Chaos Mesh faults for AKS, and NSG rules that use service tags to block a service in one region.
- Split chaos scenarios into nominal ones, such as resource pressure and dependency disruption that run quickly in CI/CD as build qualification, and disaster ones, such as Azure AD, DNS or zone outages, run in controlled environments.
- Microsoft's security organization onboarded 55 services with 65 more in progress, uncovering 60 previously undetected bugs and preventing 22 critical issues.
- Experiments caught real defects: operation failures under 99% CPU pressure, and services that crashed and failed to recover when network packets to storage were slowed under heavy load.
- An Azure DevOps extension runs load tests and nominal chaos scenarios on every official build in pre-production, with automatic biweekly disaster scenarios.

### [A/B testing platform at scale](https://www.conf42.com/Chaos_Engineering_2023_Riteek_Srivastava_ab_testing_platform_at_scale)

By Riteek Srivastava.

- An experimentation service sits in the request path of every flow it branches, so it needs low latency, high availability and high throughput, while eventual consistency of experiment changes is acceptable.
- Gojek's Litmus platform sees six to seven times more reads than writes, so splitting read and write clusters, with reads served from a Postgres replica, lets each scale and deploy independently.
- The split architecture topped out around 500k RPM, because Postgres connection limits blocked horizontal scaling and all clients shared CPU for rule parsing.
- Moving evaluation into a sidecar next to each client, which syncs experiments from the write servers every few seconds into BadgerDB, spreads the CPU cost so heavy users no longer slow down light ones.
- With the sidecar design the platform served about 1.6 million RPM at a 99th percentile latency of about 9.5 ms, with central monitoring of every sidecar in New Relic and Grafana.

### [Vaccinate your Software, Build its Immunity](https://www.conf42.com/Chaos_Engineering_2023_Vipin_Jain_vaccinate_your_software_immunity)

By Vipin Jain.

- Chaos engineering works like a vaccine: injecting small, controlled harm such as latency, CPU failure or a network black hole builds a system's immunity before real outages hit.
- Follow five principles: hypothesize around steady-state behavior, vary real-world events, run experiments in production, automate them continuously, and minimize the blast radius.
- Pick experiment variables for their learning value and the user's experience, not because they are easy to run or because every possible variable can be thrown in.
- A known/unknown matrix applied to a replicated database, from a single replica failing up to a whole region failing over, turns gaps in understanding into a prioritized experiment plan.
- The eight fallacies of distributed computing, such as a reliable network and zero latency, are a good source of packet loss and latency experiments.

## Conf42 DevOps 2023 (2023-01-26)

### [Why you should never use static shared secrets in GitHub Actions](https://www.conf42.com/DevOps_2023_Kenneth_DuMez_static_shared_secrets_github_actions)

By Kenneth DuMez.

- GitGuardian counted 6 million secrets leaked in 2021, double 2020, and a company with 400 developers finds about 1,050 unique leaked secrets, each appearing around 13 times.
- GitHub encrypted secrets still leak through transformed values and unregistered dynamic credentials such as signed JWTs, and anyone with write access can read every repository secret.
- Duplicating secrets in vaults and repositories makes rotation painful and widens the attack surface, while secret scanners only react after a leak.
- Teleport Machine ID, added for GitHub Actions in Teleport 11, replaces long-lived credentials with short-lived certificates issued to a bot through a join token bound to a specific repository.
- Give the Machine ID bot a least-privilege role and a dedicated login, and use the Teleport audit log to see exactly which commands each workflow ran on SSH nodes, databases or Kubernetes.

### [Microservices from a DevOps perspective](https://www.conf42.com/DevOps_2023_Gaston_Cacheffo_microservices)

By Gaston Cacheffo.

- Keep branching simple with trunk-based development or GitHub flow, use git tags for versioning, and gate pull requests with build validation pipelines.
- Keep microservices lightweight by moving authentication to the API manager and using an external identity provider with JWT roles instead of building your own.
- Promote the same built artifact through every environment instead of rebuilding, use shared pipeline templates, and automate schema changes with tools like Flyway or Liquibase.
- Never commit secrets: keep sensitive values in a vault, environment-specific ones in variable groups, and use environment variables and Kubernetes ConfigMaps for shared infrastructure settings.
- Use an APM tool for end-to-end tracing with daily ingestion caps and sampling that keeps all errors, and use feature flags to separate business releases from continuous deployment.

### [Why Put Sec in DevOps – and How](https://www.conf42.com/DevOps_2023_Greta_Jocyte_put_sec_in_devops)

By Greta Jocyte.

- IBM's latest breach report puts the average data breach at 4.35 million dollars, rising to 5.57 million without sufficient security measures, with about 227 days to remediate.
- Document security best practices such as pull request review rules, logging and error handling, and a vulnerability management policy with severity-based deadlines, drawing on OWASP, the SANS Top 25 and the CSE Engineering Playbook.
- Threat model every major architecture change with frameworks like STRIDE or MITRE ATT&CK and tools like OWASP Threat Dragon, and upskill at least one developer to lead it.
- Automate security checks: container and dependency scanning with tools like Trivy or SonarQube, static analysis, git-secrets commit hooks and automated secret rotation, while knowing what the tools miss.
- Cloud security is a shared responsibility: review provider defaults, such as Azure settings that allow access from other tenants, and phase recommendations to what the team can maintain.

### [V-Net Vs. Public Network: How to Choose What's Right For You](https://www.conf42.com/DevOps_2023_Hong_Bu_vnet_public_network)

By Hong Bu.

- Microsoft-hosted Azure DevOps agents are quick to start, with prebuilt images, tools and managed patching, but they always run on the public network.
- When an Azure web app restricts its SCM deployment site to the virtual network, a public hosted agent fails with an IP forbidden error.
- Temporarily adding the agent's IP to the access list with a PowerShell script works, but a zero-trust security team can still reject any public IP allowance, even briefly.
- The secure fix is a self-hosted agent pool: build a custom image of about 8 GB, publish it to an Azure compute gallery, run a VM scale set inside the VNet and point the pipeline's pool setting at it.
- Treat security as the first design concern and talk to the customer's security team early, since a self-hosted agent took about a week of trial and error to stabilize.

### [Subdomain hijacking - why DevOps is making us more vulnerable](https://www.conf42.com/DevOps_2023_Simon_Gurney_subdomain_hijacking_vulnerable)

By Simon Gurney.

- A dangling DNS record pointing at GitHub Pages with no site behind it can be claimed by anyone, because GitHub only checks that the record points to it before serving an attacker's repository.
- An NS delegation to an AWS Route 53 hosted zone that does not exist can be taken over by repeatedly creating zones in another account until AWS assigns the same name servers, often within minutes.
- DevOps habits widen the attack surface: more SaaS services, ticket delays between developers and the ops team that owns DNS, and copy-pasted Terraform NS records that look fine in review.
- A hijacked subdomain enables credible phishing links, real email through MX records after an NS takeover, and theft of session tokens when cookies are loosely scoped with a leading dot.
- Audit DNS regularly with a removal process, join bug bounty programs, extend pen test scope to DNS, and run the open source DNS Reaper in pipelines to fail deployments that create takeover risks.

### [Open Source Observability with OpenTelemetry](https://www.conf42.com/DevOps_2023_Nocnica_Mellifera_open_source_observability_opentelemetry)

By Nocnica Mellifera.

- Observability is a design criterion measured as time to understanding, the first half of time to resolution, not a single tool.
- Microservices let new hires contribute in weeks instead of months, but they make outages harder to understand because nobody holds the whole map of services.
- Distributed tracing adds a trace header early, passes it along with each request and stitches spans into a waterfall; roughly 99.9 percent of trace data is never viewed.
- The OpenTelemetry Collector batches, filters and enriches data with processors, so PII can be stripped inside your own cloud before anything leaves the network.
- Language support is better than the status table suggests, since Ruby is used in production at Shopify; for a proof of concept, report straight to Prometheus and add a collector later.

### [Manage Kubernetes addons for multiple cluster using runtime state](https://www.conf42.com/DevOps_2023_Gianluca_Mardente_kubernetes_addons_multiple_cluster_runtime_state)

By Gianluca Mardente.

- Sveltos runs in one management cluster and manages add-ons in every reachable cluster, detecting Cluster API clusters automatically and letting GKE or EKS clusters be registered.
- A Sveltos ClusterProfile pairs a Kubernetes label selector with the Helm charts to deploy, such as Kyverno, on every matching cluster.
- Chart values can be fetched from the management cluster at deploy time, for example passing each cluster's pod CIDR to Calico.
- An agent in each managed cluster reports drift, so an add-on deleted by hand is redeployed automatically with no admin action.
- A Classifier labels clusters by runtime state such as Kubernetes version, so upgrading a cluster from 1.24 to 1.25 swaps in the matching Gatekeeper version without manual relabeling.

### [Flux or ArgoCD, which one to choose ?](https://www.conf42.com/DevOps_2023_Ismael_Hommani_Clement_Loiselet_flux_argocd)

By Ismael Hommani & Clement Loiselet.

- GitOps replaces imperative pipelines that hold cluster credentials with an in-cluster agent that declaratively pulls manifests from git; never install Flux and ArgoCD on the same cluster.
- Flux builds on familiar Kubernetes primitives with small single-purpose CRDs (sources, Kustomizations, HelmReleases) that form a dependency graph, while ArgoCD centers on one rich Application CRD grouped by AppProjects.
- ArgoCD supports multi-cluster targets and multi-tenancy through AppProjects, RBAC and SSO out of the box; Flux needs one install per cluster and emulates tenancy with Kubernetes and git RBAC.
- ArgoCD adds safety for less Kubernetes-savvy teams, with a web UI, manual sync buttons and no pruning by default, whereas Flux applies everything in git, including deletions.
- In a benchmark of 200 deployments on EKS, both deployed equally fast, but ArgoCD used much more memory, growing with the number of objects it tracks.

### [Practical introduction to OpenTelemetry tracing](https://www.conf42.com/DevOps_2023_Nicolas_Frankel_opentelemetry_tracing)

By Nicolas Frankel.

- Observability rests on metrics, logging and tracing; for logs, print JSON to the console in containers and ship them to a centralized system so they can be parsed, searched and expired.
- The W3C Trace Context spec defines a trace as the whole business transaction and spans as its parts in each component, linked by parent-child IDs.
- OpenTelemetry merged OpenTracing and OpenCensus, is a CNCF project under the Apache license, and works with existing Jaeger and Zipkin collectors through their OpenTelemetry interfaces.
- Start with auto-instrumentation, which needs no code changes: on the JVM just add the OpenTelemetry Java agent in the Dockerfile, and Apache APISIX has an OpenTelemetry plugin with per-route sampling.
- Add manual instrumentation for detail, such as the @WithSpan and @SpanAttribute annotations in Spring Boot to capture internal methods and parameters like a product ID.

### [Feature flags in terraform](https://www.conf42.com/DevOps_2023_Prabesh_Thapa_feature_flags_terraform)

By Prabesh Thapa.

- Terraform feature toggles combine the count meta-argument with a conditional expression; setting count to 0 means the resource is not created at all.
- Environment-based toggles use a variable such as env so dev gets one small VM while prod gets three larger instances from the same code.
- Since Terraform 0.13, count can be passed to a whole module, so one flag can switch an entire load balancer or database module on or off.
- Keeping all feature flags in a single configuration file gives a full picture of the infrastructure without digging through variables and resources.
- Feature flags in infrastructure code support blue-green and canary rollouts, for example through floating IPs or AWS load balancer target groups.

### [Observability of Microservices using Open Source Solutions](https://www.conf42.com/DevOps_2023_Shubham_Srivastava_observability_microservices_open_source)

By Shubham Srivastava.

- Observability should be a day-one concern: without it teams guess at failures, and sometimes the first sign of a problem is a huge cloud bill from premature autoscaling.
- No single database stores logs, metrics and traces, so a fully open source backend uses Prometheus for metrics, Loki for logs, Tempo for traces and Grafana for visualization.
- Odigos acts as an observability control plane that auto-instruments applications without code changes and deploys and scales collectors based on traffic.
- Odigos can opt out to instrument every current and future application, or opt in to instrument only selected ones.
- In Grafana, exemplars link a metric data point to its Tempo trace, and the trace ID then pulls the matching logs from Loki for end-to-end debugging.

### [Autonomous Multi-Cloud Serverless Deployment and Optimized Management](https://www.conf42.com/DevOps_2023_Maciej_Riedl_autonomous_multicloud_serverless_deployment_optimized_management)

By Maciej Riedl.

- The open source Melodic platform deploys one application across clouds such as AWS and OpenStack from a cloud-agnostic CAMEL model, which can be built visually in the CAMEL Designer.
- Instead of fixed machine sizes, the model sets constraints such as minimum and maximum RAM, and a solver picks concrete resources by maximizing a utility function, for example cost against performance.
- Deployment runs as fetching offers, generating the constraint problem, reasoning, and deploying, which also installs software and wires up custom metrics.
- In a genome analysis demo on Spark with 576 computations and a 60 minute deadline, Melodic added a second worker automatically once estimated time exceeded time left, with no manual action.
- The Morphemic extension adds an ensemble of forecasting models such as ARIMA, TFT and Prophet, so the platform can reconfigure before a predicted load spike instead of reacting to it.

### [Building Modern Data Streaming Apps with Python](https://www.conf42.com/DevOps_2023_Tim_Spann_modern_data_streaming_apps)

By Tim Spann.

- Apache Pulsar separates compute from storage, so clusters can be partitioned, rebalanced and scaled elastically without downtime, and old data can be tiered to cloud storage or Hadoop.
- Always set a key and a producer name on each Pulsar message; keys help partitioning, compaction and lookups, and the built-in schema registry versions Avro, Protobuf and JSON schemas.
- Pulsar protocol handlers accept MQTT, AMQP, Kafka and WebSockets, so existing Kafka Python libraries or Paho MQTT clients can send data without Pulsar-specific code.
- Pulsar Functions in Python act like a small Lambda: a process method runs per message, can call libraries such as a sentiment model, and routes output and logs to configurable topics.
- Each consumer subscription keeps its own position in the broker, so a client that reconnects resumes at the right message, and acknowledged messages can be cleaned up.

### [Don't get out of bed for anything less than an SLO](https://www.conf42.com/DevOps_2023_Joe_Blubaugh_bed_less_slo)

By Joe Blubaugh.

- Noisy, unactionable pages feed burnout through unclear expectations, no chance to unplug and no time for meaningful work.
- Define service level indicators from what users need, such as successful requests over all requests or 99th percentile latency under a threshold, expressed as a number between 0 and 1.
- Measure objectives over 7 to 28 days and start low: 99 percent over seven days allows about 1 hour 41 minutes of downtime, while five nines over a month allows only about 25 seconds.
- Alert on symptoms users feel, like broken checkout, not causes like pods running out of memory; underlying causes belong in normal maintenance work.
- Use multi-window error budget burn rate alerts, for example paging only when both the 5 minute and 1 hour burn rates exceed 14 times the budget.

### [Is It Time To Put Your Pet Kubernetes Down?](https://www.conf42.com/DevOps_2023_Chris_NesbittSmith_put_kubernetes_down)

By Chris Nesbitt-Smith.

- Kubernetes turns nodes and workloads into cattle, but the clusters themselves become pets once each is hand-loaded with add-ons before any business app runs.
- Running many clusters across environments and teams with different versions and ingress choices such as Kong, Nginx and Envoy creates a pet shop that is hard to patch and upgrade.
- The operational layer of log aggregation, certificate issuers, policies and service mesh delivers no business value and undoes the cloud shared responsibility model.
- Bespoke stacks mixing Linkerd, Istio, Kyverno, OPA and Helm make hiring a unicorn hunt and onboarding slow.
- Keep it simple: prefer vanilla, managed cloud services, and keep a cluster only if it can be rebuilt immutably from code without anyone noticing.

### [AI-driven DevOps CI/CD pipelines](https://www.conf42.com/DevOps_2023_Michele_Dodic_Francesco_Sbaraglia_aidriven_devops_cicd_pipelines)

By Michele Dodic & Francesco Sbaraglia.

- A CI/CD platform is critical infrastructure, since hotfixes during outages depend on it, so treat it as a monitored service rather than a black box.
- Track CD speed (which drives MTTR), build test success rate, deployments per month, lead time for changes, change success rate and platform availability.
- Attaching OpenTelemetry to the Jenkins controller yields traces, metrics and logs for every pipeline stage without installing anything on each dynamic Kubernetes agent.
- Run a synthetic smoke-test pipeline every 15 minutes across all stages, and gate production deploys on the remaining SLO error budget.
- Feed pipeline KPIs into an AIOps tool such as Splunk IT Service Intelligence, train a random forest on 14 days of data to predict service health 30 minutes ahead, and alert or auto-remediate before failures.

### [How to move fast without breaking things!](https://www.conf42.com/DevOps_2023_Sinan_Kucukkoseler_move_fast_without_breaking_things)

By Sinan Kucukkoseler.

- Spending about 10 percent extra time and effort up front usually prevents around 90 percent of the issues a fast-moving team would otherwise face.
- Experiments must meet current quality standards, because a slow or buggy feature can make users reject an idea they would actually have liked.
- Set and broadcast priorities such as throughput over latency early, then use evolutionary architecture fitness functions and start with the lowest-complexity design.
- Build a walking skeleton from week one and tackle high-value, high-complexity and risky parts first instead of joining components at the end.
- Add timeouts, retries, circuit breakers, bulkheads, rate limiting and observability while building integrations, not in the last week, and rehearse failures with game days and runbooks.

### [DevOps best practices for DataOps Mesh](https://www.conf42.com/DevOps_2023_Agita_Jaunzeme_best_practices_dataops_mesh)

By Agita Jaunzeme.

- If a process can be written down as paper instructions, it can be automated: a manual deployment checklist was scripted until it could run about 280 times in two hours.
- DataOps applies DevOps to data engineering, with a lifecycle of plan, code, orchestrate, test, deploy, execute, monitor and feedback.
- Data Mesh makes domain teams own their data as a product, but dependencies remain until those same teams also own orchestration, CI/CD and infrastructure.
- Versatile Data Kit lets teams build, run and manage data pipelines with basic Python or SQL, with a control service for deployment, scheduling and alerts that tell user errors from platform errors.
- The main blockers for combining DataOps and Data Mesh are the mix of domain, data and DevOps skills needed, and whether management trusts domain teams with full infrastructure ownership.

### [Why are people developing inside containers? How Codespaces takes containerization to the next level](https://www.conf42.com/DevOps_2023_Rizel_Scarlett_developing_inside_containers_codespaces_containerization)

By Rizel Scarlett.

- Containers package code with all its dependencies so dev mirrors production, ending the it-works-on-my-machine problem; the idea goes back to chroot in 1979, FreeBSD jails and cgroups before Docker in 2013.
- GitHub Codespaces runs a development container on a cloud VM with a full IDE and terminal, unlike the browser-only web editor opened with the period key, and includes 60 free hours a month.
- A devcontainer.json file defines the Dockerfile, extensions, forwarded ports and post-create commands, so new hires can commit code on day one instead of following setup documents.
- Docker Compose in a codespace can run several containers at once, such as a web server alongside a Postgres database.
- The gh CLI can list, create, rename and delete codespaces, and forwarded ports can be shared privately, within an organization or publicly.

### [N tips for growing a healthy and active community around your open source project](https://www.conf42.com/DevOps_2023_Trista_Pan_n_tips_growing_healthy_community_open_source_project)

By Trista Pan.

- A healthy open source community can be judged by code quality, license and copyright, documentation and articles, a place for feedback and issues, and above all the number of people involved.
- Apache ShardingSphere grew from zero GitHub stars to more than 17,000, with over 400 contributors and 15 releases, under the commercially friendly Apache license.
- A project grows when it solves real production problems for many people and keeps evolving with trends such as moving to Kubernetes and the cloud; abandoned Apache projects end up in the Attic.
- Besides user documentation, write community documentation on how to get involved and raise a first pull request, plus a code of conduct and contribution rules that keep the code base consistent.
- Keep communication open and give contributors a visible growth path from user to contributor, committer and PMC member, recognized through votes and swag.

### [Architecting .NET Microservices in a Docker Ecosystem](https://www.conf42.com/DevOps_2023_Hamida_Rebai_net_microservices_docker_ecosystem)

By Hamida Rebai.

- Microservices are small, independently deployable services that own their own data, supported by service discovery, an identity provider and an API gateway that handles routing, authentication, SSL termination and rate limiting.
- A Docker image is an immutable snapshot and a container is its running instance; images can be tagged so several aliases point to the same build.
- A multi-stage Dockerfile builds .NET apps on the official SDK image, copies the csproj and runs dotnet restore as a separate cached layer, then publishes into a smaller runtime image.
- Visual Studio 2022 and Visual Studio Code with the Docker extension can add Docker support, build images and push them to Azure Container Registry or Docker Hub.
- For running containers on Azure, use App Service or Container Instances for single containers, AKS for full orchestration, and Azure Container Apps to avoid Kubernetes complexity.

### [Observability vs. Performance Monitoring: What's the difference and why should I care?](https://www.conf42.com/DevOps_2023_Sarah_Morgan_observability_vs_performance_monitoring)

By Sarah Morgan.

- Monitoring answers known questions such as average response time, while observability lets you ask new ones, like why only one customer is having a problem, using high-cardinality data.
- Observability comes from 1960s control theory: how well a system's internal state can be inferred from its external outputs; monitoring is one part of it.
- Collecting data alone does not make a system observable; logging everything builds an expensive dumpster of data that is hard to navigate.
- Metrics suit alerting but lose the detail needed for diagnosis, distributed traces follow one request across services as spans, and logs are most useful when correlated with traces.
- OpenTelemetry, the second most active CNCF project after Kubernetes, gives a vendor-agnostic standard; its collector can filter data and send it to several backends without swapping agents.

### [Humana DevOps Journey - The Road Less Traveled](https://www.conf42.com/DevOps_2023_Rupesh_Kumar_Andrew_Foster_humana_devops_journey)

By Rupesh Kumar & Andrew Foster.

- Humana's DevOps model rests on active listening to engineers, empowering diverse teams to fail fast, guiding them with shared standards for branching, progressive delivery and GitOps, and measuring with data.
- A core rule was that engineers never leave their native pipelines to release to production; change management, security and quality checks are integrated into the pipeline instead.
- Greenlight API is a required pipeline task that checks each build against the SDLC, security and code-quality scans, then automatically opens ServiceNow change orders.
- A developer control plane lets teams self-serve tools such as SonarQube projects and JFrog Artifactory repos, while teams own their pipelines as part of the application.
- Across 1,600 applications and 17,000 CI/CD pipelines, Humana reports 56 percent automated releases, an 80 percent lead-time improvement and 97 percent of releases eligible for production.

### [Creating Products through DevOps: The Story of VSHN](https://www.conf42.com/DevOps_2023_Adrian_Kosmaczewski_creating_products_vshn)

By Adrian Kosmaczewski.

- VSHN built APPUiO Cloud on OpenShift 4 in about six months, from spring 2021 to a public launch that autumn, and retired the older APPUiO Public within a year.
- Start a new product with written documentation agreed by everyone, from product owners to the engineers who will run it, so asynchronous teams share one source of truth.
- Structure the team first and let the architecture mirror it: embrace Conway's law instead of fighting it.
- Keep everything as code in git, including Kyverno security policies, infrastructure and docs built with Antora, and use Project Syn GitOps to push changes to many clusters at once.
- A CPU request pricing flaw found after launch was fixed openly, with clear communication and updated docs, and no customer was lost.

### [Automated DevSecOps maturity Assessment using Next-gen Technologies](https://www.conf42.com/DevOps_2023_Sandeep_Panghal_Juan_Antonio_Conde_automated_devsecops_maturity_assessment_nextgen)

By Sandeep Panghal & Juan Antonio Conde.

- Survey-based DevSecOps maturity assessments rely on manual effort across many data sources; DATA HOOK instead calculates metrics automatically through the APIs of tools teams already use, such as JIRA.
- The tool was built cloud based, technology and industry agnostic, and configurable to any DevOps, code quality or security testing tool with standard APIs.
- Benchmarks compare business units and teams while keeping each group's data anonymized, and error reports explain why an application's data is missing from the dashboard.
- At Zurich more than 200 applications from twelve business units were onboarded, with onboarding automated through Azure Pipelines and no manual intervention.
- Lead time to market KPIs decreased by 9 percent over nine months after continuous, automated measurement replaced manual metric collection.

### [Set Up a “Production-Ready” Kubernetes Cluster in 10 Minutes](https://www.conf42.com/DevOps_2023_Abhimanyu_Selvan_productionready__kubernetes_cluster_in_10)

By Abhimanyu Selvan.

- A production-ready Kubernetes cluster needs more than Kubernetes: infrastructure, security, authentication, observability, and release tooling that must be chosen and integrated.
- Kubernetes Bootstrapper uses Terraform to create a DigitalOcean cluster and container registry and installs Argo CD automatically as part of the same apply.
- Argo CD's app of apps pattern, packaged as a Helm chart, lets one parent bootstrap app install child apps like cert-manager, Traefik, metrics server and the Trivy operator.
- Apps are switched on or off with flags in the values file, and changes take effect only after being pushed to Git, which keeps Git the auditable source of truth.
- Robusta adds the observability layer with a bundled Prometheus stack, Grafana dashboards and Slack notifications when something goes wrong in the cluster.

### [DataOps as a Service](https://www.conf42.com/DevOps_2023_Antoni_Ivanov_dataops_aas)

By Antoni Ivanov.

- Industry surveys put the share of data and AI projects that never reach production at roughly 60 to 80 percent, the gap DataOps aims to close.
- Data practitioners optimize for agility while infrastructure and operations teams optimize for reliability, the same conflict that existed before DevOps.
- Treat data as a product with clear ownership, not as a side effect flowing from source to report.
- Versatile Data Kit plugins let infrastructure teams intercept every SQL query a data job sends, for example to collect lineage or enforce limits, across all jobs at once.
- The Versatile Data Kit control service gives data engineers one-command deploys while ops teams extend the job builder Docker image to add central tests or strip execution privileges.

### [Let's Make a Pact - Don't Break my API!](https://www.conf42.com/DevOps_2023_Frank_Kilcommins_dont_break_my_api)

By Frank Kilcommins.

- Gartner expects up to 50 percent of microservices to fall outside traditional API management by 2025, raising the risk of zombie and shadow APIs.
- Good extensibility helps: tolerant must-ignore clients, semantic versioning, clear extension points and changelogs, and never adding required inputs, removing outputs or changing property types.
- Extensibility alone is not enough because of Hyrum's Law: with enough users, every observable behavior of an API becomes something someone depends on.
- Leaning on end-to-end tests for microservices is slow, flaky and costly; if services cannot be deployed independently, the result is a distributed monolith.
- Bi-directional contract testing in Pactflow compares a provider's verified OpenAPI contract with consumer pacts, and the can-i-deploy check blocks only changes that break real consumer expectations.

### [Building, Deploying and Observing SDKs as a Service](https://www.conf42.com/DevOps_2023_DeveloperSteve_Coochin_building__deploying_observing_sdks_aas)

By DeveloperSteve Coochin.

- OpenAPI Generator turns an OpenAPI spec, or older Swagger docs, into SDKs and docs for many languages, either as a local CLI or as a containerized service.
- The default Mustache templates can be customized for your own SDK style, as Square did when it published its templates for community contributions.
- Regenerate SDKs only when a new API version reaches staging, not continuously, and use distributed tracing to observe the API, the generator container and the generated SDKs.
- When generating 40 to 50 SDKs at once, get the Python SDK working first: it is the strictest, and the other languages usually follow easily.
- Always test generated SDKs before release, for example by deploying them to Lambda or containers to check memory use and cold starts; shipping untested SDKs once flooded support with broken reports.

### [The Hidden Cost of Instrumentation](https://www.conf42.com/DevOps_2023_Prathamesh_Sonpatki_cost_instrumentation)

By Prathamesh Sonpatki.

- A default three-node Kubernetes cluster with Prometheus already ships about 40k active series, before any custom metrics are added.
- The visible costs of instrumentation are cardinality, churn, operations, scale, tuning and toil; the biggest hidden cost is distraction from product work.
- Teams often emit far more telemetry than they use, sometimes only 10 to 20 percent, yet pay for storing all of it.
- Collect only vital early-warning signals, like a smartwatch tracking heart rate, and dig into detailed data only when those vitals look off.
- Prune default metrics aggressively, shorten retention, and set organization-wide access and storage policies so instrumentation stays consistent and affordable.

### [How to achieve (actual) GitOps with Terraform and Kubernetes](https://www.conf42.com/DevOps_2023_Roberth_Strand_achieve_gitops_terraform_kubernetes)

By Roberth Strand.

- Terraform stored in Git and run by pipelines is still CI/CD, not GitOps; GitOps moves deployment out of the pipeline into software agents.
- The OpenGitOps principles say the desired state is declarative, versioned and immutable, pulled automatically, and continuously reconciled by agents.
- The Weaveworks TF controller builds on Flux to define Terraform as a Kubernetes custom resource, running each plan and apply in a short-lived runner pod.
- Without a configured backend the TF controller keeps the Terraform state and plan as Kubernetes secrets, which suits demos while production state belongs elsewhere, such as Terraform Cloud.
- Terraform resources can write outputs to secrets and declare dependsOn, so a workload module waits for shared resources and reuses their subnet ID and resource group name.

### [Baking in Reliability](https://www.conf42.com/DevOps_2023_Ricardo_Castro_baking_in_reliability)

By Ricardo Castro.

- Start by asking many people what reliability means to them and to the organization, to find a shared language and spot mismatches in expectations.
- The career cold start algorithm uses 30-minute meetings with three questions: what do I need to know, what difficulties will I hit, and who should I talk to next.
- Attack recurring pain points early to build credibility and free up time, but keep that firefighting time-bounded so there is room for project work.
- Make reliability work visible by tracking it in the same tools and working model as other work, such as Jira tickets, epics and Scrum or Kanban.
- Adopt a reliability framework such as SLOs so teams share one language and can decide whether to ship features or invest in operational work.

### [Plan CI/CD on the Enterprise level!](https://www.conf42.com/DevOps_2023_Pawel_Piwosz_cicd_enterprise_level)

By Pawel Piwosz.

- Design CI/CD from the organization down, not from code plus tool plus environments: Conway's law means the pipeline mirrors how teams communicate, which Team Topologies helps shape.
- A CI/CD architecture covers branching, delivery strategy, artifact management, SDLC, quality gates, capabilities, constraints, responsibilities, releases, rollbacks, KPIs, monitoring, value streams, tools and security.
- Any manual test, manual quality gate or change committee rules out continuous deployment, and long quality gates cannot fit a project that must deliver every few minutes.
- Agree rollback and deployment strategies across teams, including RTO, RPO, roll back versus roll forward and database handling, since mixing canary and recreate on tightly coupled services breaks things.
- Separate technical monitoring from operational measurement with DORA metrics, consolidate duplicate tool licenses, and build SBOM generation and dependency scanning into pipelines.

### [Don't Forget the Humans](https://www.conf42.com/DevOps_2023_Julie_Gunderson_Ana_Margarita_Medina_dont_forget_humans)

By Julie Gunderson & Ana Margarita Medina.

- The AWS Well-Architected reliability principles are automatic recovery triggered by business KPIs, testing recovery procedures with chaos engineering, scaling horizontally to avoid single points of failure, and managing change through automation.
- Incident response, which grew out of the Incident Command System created after 1970s California wildfires, runs through prepare, detect, assess, mobilize, respond, recover and learn, and the same steps work for personal crises.
- About two in five tech workers show a high risk of burnout, and on-call DevOps and SRE roles likely face even more; watch for exhaustion, lost motivation, isolation and physical symptoms.
- Apply observability and capacity planning to yourself: track sleep, mood and habits, know your limits, and check in at least quarterly with a burnout survey.
- Run blameless postmortems at work and on yourself, asking how and what instead of why, and avoid single points of failure in people as well as systems.

### [Platform Engineering: Why and How to start](https://www.conf42.com/DevOps_2023_Serg_Hospodarets_platform_engineering)

By Serg Hospodarets.

- DevOps is the methodology and platform engineering is one way to implement it: a company-specific platform that takes cognitive load off product delivery teams.
- Treat the platform as a product whose customers are internal developers, measure adoption and net promoter score, and win a pilot team that pulls the platform rather than having it pushed.
- Consider a platform team once engineering reaches roughly 50 people, after CI/CD tooling, cloud provider and target tech stack are already decided.
- A platform matures from a simple Docusaurus portal to Backstage with application templates, for example JHipster-generated services, wired to GitHub Actions, Terraform and AWS deployment.
- Upgradability is the costly part, from about 20,000 dollars a year for a small platform to over half a million for large ones; JHipster upgrade branches, codemods and Renovate keep it down.

### [The State of DevOps - Capabilities for Building High-performing Technology Teams](https://www.conf42.com/DevOps_2023_Nathen_Harvey_Amanda_Lewis_building_highperforming_teams)

By Nathen Harvey & Amanda Lewis.

- In a Log4Shell story, a team with continuous integration, automated tests and independently deployable components patched in days, while a tightly coupled microservices site with manual builds took over 20 days.
- The 2022 DORA research found software delivery performance predicts organizational performance only when operational performance, meaning reliability, is also high.
- SRE investment follows a J-curve: teams adopting the first few practices may see reliability dip before it climbs, so stick with it.
- Teams strong in version control and loosely coupled architecture show 3.8 times higher organizational performance, and generative high-trust cultures adopt supply chain security practices more readily.
- There is no maturity model: start from the outcomes you want, find the capability holding the team back, and invest there instead of boiling the ocean.

### [Making DevOps Friendlier for Developers](https://www.conf42.com/DevOps_2023_Arsh_Sharma_devops_friendlier_for_developers)

By Arsh Sharma.

- CI/CD pipelines and staging environments shortened the outer feedback loop but left the inner loop of writing code on a laptop far from production.
- Local clusters such as minikube or kind never fully match production, so reproducing production bugs keeps pulling ops engineers into per-developer setups.
- Cloud dev environments move development into the same Kubernetes clusters where production, staging and CI already run.
- With the open source Okteto CLI, ops write one manifest describing how to build and deploy every microservice, and developers start the whole stack with a single okteto up command.
- Okteto swaps a running container for a dev container with two-way file sync, so code saved locally shows up instantly in a production-like environment.

### [How to change culture, not just tools](https://www.conf42.com/DevOps_2023_Christopher_Harrison_change_culture__not_just_tools)

By Christopher Harrison.

- Buying a new CI/CD or project management tool no more changes a team than buying a treadmill makes someone a runner; team culture was the most common blocker leaders reported.
- Start with why you want to change, such as being more responsive to customer feedback on a mobile app, and only then pick the tools that remove the barriers.
- Win over leaders and also opinionated developers, because skeptics who are convinced become the strongest champions for change.
- Define measurable success, form new cross-pollinated teams, and pilot on a Goldilocks project such as a widely shared internal library.
- Add behaviors before changing them: introduce code reviews, linting and unit tests first, and teams will drift toward smaller pull requests on their own.

### [Platform Engineering is all about product](https://www.conf42.com/DevOps_2023_Gal_Bashan_platform_engineering_product)

By Gal Bashan.

- Only around 3 percent of organizations reached the DevOps ideal; most rebuilt the dev and ops silo under new names, first DevOps and then SRE, and platform teams risk doing the same.
- Measure an internal developer platform on security, cost and developer experience, using cycle time, MTTR and above all developer attrition as signals.
- Solve problems developers actually have: a tool for streaming Kinesis traces to laptops went unused because nobody needed it.
- Interview developers, sit in retros and review recent root causes, then ship an MVP and iterate; a generic shared library built for six months was dropped by other teams within two weeks.
- Treat the platform as a product led by a platform product manager, and make it useful enough that developers choose it instead of mandating it.

### [Have your head in the clouds while keeping your feet firmly on the ground](https://www.conf42.com/DevOps_2023_Radoslaw_Piliszek_head_in_the_clouds_feet_firmly_on_the_ground)

By Radoslaw Piliszek.

- The cloud continuum extends the public cloud toward fog (private clouds and data centers), edge sites such as micro data centers and telco multi-access edge, and IoT devices.
- Cloud-only setups fall short when latency, bandwidth, specialized hardware like FPGAs, or compliance rules such as GDPR, CCPA, PCI DSS and HIPAA require data or compute to stay off the cloud.
- A meta operating system manages sets of computers across many sites and provides common services to programs running on them, layered on top of existing operating systems.
- NebulOus models infrastructure, application requirements and data streams in declarative YAML built on Kubernetes custom resource definitions and custom controllers.
- The planned NebulOus architecture uses two-layer orchestration: a core Kubernetes cluster federated with local clusters at each cloud, fog or edge site, which keep running degraded if disconnected.

### [Compelling Code Reuse in the Enterprise](https://www.conf42.com/DevOps_2023_Travis_Gosselin_compelling_codecreuse_enterprise)

By Travis Gosselin.

- Copied code is cheap at first but costs more with every copy to maintain, while distributed reusable code costs more up front and pays off only when it is reused enough.
- Apply the rule of three before extracting shared code: wait until at least three real production uses exist, and prefer duplication over the wrong abstraction.
- The best candidates for reuse are cross-cutting concerns: structured JSON logging, RFC 7807 error formats, authentication and authorization, serialization rules, secrets access and feature flag keys.
- Avoid catch-all utility libraries; keep shared packages small and task focused, because copying a little code beats pulling in a big library for one function.
- A service chassis references versioned packages instead of copying code into a service template, so best practices reach existing services through updates opened by Dependabot or Renovate.

## Conf42 Cloud Native 2022 (2022-04-28)

### [The Future is Cloud-native and Your Organization Should Be Too](https://www.conf42.com/Cloud_Native_2022_Ciara_Carey_future_is_cloudnative_your_organization)

By Ciara Carey.

- Moving to cloud native is an executive decision with real upfront costs: re-architecting monoliths, new tooling and contracts, retraining staff and inheriting provider outages such as the AWS us-east outage.
- The payoff comes from lower total cost, elastic performance, multi-region availability for distributed teams, faster releases and security accreditations such as ISO 27001 and SOC 2 that are easier to reach on cloud infrastructure.
- Cloud native artifacts are growing fast: on Cloudsmith, new Helm packages rose 271% and new Docker packages 236% from 2020 to 2021.
- Banks reached a tipping point during the pandemic as cloud compliance services matured, regulators opened up, fintechs raised competition and legacy core-system skills became scarce; Capital One closed all its data centers.
- When choosing cloud native tools, look for instant sign-up, good documentation, robust APIs and webhooks for automation, and fast, responsive support.

### [Pushing Code: Don't Forget to Flag Your Canaries?](https://www.conf42.com/Cloud_Native_2022_Hammad_Mushtaq_pushing_code_flag_your_canaries)

By Hammad Mushtaq.

- Reliability matters most where users feel it: track latency, traffic, saturation and errors along key journeys like login, search and add to cart, and set SLOs over a time window rather than single calls.
- Canary releases roll a feature out to subsets of users, for example 25% per sprint, so problems hit fewer customers, feedback arrives early and incidents shrink in scope.
- Wrap each feature in its own flag so a problem in one rollout can be paused while others continue, avoiding risky git reverts and merge wrangling.
- Feature flag events on monitoring dashboards show exactly when a change went live, such as a memory spike right after a flag was enabled, and the flag can be switched off immediately.
- Assign a clear owner for enabling each flag, remove stale flag checks once a feature is fully rolled out, and pick canary users who already use that product area or asked for the feature.

### [Preparing for disaster: going Multi-Region](https://www.conf42.com/Cloud_Native_2022_Ana_Van_Straaten_going_multi_region)

By Ana Van Straaten.

- High availability spreads instances across availability zones in one region and can still lose a whole region, while fault tolerance aims for zero interruption at higher cost and complexity.
- Replicate security across regions first: IAM is global, Secrets Manager can replicate secrets, KMS multi-region keys simplify encryption, and logs belong in an S3 bucket with cross-region replication.
- For multi-region networking on AWS, combine VPC peering or Transit Gateway inter-region peering with Route 53, CloudFront origin failover and Global Accelerator, which can shift traffic weights within seconds.
- Consistency is the hardest part of the CAP theorem across regions; use DynamoDB global tables, ElastiCache for Redis global datastore, or Aurora with cross-region read replicas and write forwarding.
- Deploy both regions from one CI/CD pipeline with per-region variable files in Terraform or CloudFormation, and use EventBridge cross-region routing plus a multi-region operations dashboard.

### [Optimizing operations and container lifecycle management](https://www.conf42.com/Cloud_Native_2022_Rajalakshmi_Srinivasan_operations_container_lifecycle)

By Rajalakshmi Srinivasan.

- Applications evolved from client-server monoliths to microservices and now serverless functions, so outages can originate in any layer from the end user's ISP to the database connection.
- In a VMware survey, organizations running Kubernetes in production grew from 59% in 2020 to 65% in 2021, and 58% reported better resource utilization, yet lack of expertise remains the top challenge.
- Do not containerize everything because others do: scaling cost, deployment complexity, security, compliance and a sense of lost control are real costs to weigh against the benefits.
- Monitor Kubernetes through all three pillars of observability: availability and performance metrics, traces down to the line of code, and centralized, structured logs.
- Automate remediation by tying scripts to thresholds, for example restarting a pod after repeated failed checks or cleaning up processes when node CPU passes 90%.

### [Understanding Cloud Control Plane Compromise Attacks](https://www.conf42.com/Cloud_Native_2022_Josh_Stella_cloud_control_plane_compromise_attacks)

By Josh Stella.

- Breaches blamed on a misconfigured server, like Twitch and Capital One, were really caused by poorly designed identity and access permissions that let attackers move from a foothold to bulk data.
- Control plane compromise attacks use stolen API keys against the cloud provider's APIs, so the exfiltration is invisible to traditional packet-watching network defenses.
- Modern attackers scan public endpoints with automation for any known vulnerability first, then pick a target and do a fast smash-and-grab of storage such as S3 buckets.
- Risk comes from combinations: an internet-facing compute instance holding credentials with S3 list permissions is far more dangerous than either setting on its own.
- Express security as policy as code, check Terraform and CloudFormation templates in the CI/CD pipeline before deploy, and measure risk by the blast radius of the data at stake.

### [Trust by verify - how to provide secure access to your team](https://www.conf42.com/Cloud_Native_2022_Nick_Bergam_trust_by_verify_provide_secure_access)

By Nick Bergam.

- Perimeter security trusts everything already inside the walls, yet Forrester found more than half of surveyed breaches involved insiders, so zero trust verifies every person, bot, service and device on each request.
- Traditional VPNs were never built for continuous remote use, add latency by hauling cloud traffic through corporate networks, lack authentication, authorization and audit, and are blind to content-level attacks.
- Enforce least privilege with SSO, a strong identity provider, MFA and role-based access, and grant elevated rights just in time for a limited period only.
- Replace shared secrets, passwords and key vaults with short-lived certificates tied to strong identities, so stolen credentials expire quickly and lateral movement is limited.
- Route access to servers, databases, Kubernetes and apps through one identity-aware proxy or access plane so even generic root or admin logins are attributed to real users in the audit log.

### [A Developer’s Introduction to Service Mesh](https://www.conf42.com/Cloud_Native_2022_Rosemary_Wang_introduction_service_mesh)

By Rosemary Wang.

- A service mesh is a sidecar proxy such as Envoy next to every service instance plus a control plane that pushes configuration, moving discovery, load balancing, security, traffic management and telemetry out of application code.
- Mesh features help most with heterogeneous stacks: a Consul service splitter can send 50% of traffic to a Java version and 50% to a .NET version through one declarative config.
- Mesh mTLS encrypts traffic between proxies only, not between a proxy and its local app, and Consul intentions compile into Envoy filters that restrict which API paths and methods a service may call.
- In Envoy, the circuit breaker pattern combines connection limits with outlier detection, which ejects an instance after a threshold of errors such as more than three HTTP 500s.
- A mesh does not give telemetry for free: apps still need instrumentation to propagate traces, trace formats like Zipkin must match the proxy tracer, and app metrics should be merged into the proxy's Prometheus endpoint.

### [An Introduction to Service Mesh in Action](https://www.conf42.com/Cloud_Native_2022_Jason_Dudash_service_mesh_in_action)

By Jason Dudash.

- Microservices multiply network calls and expose the fallacies of distributed computing, and bundling libraries like Netflix Eureka and Zuul into every service in every language reduces agility.
- A service mesh moves that work into the platform: Envoy sidecar proxies form the data plane and a control plane pushes policy to all proxies without code changes or redeploys.
- Kiali, Grafana and distributed tracing quickly pinpointed a profile service v2 taking about 20 seconds against 3 to 5 ms for v1, and a virtual service rule shifted all traffic back to v1.
- New versions can be canaried with weighted routing, such as 90% to the known-good version and 10% to v3, and circuit breaking via outlier detection ejects failing pods from the pool.
- Enabling mutual TLS with a peer authentication policy blocks calls from workloads outside the mesh, and request authentication and authorization policies add JWT verification and access rules.

### [Distributed Transactions in Service Mesh](https://www.conf42.com/Cloud_Native_2022_Alparslan_Avci_distributed_transactions_service_mesh)

By Alparslan Avci.

- Microservices with separate databases face the dual write problem: when one service in a purchase fails, updates already made by the others leave stock and user credits inconsistent.
- Two-phase commit gives strong consistency and read-write isolation, but it blocks, needs XA-compatible data sources and makes the coordinator a scalability limit and single point of failure.
- Distributed sagas let each service run its own local transaction and call compensating actions on failure, trading strong consistency for asynchronous, scalable operation with eventual consistency.
- Sagas come in orchestration and choreography flavours, and each service needs its own compensation logic plus handling for failed compensations.
- In Istio, an Envoy Lua filter can read a transaction id from request headers, store it in a Hazelcast cluster and trigger compensations on HTTP 500 responses without redeploying the applications.

### [From Ghost Assets to Infrastructure Drift - Don't Get Spooked](https://www.conf42.com/Cloud_Native_2022_Naor_Paz_ghost_assets_infrastructure_drift)

By Naor Paz.

- A ghost asset is a resource created with Terraform that was deleted manually or via API but still lives in the code and state file, so the next apply may silently recreate it.
- Across more than 100 AWS production accounts, the top five ghost asset types were EC2 instances, IAM policies, SQS queues, CloudWatch metric alarms and security groups.
- A deleted IAM policy can do double damage: production loses needed permissions, and removed explicit deny statements stop acting as guardrails against excessive access.
- Fix a ghost either by reviving it with terraform apply -target on that resource or by removing its resource block from the code in a pull request so it never returns.
- The strongest prevention is locking the console to read-only so only infrastructure as code makes changes, while CloudTrail-based ClickOps detection or driftctl can catch ghosts as they appear.

### [Debugging a container with a sidecar in Kubernetes using Gefyra](https://www.conf42.com/Cloud_Native_2022_Michael_Schilonka_debugging_container_sidecar_kubernetes_gefyra)

By Michael Schilonka.

- Running OAuth2-Proxy as a sidecar in the same pod means every request is authorized before reaching the app, so the backend needs no custom login code and both scale together.
- Code that branches on whether an access token is present hides bugs that only appear in Kubernetes, like a KeyError from reading Email instead of the lowercase email claim in the JWT.
- Gefyra runs a local Docker container inside the context of a Kubernetes namespace over a VPN sidecar, keeping IDE, hot reload, mounted source and debuggers available.
- The Gefyra workflow is up, run with the deployed image and your working tree mounted, bridge to intercept traffic for an existing container, then down to tear it all down.
- Starting the app under debugpy lets VS Code attach remotely, set a breakpoint and inspect the decoded token on live requests routed from the cluster.

### [Introduction to Ansible for Network Engineers](https://www.conf42.com/Cloud_Native_2022_Jason_Belk_ansible_network_engineers)

By Jason Belk.

- Ansible is an agentless, stateless command line tool for runbook-style automation that loads inventory and variables at runtime and can talk to many network devices in parallel.
- Its building blocks are an inventory file in INI or YAML, playbooks made of tasks that call modules (over 750 exist), and an ansible.cfg file for defaults such as the inventory path.
- Jinja2 templates fed by per-device YAML variable files turn repeated configuration such as loopback interfaces into rendered config, and a rerun reports changed=false when the lines are already present.
- Gathered Ansible facts expose hostname, model, OS version, serial number and interfaces as variables that can be rendered into a report file with a template.
- A pre and post check playbook can save show command output before and after a change into timestamped folders and diff them, making change windows faster and verifiable.

### [5 Open Source Cloud Native Security Tools All Devs Should Know About](https://www.conf42.com/Cloud_Native_2022_Aviram_Shmueli_5_open_source_security_tools)

By Aviram Shmueli.

- Rank open source security tools by true positive rate, low false positives, ease of CI integration, community activity, backing company, GitHub stars and a permissive license such as MIT or Apache.
- For dependency scanning, OWASP Dependency-Check was picked over Retire.js and npm audit for its high detection rate and ease of use; it flagged adm-zip with three critical CVEs.
- Gitleaks finds hard-coded passwords, API keys and tokens with regular expressions and entropy checks, and reports the file and line where a secret appears.
- KICS was chosen for infrastructure as code scanning over Checkov and tfsec because of its detection rate and severity ratings, which help DevOps engineers prioritise fixes such as unencrypted EBS volumes.
- OWASP ZAP covers runtime and API scanning in authenticated and unauthenticated modes, Trivy scans container images, and all five scanners can run as parallel GitHub Actions jobs on every push.

### [Open Policy Agent as a Control Engine](https://www.conf42.com/Cloud_Native_2022_David_Melamed_open_policy_agent_control_engine)

By David Melamed.

- Open Policy Agent unifies policy enforcement across API gateways, Kubernetes admission control and CI/CD by letting services offload decisions to policies written in the declarative Rego language.
- OPA evaluates input, data and policy together: a salaries service passes the calling user, OPA maps that user to a role and denies anyone who is not an admin.
- Security tool output in JSON can be gated with Rego, for example failing a pull request when Bandit reports any medium or high severity finding.
- A GitHub Actions workflow can run Bandit, Gitleaks, OWASP Dependency-Check and OWASP ZAP as parallel jobs, upload their reports as artifacts and then evaluate them with Conftest, which runs OPA.
- Keep Rego policies in a central repository so every project shares one language and one decision point, with rules tuned per context such as failing only on AWS access tokens for a noisy secrets scanner.

### [Distributed application level RBAC with OPA](https://www.conf42.com/Cloud_Native_2022_Federico_Maggi_distributed_application_rbac_opa)

By Federico Maggi.

- Role-based access control groups API permissions into job-function roles such as owner, developer and guest, which simplifies auditing and permission updates compared with per-user rules.
- The RBAC design had three requirements: allow or deny a request, filter data before it is fetched from the database, and strip restricted fields from the response body.
- Embedding RBAC code or libraries in every microservice causes duplication across languages and disrupts the code base, while a central service becomes a single point of failure.
- A Go sidecar container next to each service that owns a resource intercepts every request, runs the authorization checks and proxies only allowed calls, with very low added latency.
- The Open Policy Agent Go SDK runs Rego policies in the sidecar, using partial evaluation of unknowns to generate database query filters and list comprehensions to drop fields such as a sales forecast.

### [Inside your cloud databases – the truth about your data security posture](https://www.conf42.com/Cloud_Native_2022_Mor_Manor_inside_cloud_databases_data_security_posture)

By Mor Manor.

- Gartner predicts that through 2025 more than 99% of cloud breaches will stem from preventable customer misconfigurations, so visibility into database posture is the first defense.
- Imperva Snapshot scans an AWS RDS or Aurora database without credentials by restoring its snapshot into an isolated VPC with no internet gateway and resetting the snapshot's master password.
- The tool runs via public CloudFormation templates and three Lambdas, a sandbox, a scanner and a reporter, which assess, classify data, email a PDF report and then delete every resource they created.
- Scans repeatedly found the same trio of mistakes: excessive permissions, unencrypted databases and publicly shared snapshots, often alongside hundreds of known vulnerabilities and millions of sensitive records.
- Correlate misconfigurations with the sensitive data each database holds to prioritize fixes, make shared snapshots private right away, encrypt data, and enable security group event subscriptions.

### [Survival Guide for Java Architect in the Cloud Era](https://www.conf42.com/Cloud_Native_2022_Otavio_Santana_responsible_security_disaster)

By Otavio Santana.

- The goal of moving to the cloud is faster innovation without hurting stability, and each layer from IaaS to PaaS to SaaS trades more cost for less risk and less operational work.
- Cloud native has no agreed definition; a workable one is a set of practices to optimize an application in the cloud through containers, orchestration and automation.
- Treat cloud adoption like a flight plan with a maturity model: start with a small MVP, prepare, go to production, expand, optimize with automation and finally become self-sustaining.
- Infrastructure as code plus GitOps makes changes observable and reversible: upgrading from Java 11 to Java 17 becomes a pull request through CI, and a git revert rolls it back.
- Use managed services when the team lacks deep expertise, keep things simple, and do not adopt microservices just because Netflix or Amazon did, since a monolith is often the right choice.

### [Serverless Security Top 10](https://www.conf42.com/Cloud_Native_2022_Tal_Melamed_serverless_security)

By Tal Melamed.

- Serverless removes the network perimeter, so injection can arrive through any event source, such as S3 files, emails, IoT messages or voice commands, and each function must validate its own input with allowlists.
- The damage of any flaw depends on the function's permissions, and nearly all functions are over-privileged; scope IAM policies to the exact action and resource, such as GetObject on one bucket.
- A demo showed command injection through a malicious file name in an emailed attachment, letting the attacker make the S3 bucket of all submissions public and send phishing emails from the function.
- Delete files from /tmp after each run because warm runtimes are reused between invocations, and encrypt environment variables with KMS or use a secrets manager instead of hard-coding secrets.
- Unthrottled functions risk both denial of service, given the default limit of 1,000 concurrent Lambda executions per account, and denial of wallet, since every invocation is billed.

### [Reimagining Application Networking and Security](https://www.conf42.com/Cloud_Native_2022_Tim_Szigeti_application_networking_security)

By Tim Szigeti.

- Splitting a monolith into microservices creates many new internal connections that must be authenticated, encrypted, observed and load managed, which is the problem a service mesh such as Istio addresses.
- Under immutable infrastructure, a mesh upgrade means standing up a new mesh beside the old one and gradually shifting workloads, and with roughly three-month releases and two supported versions this repeats for every cluster.
- Canary deployments de-risk releases by sending a small share of traffic, such as 10 or 20%, to the new version and raising it as confidence grows, while circuit breakers cut off unhealthy services.
- Agentless container security can enforce policy through Kubernetes admission control with a single pod per cluster instead of agents on every worker node.
- Shift security left by giving developers a curated list of APIs ranked by security posture and enforcing compliance rules at runtime, such as flagging endpoints that still use deprecated TLS versions.

### [PostgreSQL Distributed & Secure Database Ecosystem Building](https://www.conf42.com/Cloud_Native_2022_Trista_Pan_postgresql_distributed_secure_database_ecosystem)

By Trista Pan.

- Apache ShardingSphere turns existing PostgreSQL instances into a distributed database by adding a computing layer that parses SQL and routes it to the right storage node.
- ShardingSphere-Proxy is deployed as a standalone server that speaks the PostgreSQL protocol, while ShardingSphere-JDBC is a lightweight driver embedded in the application.
- Features such as sharding, data encryption and the database gateway are independent plugins that can be combined, for example sharding plus encryption for a secure cluster.
- Data encryption lets a column like a phone number be stored as ciphertext in PostgreSQL while the proxy decrypts it transparently for the application.
- DistSQL, ShardingSphere's own SQL dialect, is used to register storage nodes, create sharding and encryption rules, and inspect the status of cluster nodes.

### [Elastic Compute with Salesforce Functions](https://www.conf42.com/Cloud_Native_2022_Alba_Rivas_elastic_compute_salesforce_functions)

By Alba Rivas.

- Salesforce Functions are short-lived, serverless and elastic executables that run inside the Salesforce trust boundary, so records can be read and written without data leaving Salesforce.
- Functions can be written in JavaScript or Java, alongside Apex and Lightning Web Components, which makes them a good fit for compute-intensive work such as finding the closest schools by latitude and longitude.
- The platform is built on open source pieces: Kubernetes for orchestration, Cloud Native Buildpacks to turn source into containers, and the CloudEvents specification for event data.
- A function receives an event with the payload, a context for querying Salesforce data and a logger, and is invoked from Apex either synchronously or asynchronously with a callback.
- Deploy with the Salesforce CLI by linking a scratch org to a compute environment and running sf deploy functions, which uses changes tracked in git; functions can also run locally for testing.

### [Event Streaming and Processing with Apache Pulsar](https://www.conf42.com/Cloud_Native_2022_Mary_Grygleski_event_streaming_processing_apache_pulsar)

By Mary Grygleski.

- Event-driven messaging lets senders publish without knowing who listens, while message-driven messaging needs sender and receiver to know each other's address in advance.
- Apache Pulsar supports both pub-sub streaming and message queueing in one platform, with exclusive, failover, shared and key-shared subscription modes.
- Pulsar separates compute from storage: stateless brokers serve clients, Apache BookKeeper stores segment-based ledgers, and Apache ZooKeeper keeps cluster metadata, so scaling and rebalancing stay cheap.
- Pulsar Functions provide a lightweight serverless framework for transforming and routing messages inside the cluster, and tiered storage offloads aging data to cold storage.
- Consider Pulsar over Kafka when you need queues and streams together, built-in geo-replication, multi-tenancy with per-team isolation, or long message retention without repartitioning.

### [The Only Thing That Matters In DevOps Is...](https://www.conf42.com/Cloud_Native_2022_Viktor_Farcic_only_thing_that_matters_in_devops)

By Viktor Farcic.

- DevOps is about self-sufficient application teams, and since no developer can master Kubernetes, cloud, CI/CD and security, ops should expose those as consumable services.
- An Internal Developer Platform is a layer on top of existing tools that replaces tickets and emails with self-service forms or manifests for clusters and applications.
- The Kubernetes API is the best candidate for a platform's universal API, with custom resource definitions describing what a cluster or an application means in your company.
- Crossplane composite resource definitions and compositions can reduce hundreds of lines of AWS and Kubernetes config to about 30 lines of YAML, such as a medium-size EKS cluster with three nodes.
- In a GitOps flow, developers push a short manifest to git, Argo CD syncs it to the cluster, and Crossplane expands it into an RDS database, VPC, subnets and deployments.

### [Simpler and more flexible Kubernetes Ingress: Apache APISIX Ingress](https://www.conf42.com/Cloud_Native_2022_Wei_Jin_apache_apisix_ingress)

By Wei Jin.

- Apache APISIX Ingress controller watches Kubernetes resources such as Ingress, Secrets, Endpoints and APISIX CRDs, then syncs the result to the APISIX cluster through its Admin API.
- Every APISIX configuration change takes effect dynamically, so routes and plugins update without reloading the proxy.
- A weighted traffic split can be declared in a single custom resource with a match section for routing rules and a backend section for upstream weights.
- Features like CORS or URI rewriting are added by attaching plugins in the declarative config, with more than 70 official plugins available.
- Because controller and proxy are separate, one APISIX cluster deployed outside Kubernetes can route traffic for multiple clusters and save a forwarding hop.

### [Instant provisioning and hot migration in a multi-cloud environment](https://www.conf42.com/Cloud_Native_2022_Gilbert_Cabillic_instant_provisioning_hot_migration_multicloud_environment)

By Gilbert Cabillic.

- Choose where a workload runs by several criteria: hardware performance, cost, provider-specific managed services, certification requirements such as medical data hosting, latency and carbon footprint.
- Containers suit multi-cloud because components can be reused, patched individually and moved, and a failing component degrades the application instead of taking it down.
- With ScaleDynamics, a resource on AWS, GCP, Azure or OVH is provisioned by picking provider, region and configuration, and the Warp SDK builds a Docker image from source and deploys it with DNS and certificates.
- Hot migration moves a running container to a bigger, smaller or different cloud resource while the platform redirects traffic, so you scale up near 80% CPU and down near 10% to pay only for what is needed.
- Carbon footprint can be estimated per resource from machine type, RAM, CPU, disk, real CPU load and data transferred, making it another criterion for moving a workload to a different region.

### [Terraform, GitOps and Kubernetes: How to manage your infrastructure and applications as code](https://www.conf42.com/Cloud_Native_2022_Jim_Sheldon_terraform_gitops_kubernetes_manage_infrastructure_aac)

By Jim Sheldon.

- The Terraform Kubernetes provider lets teams already comfortable with Terraform manage deployments, StatefulSets and services as code, and the same workflow works for any service with a Terraform provider.
- One tfvars file per environment, promoted from dev to prod with a Drone promotion pipeline, suits a small set of tightly coupled resources where every environment runs continuously.
- One directory per environment allows pull request plans for each environment and lets you tear down dev resources to save money when they are not needed.
- Deleting a YAML manifest gives a plain CD pipeline nothing to run kubectl delete on, but removing a Terraform file simply makes the next apply destroy the resource.
- OpenGitOps defines four principles: declarative, versioned and immutable, pulled automatically, and continuously reconciled; push-based pipelines meet only the first two, which raises whether GitOps needs Argo or Flux.

### [Why should you bother about cluster autoscaling using Karpenter](https://www.conf42.com/Cloud_Native_2022_Raja_Ganesan_cluster_autoscaling_karpenter)

By Raja Ganesan.

- Cluster Autoscaler grows node groups by adding nodes identical to the existing ones and relies on Auto Scaling groups, so a missing instance type or multiple matching groups slows scaling.
- Karpenter is groupless: it watches for unschedulable pods and calls the EC2 Fleet API directly, picking the best-fitting instance type, for example one m5.xlarge instead of several t3.medium nodes.
- Karpenter removes nodes after ttlSecondsAfterEmpty, and setting ttlSecondsUntilExpired gives a simple rolling node upgrade path to the latest AMI.
- When a provisioner allows both Spot and On-Demand capacity, Karpenter prefers Spot and falls back to On-Demand, cutting cost for interruption-tolerant workloads.
- One provisioner suits most clusters; if you use several, for example CPU vs GPU or per team, keep them mutually exclusive, and spread pods across zones with topology spread constraints.

### [Kubernetes drives SD-WAN](https://www.conf42.com/Cloud_Native_2022_Alberto_RodriguezNatal_kubernetes_sd_wan)

By Alberto Rodriguez-Natal.

- SD-WAN builds wide area networks in a software-defined way, connecting branches, clouds and remote workers over any available transport such as internet or MPLS.
- SD-WAN and Kubernetes usually run side by side without knowing about each other, so traffic to a microservices app is treated as one flow instead of per-service flows.
- The open source Cloud Native SD-WAN project uses an operator to harvest labels and annotations from exposed Kubernetes services into a service registry, and a vendor-specific adapter maps them to SD-WAN policies.
- Per-microservice policies let a video conferencing app get low latency and no drops for voice and video while file transfer gets high bandwidth.
- With connectivity providers that expose underlay APIs, Kubernetes replica counts can drive bandwidth auto scaling up and down, which also cuts network cost.

### [Grow Your Company with AWS Container Services](https://www.conf42.com/Cloud_Native_2022_Maish_SaidelKeesing_grow_aws_container_services)

By Maish Saidel-Keesing.

- AWS App Runner takes a source repo or an ECR image to a public HTTPS URL, handling the build pipeline, load balancer and request-based autoscaling for you.
- App Runner fits stateless, long-running web apps and REST APIs that keep state in an external store such as DynamoDB or RDS.
- App Runner autoscaling is set by the number of concurrent requests per container, and new versions roll out blue/green only after health checks pass, so updates cause no downtime.
- App Runner VPC support lets a public front end reach private databases without exposing them to the internet.
- As needs grow, Amazon ECS with AWS Fargate runs tasks and services without managing AMIs or hosts, and Fargate Spot plus savings plans cut costs further.

### [Argo CD and Kubernetes from event based to microservices](https://www.conf42.com/Cloud_Native_2022_Ramesh_Patel_argo_cd_kubernetes_event_based_microservices)

By Ramesh Patel.

- A growing monolithic API on AWS Fargate caused long builds, slow releases and hard onboarding, which pushed the team to split it into microservices using domain-driven design.
- The new setup replaces Fargate with an EKS cluster and deploys microservices with Argo CD following GitOps principles, using Kustomize overlays per environment.
- A two-stage Jenkins pipeline builds the Docker image and then calls the Argo CD CLI with the new image tag, taking a change from commit to running in Kubernetes in about 30 seconds.

### [Go CDK! What this Means for the World of IaC](https://www.conf42.com/Cloud_Native_2022_Roy_Tal_cdk_iac)

By Roy Tal.

- A cloud development kit is any infrastructure as code tool written in a general-purpose language rather than YAML or JSON, and the AWS CDK is AWS's native implementation built on top of CloudFormation.
- With the AWS CDK you define constructs in TypeScript, Python, Go or another language, run cdk synth to produce the template, and cdk deploy to create resources through CloudFormation stacks.
- Multi-region deployments that need StackSets in CloudFormation become plain code reuse in the CDK, and complex dependencies between resources are easier to maintain.
- Existing CloudFormation templates can be imported into a CDK stack, such as an EC2 instance template alongside new S3 and SQS resources, making migration fast for current CloudFormation users.

### [Local Microservice Development with Remote Kubernetes Assist](https://www.conf42.com/Cloud_Native_2022_Zachary_Conger_local_microservice_development_remote_kubernetes_assist)

By Zachary Conger.

- Giving each microservice repo its own Docker Compose file with reserved ports, then merging the dependency files with a start script, lets developers bring up every service they need locally.
- When laptops ran out of memory, Kompose converted the same Compose files into Kubernetes manifests deployed to a per-user namespace, reached through kubectl port-forward.
- Offloading dependency services to Kubernetes while keeping the target service in the local IDE preserved local debugging and profiling and freed laptop resources.
- A growing Bash function library became hard to maintain and depended on many version-sensitive CLI tools, so StackHawk rewrote it as a Kotlin CLI calling cloud APIs directly.
- Writing build tooling as Gradle plugins in Kotlin, the team's own language, made it testable and let it handle chores like creating missing ECR repos and snapshotting dev databases to S3.

### [Tag! You're it!](https://www.conf42.com/Cloud_Native_2022_Tim_Davis_tag)

By Tim Davis.

- A tag is a small piece of metadata attached to a cloud resource that works as a filter; it changes nothing about the deployment but makes resources easy to find and report on.
- Consistent tagging lets finance break down cost by team, application or service, and lets security see what each resource is, what it runs and which network it is connected to.
- Stop the backlog from growing by tagging every new resource from today, after agreeing on a tagging structure first.
- Work through existing resources in baby steps: tag everything with an environment key such as prod, dev or QA first, then add function tags like web server or database.
- Automate tagging with infrastructure as code, for example Terraform default tags for AWS, tools like Terratag or Yor, Pulumi, PowerShell on Azure, or PowerCLI on VMware.

### [Rules of Observability: The Data Edition](https://www.conf42.com/Cloud_Native_2022_Dave_McAllister_observability_data_edition)

By Dave McAllister.

- Monitoring watches for known failures, while observability supplies the metrics, traces and logs needed to investigate unknown failures in complex, ephemeral cloud native systems.
- Use all of your data to avoid blind spots: keeping only 5 of 100 traces gives a 95% chance of missing an outlier, and unsampled data revealed a 29-second request that sampled data hid.
- Aggregation can hide alerts: a 10-second average of 13.9 requests per second never showed the single reading above the alert threshold of 30.
- Operate at the speed and resolution of your app and infrastructure, keep raw data points so views can be rebuilt, and match native collection resolution to chart resolution.
- Watch for clock drift and skew across virtual infrastructure, and use the median rather than the mean for historical baselines in predictive alerting, accepting some false positives and negatives.

### [OpenTelemetry and Epsagon - A Love Story In Three Acts](https://www.conf42.com/Cloud_Native_2022_Yosef_Arbiv_opentelemetry_epsagon)

By Yosef Arbiv.

- Customers refused closed-source tracing SDKs inside their code, so Epsagon open sourced its auto-instrumentation libraries to let users inspect and fix them.
- Decide early which part of a product must stay closed for defensibility, since the instrumentation layer turned out to be the wrong place for it.
- Building an open source community from scratch takes far more energy than joining an existing one such as OpenTelemetry.
- Forking OpenTelemetry libraries let Epsagon ship quickly but created growing tech debt, because keeping forks in sync with a fast-moving community is a constant burden.
- Building on OpenTelemetry as a distribution with extensions, instead of a fork, keeps the standard trace structure and makes agents far easier to maintain.

### [Deep-dive into Open Policy Agent + Conftest + GateKeeper: Kubernetes Policy in Action](https://www.conf42.com/Cloud_Native_2022_Noaa_Barki_open_policy_agent_conftest_gatekeeper_kubernetes_policy_in_action)

By Noaa Barki.

- Real outages came from small Kubernetes misconfigurations: a CronJob with concurrencyPolicy set to Allow spawned thousands of restarting pods, and missing memory limits let containers exhaust node memory.
- Open Policy Agent decouples policy decisions from enforcement: services query it as a library or daemon with JSON input, and policies are written in Rego.
- Conftest runs Rego policies against any structured file, including Kubernetes YAML and Dockerfiles, works as a local test and in CI, and can pull shared policies from a Docker registry.
- Gatekeeper is a validating admission webhook that checks every create, update or delete in the cluster against ConstraintTemplate and Constraint CRDs, blocking manual kubectl apply mistakes.
- With Argo CD pulling from a separate GitOps config repo and policy checks in that repo's CI, Git becomes the single source of truth and drifted manual changes are overwritten.

### [Debugging at Scale in Production - Deep into your Containers with kubectl debug, KoolKits and Continuous Observability](https://www.conf42.com/Cloud_Native_2022_Shai_Almog_debugging_containers_kubectl_debug_koolkits)

By Shai Almog.

- Installing packages into a live production pod with kubectl exec breaks the rule that a pod's state should be described by its manifest; kubectl debug instead attaches an ephemeral container that vanishes with the pod.
- kubectl debug works on crashed pods and bare-bones images, sharing the target container's file system and process namespace while bringing its own image and tools.
- KoolKits provides opinionated Ubuntu-based debug images for Go, JVM, Node and Python with tools like Delve, jmxterm, IPython, vim, htop, network utilities and database clients preinstalled.
- Attaching a classic debugger such as JDWP in production is risky, since a breakpoint can halt the service and opens a security hole, while the needed detail is often missing from logs.
- Developer observability agents let you add logs, non-breaking snapshots, conditional snapshots for one user ID, and line counters or method duration metrics from the IDE, applied to tagged groups of pods.

### [Stop configuring infrastructure, start coding it!](https://www.conf42.com/Cloud_Native_2022_Robert_Hoffmann_configuring_infrastructure_coding)

By Robert Hoffmann.

- A simple load balancer plus auto scaling group plus VPC took over 300 lines of CloudFormation YAML, but under 30 lines of AWS CDK code thanks to built-in defaults.
- The AWS CDK lets you model infrastructure in TypeScript, JavaScript, Python, Java, C# or Go, then synthesizes a CloudFormation template that the CloudFormation service deploys.
- CDK constructs come in three levels: L1 maps one-to-one to CloudFormation resources, L2 adds sane defaults and best practices, and L3 patterns encapsulate whole architectures.
- A single L2 Vpc construct creates public and private subnets, routing and internet connectivity across two availability zones, and helpers like addListener and addTargets make the code read like the architecture.
- CDK is not AWS-only: cdk8s targets Kubernetes and CDK for Terraform writes Terraform in code, and teams can mix CDK with existing CloudFormation or Terraform.

### [Cloud Native Apache Pulsar Development 101 with Python](https://www.conf42.com/Cloud_Native_2022_Tim_Spann_apache_pulsar_development_101_python)

By Tim Spann.

- Apache Pulsar separates cheap stateless brokers from Apache BookKeeper storage, with a pluggable metadata store such as ZooKeeper, RocksDB or etcd, and tiers old data to S3 or HDFS.
- The consumer picks the messaging style through its subscription: exclusive or failover for ordered Kafka-style streaming, shared for work queues, and key-shared for per-key ordering such as CDC per table.
- In Python, defining a schema is just a class with typed fields passed as JSON or Avro schema to the producer, and topics live under tenant and namespace for multi-tenant isolation.
- Pulsar Functions in Java, Python or Go react to topic events like database triggers, can run in Kubernetes with Function Mesh, and power demos like WebSocket-fed sentiment analysis.
- Protocol handlers for MQTT, Kafka and AMQP plus Pulsar SQL on Presto/Trino and continuous Flink SQL let existing clients and query engines use the same topic data without code changes.

### [Taking a step back and leveraging GitOps to wrangle your clusters and projects](https://www.conf42.com/Cloud_Native_2022_JJ_Asghar_leveraging_gitops_wrangle_clusters_projects)

By JJ Asghar.

- CI is now standard, but continuous delivery is less mature; GitOps provides the CD half by applying the normal git workflow to Kubernetes and OpenShift cluster configuration and applications.
- GitOps works best all-in: a simple model where feature and bugfix branches merge into an always-deployable main branch is enough to start.
- GitOps is pull-based: an agent in each cluster polls the git repository for changes, which suits air-gapped clusters pulling from a security-scanned cache and lets changes roll in at a controlled rate.
- The main tools are Flux CD (lightweight and CLI based), Jenkins X (prescriptive, natural for Jenkins users) and Argo CD, which installs with two commands and can stay off the internet behind a port forward.
- With automatic sync and self-heal in Argo CD, a single commit such as a console menu link change propagates to every cluster, keeping a whole fleet consistent and auditable.

### [Terraform Practices - The Good, the Bad and the Ugly](https://www.conf42.com/Cloud_Native_2022_Hila_Fish_terraform_practices)

By Hila Fish.

- Lock Terraform, provider and module versions with constraints that block breaking changes, set default tags such as managed-by at the provider level, and fail pull requests that miss tags.
- Keep state in a remote, secured backend such as S3 with versioning enabled and state locking on every write, since state often holds secrets.
- Prefer official community modules; if you write your own, keep them generic and stateless, give every module variable a default or validation, and keep the live layer free of logic.
- Structure code so states stay small, for example team, project, cloud provider and region as at Wix, because huge states create surprise dependencies in plans; use workspaces carefully, not to isolate staging from production.
- Run Terraform remotely from a saved plan file with a sensible timeout, never Ctrl-C a running apply, and enforce linting and formatting in CI, using Atlantis so the main branch always matches the real environment.

### [Journey from monolith to microservices on AWS](https://www.conf42.com/Cloud_Native_2022_Lerna_Ekmekcioglu_monolith_microservices_aws)

By Lerna Ekmekcioglu.

- Refactor a monolith iteratively and only where it brings business value, such as faster delivery or independent scaling, never as a big bang rewrite.
- The strangler fig pattern puts a reverse proxy in front of the monolith so routes can move to new microservices one at a time while the existing REST service contract stays intact.
- AWS Migration Hub Refactor Spaces creates the API Gateway, VPC link, Network Load Balancer and Transit Gateway for you, so teams focus on the new services instead of plumbing.
- A good first extraction is a critical, spiky function like the shopping cart, rebuilt on Lambda and DynamoDB and routed by URI path plus HTTP verb.
- Put each microservice in its own AWS account to shrink the blast radius, separate security and data profiles, and give every workload its own resource quotas.

### [The Power of Freedom & Flexibility: 4 Keys To Going Cloud Agnostic](https://www.conf42.com/Cloud_Native_2022_Handoyo_Sutanto_freedom_flexibility_going_cloud_agnostic)

By Handoyo Sutanto.

- Key one: pick technologies you control and avoid vendor-only services such as proprietary databases; start with your own distributed open source database that can span clouds.
- Key two: hide cloud-specific services behind abstraction libraries, such as ORMs like Prisma, SQLAlchemy or Entity Framework, and one interface over Google Pub/Sub, AWS SQS and Redis.
- Key three: design distributed, replaceable microservices and keep asking whether the same code or API could run on another cloud before it goes to production.
- Key four: keep a migration plan to a target cloud and rehearse it about once a month, building on Kubernetes, MongoDB and MinIO for portable compute, data and storage.
- Multi-cloud needs zero trust security with HTTPS everywhere via cert-manager and Let's Encrypt, cloud-neutral monitoring like Prometheus and Grafana, and budgeting for extra complexity, upfront cost and data transfer.

### [History of Software Engineering & how it applies to Infrastructure](https://www.conf42.com/Cloud_Native_2022_Adarsh_Shah_history_application_development_infrastructure)

By Adarsh Shah.

- Infrastructure lagged behind application code but now follows the same path: version control, deployment pipelines and microservices all have direct equivalents in Infrastructure as Code.
- An IaC pipeline should run static analysis and unit tests, then provision temporary environments for compliance, integration, security and smoke tests before deploying to production.
- Splitting one monolithic Terraform state into loosely coupled components such as networking, Kubernetes cluster, database and add-ons makes changes faster and easier to maintain.
- Hand-rolled pipelines that order many IaC components are not declarative or idempotent and need custom logic for dependencies, teardown and failures, which gets costly at scale.
- Environment as Code declares a whole environment with component dependencies and uses a Kubernetes-style control plane for drift detection and reconciliation, with a plan approval step before destructive changes.

### [How Geo-Distributed Apps Use Global Cloud Infra for Speed and Compliance](https://www.conf42.com/Cloud_Native_2022_Denis_Magda_geodistributed_apps_global_cloud_infra_speed_compliance)

By Denis Magda.

- Cross-region latency varies widely: from Oregon on Google Cloud a round trip is about 60 ms to North Virginia, 130 ms to London, 90 ms to Tokyo and 220 ms to Mumbai, while zones within a region are under 5 ms apart.
- Single-zone applications fail with their zone, struggle to meet data residency rules such as GDPR when expanding, and give distant users poor latency; multi-zone survives zone outages, multi-region survives region outages.
- For mission-critical messaging and profile data, one geo-partitioned YugabyteDB cluster can pin rows to regional node groups by a country column, keeping European data in Europe with low local latency.
- Use a primary cluster with read replicas for read-heavy, write-light services like reminders, and standalone regional clusters with asynchronous replication where a few seconds of staleness is fine, such as user status.
- Co-locate microservice instances with local database nodes and front them with a global cloud load balancer whose anycast IP routes users to the nearest healthy region and fails over automatically.

### [What happens when DynamoDB explodes? A practical guide for developers](https://www.conf42.com/Cloud_Native_2022_Erez_Berkner_dynamodb_explodes_guide)

By Erez Berkner.

- Managed services such as DynamoDB, S3, EventBridge, Stripe or Twilio give no agent or server access, so troubleshooting them depends on distributed tracing that connects them to the rest of the application.
- Tracing upstream from a failure shows whether a customer-facing, business-critical API is affected, which decides whether a 2:32 AM page needs action now or can wait.
- Logging inputs, outputs and exceptions to CloudWatch works for dev and early production, but at millions of invocations logs can no longer be correlated by timestamp.
- OpenTelemetry with Jaeger or Zipkin gives a vendor-neutral, cross-cloud tracing base, but correlation IDs still have to be carried manually across managed services like DynamoDB, S3, EventBridge and Kinesis.
- Aim for a virtual stack trace: for each service on the request path see the triggering event, environment variables, logs and exceptions, which in the demo revealed an empty id already missing upstream in EventBridge.

### [Cheap or Fast? How we got both by leveraging ML to automatically tune K8s apps](https://www.conf42.com/Cloud_Native_2022_Giovanni_Paolo_Gibilisco_ml_automatically_tune_k8s_apps)

By Giovanni Paolo Gibilisco.

- Kubernetes resource requests are never overcommitted and drive cluster capacity, so inflated requests can fill a cluster that shows only 10% CPU utilization.
- Hitting a CPU limit throttles a container while hitting a memory limit kills it, and lab tests showed CPU throttling starting at as little as 30% of the limit.
- The Vertical Pod Autoscaler sizes pods on resource usage alone; in one test it halved CPU requests and the service latency broke its SLO.
- Autoscaling thresholds are relative to requests, so a JVM max heap above the memory request kept a KEDA-scaled service from ever scaling down and inflated the cloud bill.
- ML-driven tuning of nine Kubernetes and JVM parameters together found a configuration in about 19 hours that roughly halved cost, using larger pods, a max heap inside the memory request and no latency spikes.

### [It's all about the Data](https://www.conf42.com/Cloud_Native_2022_Michael_Cade_all_about_the_data)

By Michael Cade.

- High availability and fault tolerance in Kubernetes or the cloud do not protect against accidental deletion, ransomware or malicious activity, so backup and disaster recovery remain your job.
- Protect the whole application, not just a persistent volume: services, deployments, config maps, secrets, ingress and the database together, so it can be restored consistently as one unit.
- CSI drivers and volume snapshot classes give fast, efficient recovery points, but snapshots should also be exported to separate object storage such as S3.
- Kasten K10 restore policies can move a whole app between clusters, for example from GKE to EKS, transforming storage classes and load balancers along the way for migration, DR or cloning.
- Data services outside the cluster, such as an Amazon RDS Postgres database reached via config maps and secrets, can be protected with the same app-centric backup policy.

### [Migrating to Multi Cluster Managed Kafka with 0 Downtime](https://www.conf42.com/Cloud_Native_2022_Natan_Silnitsky_migrating_multi_cluster_managed_kafka_0_downtime)

By Natan Silnitsky.

- Wix split overloaded single Kafka clusters per data center into multiple Confluent Cloud clusters grouped by SLA to shrink the blast radius, with developers choosing a logical cluster name in the Greyhound client.
- Migrating with live traffic instead of draining a data center worked because a replicator service copied messages and saved offset mappings, so consumers resumed on Confluent Cloud with no loss or duplicates.
- Automate the migration script to check state itself and stop and alert on anything unexpected rather than auto-heal, with a one-step rollback always ready.
- Rehearse first on test topics fed with relayed real production traffic, and build a dedicated migration dashboard that shows success at a single glance.
- A Kafka bug in some versions resets every topic's log config to defaults when a dynamic broker setting is changed twice; Wix sharded the replicator into more consumer groups instead of tuning config again.

### [Stop mocking - develop frontends with real K8s setups](https://www.conf42.com/Cloud_Native_2022_Robert_Stein_develop_frontends_k8s)

By Robert Stein.

- Mock APIs are quick to set up but drift out of sync with the real code, carry hidden maintenance cost, and often lack a clear owner among frontend, backend and QA teams.
- A good mock needs more than a static JSON response: CORS, timing, SSL certificates and differences like S3 versus local volume storage make a mocked environment behave unlike production.
- Aim for environment parity, where development, integration and production share not only the container runtime but also the orchestration and the surrounding services.
- Reuse the Kubernetes manifests and Helm charts DevOps already wrote to run a local replica of production on k3d or minikube, with only the secrets differing.
- Federating backend GraphQL APIs through Apollo lets frontend developers query across services in one request against the real cluster while running the webpack dev server locally.

## Conf42 Chaos Engineering 2022 (2022-03-10)

### [Self Healing Systems](https://www.conf42.com/Chaos_Engineering_2022_Nick_Hodges_self_healing_systems)

By Nick Hodges.

- A self-healing system detects that it is not working and returns itself to a known good state without outside help, for example by turning off a feature flag or rolling back a release.
- Self-healing needs three things: an application that is always up, monitoring that sees the problem, and a restoration mechanism that can repair or roll back.
- Treat servers as cattle, not pets, deploy without downtime through blue-green deployments, scale on hardware demand, and pre-provision for known peaks such as every Monday morning at 9:00.
- Error tracking works like a circuit breaker: grouping errors by fingerprint separates critical errors from noise so a webhook can trigger an automatic rollback or feature flag change.
- Automating the response to trusted critical errors spares engineers a 2 a.m. phone call, since someone can investigate in the morning after the system has already recovered.

### [Glitches in the Matrix, or Taming Agent Chaos](https://www.conf42.com/Chaos_Engineering_2022_Zach_Wasserman_glitches_in_the_matrix__or_taming_agent_chaos)

By Zach Wasserman.

- Rank risks before engineering for resilience: for an agent on hundreds of thousands of hosts, production availability comes first, then data integrity, then cost, since a small per-host increase multiplies across the fleet.
- The osquery watchdog watches the worker's CPU and memory and blocks an offending query for 24 hours, with cgroups on Linux as a final backstop that protects production workloads.
- Agents buffer data locally and clear it only after the Fleet server acknowledges receipt, a back pressure approach that protects data integrity because servers are vastly outnumbered by clients.
- Push self-hosted users toward a reference architecture defined in infrastructure as code, down to MySQL versions and task memory, because varied MySQL, MariaDB, Aurora and Redis setups multiply edge cases.
- Track experiments run per week and build custom load tools, such as Go simulations of tens of thousands of osquery agents on one VM, then capture profiles in one go with fleetctl debug archive.

### [Continuous Reliability. How?](https://www.conf42.com/Chaos_Engineering_2022_Ana_Margarita_Medina_continuous_reliability)

By Ana Margarita Medina.

- Continuous reliability rests on three SRE pillars: automation, standardization, and experimentation such as chaos engineering, feature flags and canary deployments.
- An SLI measures something like request latency, an SLO sets a target such as 95% of requests under 500 ms over a rolling month, and an SLA adds consequences if it is missed.
- Keptn, a CNCF sandbox project, turns SLOs defined in YAML into quality gates that block promotion from development to staging to production when a release breaches them.
- In the demo, version two of the carts service was stopped in staging because its 95th percentile response time hit 1052 ms, while a fixed version three passed every gate.
- Add chaos experiments to the pipeline in every stage or as a final gate before production, often alongside load testing, and let SLO results decide whether to ship.

### [Chaos engineering at Microsoft with Azure Chaos Studio](https://www.conf42.com/Chaos_Engineering_2022_John_EngelKemnetz_azure_chaos_studio)

By John Engel-Kemnetz.

- Resilience is a shared responsibility: a perfectly available cloud provider cannot save an app built without resilience practices, and a well-built app still suffers if the platform fails.
- Run chaos experiments with the scientific method: define steady state with an SLI and SLO, state a hypothesis, inject a failure, and repeat the cycle as platform upgrades change the system.
- Build experiments around failure scenarios such as an availability zone down, a region failure, or a DNS or Azure Active Directory outage, rather than around individual faults.
- Chaos Studio found real issues at Microsoft, such as a misconfigured autoscale rule in the Azure Key Vault team that stopped a virtual machine scale set from scaling under stress in pre-production.
- Mature observability, backups, troubleshooting guides and mitigations first, then pick experiments by putting a monetary cost on past outages and targeting high blast radius or high frequency ones.

### [Defining Steady States and Developing Hypotheses for Security Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2022_Sakshyam_Shah_steady_states_developing_hypotheses)

By Sakshyam Shah.

- Security controls are hard to measure like throughput, since a WAF cannot be called 90% secure, so existing benchmarks and frameworks are the practical way to define a steady state and hypotheses.
- CIS benchmarks, cloud provider best practices and compliance controls such as PCI DSS give testable assumptions, for example checking whether a new app without MFA for admin access gets detected.
- MITRE ATT&CK tactics become experiments: switch authentication from SAML to OAuth while the log server is down for 20 minutes, then check with the SOC whether the change was still alerted.
- Security chaos testing fills a gap left by vulnerability scans and pen tests, for example asking whether a crashed just-in-time access system falls back to a weaker process that bypasses policy.
- Security chaos experiments work best late in the security maturity model, once basic hardening and benchmarks exist, because they validate known controls rather than replace them.

### [Chaos engineering for serverless with AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2022_Gunnar_Grosch_serverless_aws_fault_injection_simulator)

By Gunnar Grosch.

- Common serverless weaknesses to probe are error handling and dead letter queues, Lambda timeout values under latency, event and message queuing, and fallbacks when a third party is down.
- Without access to the environment, serverless fault injection relies on configuration manipulation such as throttling or IAM denials, network manipulation, and code manipulation.
- AWS Fault Injection Simulator can run an SSM Automation document that sets a Lambda function's reserved concurrency to zero, then rolls it back automatically when the experiment ends.
- The failure-lambda npm package wraps a Node.js Lambda handler and, driven by a Parameter Store setting, injects latency, error status codes on a chosen share of calls, exceptions, disk faults or denied URLs.
- Attach a CloudWatch alarm as a stop condition so FIS halts the experiment and restores the original configuration the moment the alarm fires.

### [Confidence in Chaos - How properly applied observability practices can take the ‘chaos’ out of chaos testing](https://www.conf42.com/Chaos_Engineering_2022_Narmatha_Bala_observability_confidence_observability_practices)

By Narmatha Bala.

- Define normal through three views together, service health, resource health such as CPU, memory and disk IO, and business KPIs such as logins per second, and give each stakeholder like the SRE team its own dashboard.
- Watch the four golden signals during chaos tests, for example how raising traffic from 200 to 500 requests per second moves latency, timeout errors and saturation.
- An actionable failure keeps time to recovery short, so logs must carry context and be correlated across components instead of being isolated atomic entries.
- SLAs set the promise, SLOs set what the team must hit, and a 99.99% SLA leaves an error budget of about 52 minutes a year that tells you when chaos testing is safe to run.
- Use chaos tests to find missing alarms, alerts that track symptoms instead of causes, thresholds so low they cause alert fatigue, and alerts routed to the wrong team.

### [Maintaining Reliable systems: How to minimize Incident's impact?](https://www.conf42.com/Chaos_Engineering_2022_Ayelet_Sachto_reliable_systems_minimize_incidents_impact)

By Ayelet Sachto.

- Incident impact is the sum of time to detect, time to repair and time between failures, so reduce detection and mitigation time and increase the gap between incidents.
- Google found that once a human is involved an outage lasts at least 20 to 30 minutes, which makes automation and self-healing systems a strong strategy.
- Cut time to detect by aligning SLIs with user expectations, tying alerts to SLOs, and paging only on actionable issues, sending the rest to tickets or dashboards.
- Time to repair ends at mitigation, such as shifting traffic to another region, and shrinks with on-call training, Wheel of Misfortune drills, simple playbooks and a clear incident command structure.
- Lengthen time between failures with canary and progressive rollouts, automatic rollbacks, redundancy, chaos engineering, and blameless postmortems mined for patterns.

### [Optimizing incident response thanks to Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2022_Paul_Marsicovetere_optimizing_incident_response)

By Paul Marsicovetere.

- Unit and integration tests show how code is supposed to respond, while chaos experiments show how an application actually responds to failures such as a lost file share or deleted tables.
- A first experiment can be small: in a non-production Kubernetes cluster, terminate child pods, the parent orchestrator pod and the underlying node during scheduled jobs and record what happens.
- The experiment surfaced drift between the client-facing log page and the actual pod logs, plus small bugs and failure modes that later became fixes and feature requests.
- Write down every command and outcome from a chaos experiment: weeks later the document held the safe command to delete a failed parent pod without killing running child pods, cutting MTTR in a real incident.
- Treat non-production as a place to inject failures safely, then move experiments into production once confidence has been built.

### [Disaster Recovery preparedness using Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2022_Kyle_Shelton_disaster_recovery_preparedness)

By Kyle Shelton.

- High availability removes single points of failure, while disaster recovery is the practiced set of plans that restores workloads; backups alone are not a disaster recovery plan.
- Pick a disaster recovery strategy from your RTO and RPO: backup and restore for hours, pilot light for minutes, warm standby with a reduced always-on fleet, or active-active across regions for seconds.
- Start chaos experiments small, such as stopping instances, and only then move to availability zone and regional failures, always with a rollback plan and away from customers.
- Measure how long detection, notification and auto recovery take; an auto recovery of 20 minutes against a 10 minute recovery objective sends the design back to the drawing board.
- Run recurring fault injection experiments in the later stages of the CI/CD pipeline, with the pipeline, infrastructure and experiment templates versioned together in one repository.

### [What's Really Going on Inside Your Node_Modules Folder](https://www.conf42.com/Chaos_Engineering_2022_Feross_Aboukhadijeh_your_node_modules_folder)

By Feross Aboukhadijeh.

- In October 2021 the hijacked UAParser.js package, with about 7 million weekly downloads, shipped versions whose preinstall script dropped a Monero miner and a Windows password stealer.
- Installing an average npm package implicitly trusts 79 third-party packages and 39 maintainers, and malicious packages stay available for an average of 209 days before being reported.
- Scanning only for known vulnerabilities is not enough, because malware is planted on purpose and must be caught before install, while CVEs can take weeks or months to appear.
- The main attack vectors are typosquatting, dependency confusion with internal package names, and hijacked maintainer accounts; common tactics are install scripts, env var exfiltration over HTTP or DNS, and obfuscation.
- Balance update speed against supply chain risk, and use automated static analysis on every dependency change in pull requests so humans only audit the most suspicious packages.

### [Purple Teaming with OWASP PurpleTeam](https://www.conf42.com/Chaos_Engineering_2022_Kim_Carter_owasp_purpleteam)

By Kim Carter.

- A late two-week red team engagement on a six-month project costs about $40,000, and fixing only its five critical bugs costs about $24,000 because each bug now costs 15 times more than when it was introduced.
- OWASP PurpleTeam runs security regression tests against web apps and APIs from the build pipeline, so defects are found close to when they are written instead of weeks later.
- Test runs are configured with a job file rather than written tests, with test sessions per user role and routes, and the CLI can run headless in pipelines or with a terminal UI.
- Alert thresholds in the job file decide when a test session fails, which lets brownfield projects with existing defects still pass while catching new ones.
- The backend orchestrator spins up ZAP and Selenium containers per test session plus a TLS tester, then returns HTML, Markdown, CSV and JSON reports that show how to reproduce and fix each defect.

### [Defeating Ransomware Attacks with Security Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2022_Kennedy_Torkura_defeating_ransomware_attacks)

By Kennedy Torkura.

- Ransomware is the last step of a long chain such as RDP brute force, reconnaissance, disabling security controls, lateral movement, credential theft and backdoors, so each step is a chance to detect it.
- The cloud is not immune to ransomware: under the shared responsibility model customers secure their own S3 buckets and identities, and misconfigurations give attackers the access they need.
- Defend in layers with training and awareness, preventive controls such as IAM and firewalls, detective controls such as SIEM, and recovery controls such as backups and incident response.
- Turn a ransomware scenario into a security chaos experiment, such as a rogue user reaching an EKS pod and an S3 bucket, and check whether AWS Config, GuardDuty, Security Hub and Access Analyzer raise alerts at each step.
- Verify that backups are accessible and uncorrupted and that runbooks match the current, constantly changing cloud infrastructure, using security GameDays that include the incident response team.

### [Multi Region Terraform Deployments with Terraform Built CI/CD on AWS](https://www.conf42.com/Chaos_Engineering_2022_Lerna_Ekmekcioglu_Jack_Iu_multi_region_terraform_deployments_with_terraform_b)

By Lerna Ekmekcioglu & Jack Iu.

- A git tag convention of environment, deployment scope, team and version, such as dev, eu-central-1, research and a version number, tells the pipeline which account, region and resources to deploy.
- The pipeline lints Terraform with TFLint first, then runs a Checkov security scan that stops changes such as a public S3 bucket or an open security group before they reach any account.
- Terraform plan output goes to a manual approval step for a DevOps lead before terraform apply makes changes in the target workload account.
- Applying cell architecture, like ship bulkheads, means separate accounts per business unit and environment, a pipeline per environment and per region, and a separate Terraform state file per account and region.
- Make the pipeline the only authority for deployments by giving it IAM roles in target accounts while denying engineers direct changes, which keeps every region consistent.

### [Chaos Engineering alongside Litmus and Jenkins](https://www.conf42.com/Chaos_Engineering_2022_Akram_Riahi_chaos_engineering_alongside_litmus_and_jenkins)

By Akram Riahi.

- QA tests only check known behavior, so developers should be able to inject chaos into their pipeline on every push or pull request to surface the unknowns before production.
- A Litmus chaos workflow chains experiments in parallel or in sequence, for example CPU hog and memory hog together followed by network latency, and can be built in Chaos Center and exported as YAML.
- The Jenkins pipeline builds and pushes a dev image, runs QA tests, updates the deployment, applies the chaos workflow, and only tags and promotes the image to production if the experiment passes.
- Each run cleans up the workflow and ChaosResult resources and posts the verdict and resilience score to Slack, so teams know when chaos starts and how it ended.
- Communication before injecting chaos, solid alerting and monitoring with Prometheus and Grafana, and steady automation are prerequisites for chaos engineering in CI.

### [When Gremlins Play with Cockroaches: A Chaos Experiment](https://www.conf42.com/Chaos_Engineering_2022_Rain_Leander_when_gremlins_play_with_cockroaches_a_chaos_experiment)

By Rain Leander.

- People come to chaos engineering either out of curiosity about the tools or after a catastrophic production event, and the curious path allows slower, messier learning.
- CockroachDB Serverless hides sharding, scaling and replication, but that also means there is no administrator access to install the Gremlin agent and its team keys, so a self-hosted CockroachDB was needed.
- Running CockroachDB and Gremlin in separate Docker containers on a Mac made it hard to get them to see each other, and one CockroachDB node kept failing until the setup moved to minikube.
- When the plan does not work, change the plan, not the goal: the experiment moved from Serverless to Docker to minikube to AWS instead of being dropped.
- Next steps include trying other chaos tools such as Chaos Toolkit, Jepsen and Litmus, and hosting a simple app on a familiar platform to test it.

### [Chaos Experiments under the lens of AIOps](https://www.conf42.com/Chaos_Engineering_2022_Michele_Dodic_chaos_experiments_under_the_lens_of_aiops)

By Michele Dodic.

- AIOps applies machine learning to logs, metrics and traces to detect anomalies, find root causes and cut alert noise, shifting operations from reacting to failures to preventing them.
- Observability is where AIOps and chaos engineering meet: the same telemetry that defines the steady state lets the AIOps model notice an experiment's impact.
- The demo injected 4000 ms of network latency into the cart service of the Online Boutique with LitmusChaos, under Locust load, and Splunk Observability raised a critical alert for latency more than three deviations above the norm.
- Alert conditions can use sudden change or historical anomaly detection, and attaching a runbook to the alert lets the platform take remediation actions such as resetting a failing node.
- Enable cleanup in LitmusChaos so the environment is restored after an experiment, and start with simple experiments before scaling up.

### [Chaos Engineering: At the age of AI and ML](https://www.conf42.com/Chaos_Engineering_2022_Soumen_Chatterjee_Nathalie_Rauschmayr_at_the_age_of_ai_and_ml)

By Soumen Chatterjee & Nathalie Rauschmayr.

- ML systems are stochastic rather than deterministic, so chaos engineering for them has no fixed steady state and verification means inspecting performance metrics and plots, not pass or fail tests.
- A projected gradient descent attack adds noise invisible to the eye that makes a model misread a starfish image, or a German 80 km/h speed limit sign as a stop sign.
- t-SNE embeddings show adversarial and normal samples look identical in the input and early layers, but separate clearly in the penultimate layer of a ResNet-18.
- Adversarial inputs can be detected with a two-sample maximum mean discrepancy test comparing deep layer activations captured during validation with those captured during inference.
- SageMaker Debugger captures layer tensors at training and inference, and a custom SageMaker Model Monitor job runs the MMD test hourly and publishes a detection rate to CloudWatch to reveal when an attacker was active.

### [The Road to Reliability](https://www.conf42.com/Chaos_Engineering_2022_Julie_Gunderson_the_road_to_reliability)

By Julie Gunderson.

- Accelerate measures tempo with deployment frequency and change lead time, and stability with mean time to recover and change failure rate; chaos engineering and GameDays improve both.
- Pick a key performance metric tied to customer success, such as orders per minute, and halt a chaos experiment immediately if it moves.
- Black-holing the balance reader in the Bank of Anthos demo showed a single pod, no failover and an engineer-facing error, while scaling the transaction history service to two replicas let a 50% black hole fail over invisibly.
- Run GameDays of 30 to 60 minutes with two or more teams, two or three planned use cases, assigned roles such as commander and scribe, and documented results shared widely.
- Codify chaos experiments under version control and add them to the CI/CD pipeline as production readiness checks, for example before a multi-cloud move.

### [Distributed Transactions in Service Mesh](https://www.conf42.com/Chaos_Engineering_2022_Alparslan_Avci_distributed_transactions_in_service_mesh)

By Alparslan Avci.

- In microservices each service owns its database, so a purchase that touches user, product and banking services faces the dual write problem: a failed banking call left stock and credits wrongly deducted.
- Two-phase commit gives strong consistency and read-write isolation but is blocking, needs XA-compatible data sources, and makes the coordinator a scalability bottleneck and single point of failure.
- Distributed sagas let each service run its own local transaction and call compensating actions that semantically undo work on failure, trading strong consistency for scalability.
- Sagas come in orchestration and choreography styles, and require writing separate compensation logic and handling failures of the compensations themselves.
- With Istio, a Lua Envoy filter records each transaction ID in a Hazelcast cluster and, on an HTTP 500 response, calls the compensation endpoints of the other services without redeploying them.

### [Application for Blockchain in Crowdsourcing Data](https://www.conf42.com/Chaos_Engineering_2022_Ignas_Galvelis_application_for_blockchain_in_crowdsourcing_data)

By Ignas Galvelis.

- Crowdsourcing lets a small organization scale data collection and analysis far beyond its own resources, as long as contributors are given a real incentive to take part.
- Blockchain suits crowdsourcing because it rewards contributors with tokens and records the order of submissions, so the first person to provide a piece of data can be proven and paid.
- Blockchains are poor at storing large amounts of data or changing it, so most projects pair them with storage chains such as Filecoin or with centralized systems.
- The blockchain trilemma means a chain can only pick two of decentralized, scalable and secure, which explains the trade-offs between Ethereum, Binance Smart Chain, Solana and Cardano.
- Chainlink oracles let smart contracts pull data from the offline or centralized world, such as a database query or a price from a web API.

### [Learnings from Chaos experiments](https://www.conf42.com/Chaos_Engineering_2022_Vishnu_Vardhan_Chikoti_utilising_results_from_chaos_experiments)

By Vishnu Vardhan Chikoti.

- Choosing a chaos tool for a whole organization means handling different runtimes, architectures and application maturity, plus infrastructure, security, change and incident policies.
- Pick the tool by ecosystem: Chaos Monkey for Spring Boot for Java services, ChaosBlade for JVM faults, Pumba for Docker, Chaos Mesh or Litmus for Kubernetes, Monarch for Cloud Foundry and Mangle for VMware.
- Common weaknesses found are failed database reconnects, poor timeout handling, crashes, broken master election or split brain, autoscaling and HA that do not kick in, and UIs that leave users unsure if a transaction went through.
- Also verify the supporting chain: errors are logged, monitors exist, alerts reach the right channel, errors count against the error budget, and auto recovery actually brings the instance back.
- Inject one failure at a time, prioritize fixes by the impact the weakness would have at full scale, and share results across the organization since the same patterns repeat elsewhere.

### [Learning to overcome the choice paradox](https://www.conf42.com/Chaos_Engineering_2022_Fabricio_Buzeto_learning_to_overcome_the_choice_paradox)

By Fabricio Buzeto.

- Every engineering decision opens more choices, such as payment gateway, then messaging system like Kafka or SQS, then language, so more options often bring analysis paralysis rather than freedom.
- Constraints help people decide and create, as Twitter's original 140-character limit showed, while buyer's remorse and fear of missing out drive overthinking.
- Help your brain feel safe by storing information outside it, writing notes you will understand later, reviewing them regularly, and deliberately delaying decisions.
- Delay small coding decisions without breaking flow: give a variable an obviously temporary name, finish the feature, then rename it, or isolate legacy code and refactor once the pattern is clear.
- For big choices, break the problem into chunks, ask people with similar experience, and score options against weighted criteria in an AHP-style matrix, where defining the criteria models the problem.

### [How to Win Friends and Influence People with API First](https://www.conf42.com/Chaos_Engineering_2022_Arlemi_Turpault_how_to_win_friends_and_influence_people_with_api_first)

By Arlemi Turpault.

- Code first, where an API is added on top of finished backend logic, creates bottlenecks and late rework, as Etsy found when it had to rebuild website code as APIs for its iOS and Android apps.
- Teams that call themselves fully API first mostly define it as designing the API and its schemas before any development begins.
- From one API definition in a format like OpenAPI you can generate documentation, tests, mock servers and even server code, so frontend, test and docs work can run in parallel.
- Point the frontend at a mock server generated from the definition while the backend is built, then swap the URL to the real service once it is ready.
- Consumer-driven contract testing runs consumers' tests against the provider's API definition in the provider's pipeline, stopping a deployment that would break a client.

## Conf42 Cloud Native 2021 (2021-04-29)

### [How we used Open-Source tools to create Puerta, a gating service for Flagger](https://www.conf42.com/Cloud_Native_2021_Or_Elimelech_Eldad_Rudich_open_source_gating_service_flagger)

By Or Elimelech & Eldad Rudich.

- A fully automated path from merge to production can combine GitHub, CircleCI, FluxCD watching the container registry, and Flagger running canary deployments on staging and then production.
- During rollout, Flagger queries Prometheus for success rate and latency tuned to each service's SLOs, and rolls traffic back to the primary when the canary drifts.
- Puerta uses Flagger's confirm-rollout webhook to hold releases until working hours and queue weekend changes, so nobody gets paged by a midnight merge.
- A pre-rollout webhook runs end-to-end UI and API tests with Playwright and generated gRPC clients against each canary before it gets any traffic, failing the canary on errors.
- Verbose deployment events go to a central channel for audit and incident correlation, while each developer gets a direct message about where their own commit stands.

### [Using OpenTelemetry in a polyglot environment](https://www.conf42.com/Cloud_Native_2021_Michael_Sickles_telemetry_polyglot_environment)

By Michael Sickles.

- OpenTelemetry, the merger of OpenCensus and OpenTracing, lets you instrument once and send data to one or several vendors, avoiding lock-in to proprietary agents.
- Existing OpenCensus instrumentation maps closely to OpenTelemetry, for example putAttribute becomes setAttribute and addAnnotation becomes addEvent.
- Each language differs: Go uses library wrappers such as the Gorilla mux and gRPC middleware, Java hooks into the JVM with an agent, Node.js loads a tracing file at startup, and .NET configures tracing in its startup file.
- Trace context only propagated across the Google microservices demo once gRPC instrumentation was added on every service, and Go, Node.js, .NET and Python needed explicit SSL credentials for secure OTLP endpoints.
- Auto-instrumentation gets you started, but manual span attributes such as session ID, email or zip code, plus baggage to propagate them downstream, are what let you ask real questions.

### [Locking Down the Security of IAM](https://www.conf42.com/Cloud_Native_2021_Josh_Stella_security_iam)

By Josh Stella.

- Most cloud breaches come from misconfigured cloud resources rather than servers or apps, and automated scanners probe newly deployed resources within minutes, not hours.
- Think of IAM as a network: principals perform actions on resources, every request is denied by default, and each allow pokes a hole through those walls of denial.
- Avoid wildcard actions such as all EC2 write actions in policies, because actions AWS adds later are inherited silently and can include dangerous ones like changing an instance's IAM profile.
- Grant permissions through roles such as a developer role instead of inline user policies, and keep the number of custom policies small enough to track.
- Attribute-based access control with tags scales better than listing resources, but write access to tags then becomes part of the security boundary, and S3 bucket policies tied to VPC endpoints add another layer of denial.

### [Chaos Engineering for Cloud Native](https://www.conf42.com/Cloud_Native_2021_Uma_Mukkara_reliability_cloud_native_systems)

By Uma Mukkara.

- Reliability in cloud native means more than no outages: SLOs such as latency must hold during traffic peaks and during frequent production upgrades.
- Cloud native raises the stakes because applications split into many microservices that change weekly instead of every quarter, so reliability has to be verified continuously.
- Start chaos engineering in staging with simple experiments for about a quarter, move to pre-production next, and only reach production after a couple of quarters of proven stability.
- Developers can add chaos to CI pipelines to test how their code reacts when dependent microservices or the underlying platform fail.
- Litmus Chaos, a CNCF project, installs as a Helm chart, offers experiments in a public ChaosHub and integrates with GitOps tools such as Argo CD to trigger chaos on application changes.

### [Building a K8s Operator for a Distributed Database](https://www.conf42.com/Cloud_Native_2021_Natalie_Pistunovich_k8s_operator_distributed_database)

By Natalie Pistunovich.

- A Kubernetes operator is a controller for a custom resource that continuously moves the cluster toward its desired state, automating repetitive tasks so humans make fewer mistakes.
- Databases belong in StatefulSets, whose pods keep their identity and storage across restarts, unlike the interchangeable pods of a Deployment.
- The Aerospike operator wipes new storage in an init container and writes a flag, so restarted pods recognize existing data and never wipe it twice.
- To allow aborting a rolling upgrade midway, the operator requeues the reconciliation after every node, and asks for a delay while a migration runs so it acts on the latest desired state.
- At very large scale, shared cloud hardware, I/O and noisy-neighbor networking hurt a distributed database, so big users move to private hosts with spare capacity and keep communication local.

### [Compiling Containers](https://www.conf42.com/Cloud_Native_2021_Adam_Gordon_Bell_compiling_containers)

By Adam Gordon Bell.

- An image relates to a container the way an executable relates to a process: images are immutable, and many containers can run from one image.
- BuildKit is a compiler behind every docker build, with frontends, backends and an intermediate representation called LLB, just as LLVM uses LLVM IR.
- LLB is a protobuf sent over gRPC to buildkitd, so you can generate it programmatically, for example with the Go client library, instead of writing a Dockerfile.
- A custom frontend packaged as a container can be referenced with the Dockerfile syntax directive, so docker build uses it without anyone installing anything.
- BuildKit is more than a classic compiler: it caches aggressively like an incremental compiler, runs independent steps in parallel, and can distribute work across workers and architectures.

### [Cgroups for the best: Using container technologies as a PaaS provider](https://www.conf42.com/Cloud_Native_2021_M4dz_cgroups_container_technologies_paas_provider)

By M4dz.

- Microservices only pay off with real scaling needs, splittable teams, DevOps skills and a strong observability culture; most applications do not need them.
- A multi-language component architecture, choosing Rust, Python or Node.js per component, keeps much of the flexibility of microservices without heavy orchestration.
- Isolation does not require containers: Linux cgroups, the kernel feature underneath Docker and containerd, can isolate processes directly.
- Adding a process to a cgroup is as simple as writing its PID into the cgroup.procs file, and writing a value such as 4 GB into memory.max caps its memory.
- A PaaS can run one cgroup per process per user, attach SSH sessions to the user's cgroup through PAM, and hide other users' processes, all without namespaces or container images.

### [Exploring Stateful Microservices built with Open Liberty in Kubernetes](https://www.conf42.com/Cloud_Native_2021_Mary_Grygleski_stateful_microservices_open_liberty_kubernetes)

By Mary Grygleski.

- Stateless services are simpler to scale and recover, but most production applications need state, such as keeping a user authenticated across requests in a session.
- The Twelve-Factor App asks for stateless processes and fast disposability, so state in cloud native systems is pushed to caches, databases, tokens like JWT, or infrastructure.
- Kubernetes offers StatefulSets, persistent volumes and cookie affinity to keep state across replicas, taking that burden off application code.
- Instead of two-phase commit, use the saga pattern for transactions spanning microservices, coordinated by choreography with events or by an orchestrator, with compensation on failure.
- Open Liberty can persist HTTP session data with JCache and Hazelcast, MicroProfile LRA implements long running actions with a compensator model, and liberty:dev mode hot-deploys changes.

### [The Cloud: Application and Configuration](https://www.conf42.com/Cloud_Native_2021_Ismael_Hommani_Joachim_Rousseau_cloud_application_configuration)

By Ismael Hommani & Joachim Rousseau.

- With hundreds of ephemeral instances acting as one logical entity, every instance of an application version must start with exactly the same configuration version, automatically.
- Embedding configuration values in the artifact ties it to one environment and breaks traceability, while reading environment variables everywhere scatters configuration across the code.
- The configuration layer pattern ships a single artifact with the configuration model but no values, and a dedicated layer fetches values from the environment and exposes them to the app.
- In a PHP case study, a Kubernetes init container rendered configuration templates with values from Spring Cloud Config into a volume before the application started.
- Lightbend Config can implement three layers: reference.conf defaults, an application file shipped in the jar for version-bound values, and a runtime file from a mounted volume for environment values.

### [Making Logs Work for you with Fluentd](https://www.conf42.com/Cloud_Native_2021_Phil_Wilkins_logs_fluentd)

By Phil Wilkins.

- Logs can be preemptive rather than only searched after an incident: an innocent-looking message can be a known precursor to failure and should trigger an alert before the system breaks.
- Fluentd is a pluggable log unification layer that ingests from many sources, parses, filters, transforms and buffers events, and routes them to several destinations such as Elasticsearch, Prometheus, Splunk or Slack at once.
- Replacing Logstash with Fluentd turns the ELK stack into EFK, with a smaller footprint, a much larger plugin ecosystem and ready-made Docker and Kubernetes integration.
- Fluentd tracks file positions and handles log rotation, so a restarted node resumes where it left off, and a record transformer can normalize differently structured payloads from separate apps.
- In Kubernetes, run Fluentd as a DaemonSet or Fluent Bit as a sidecar, and use one unification layer instead of several agents per server for different teams' tools.

### [Save, Grow and Innovate using AWS Databases](https://www.conf42.com/Cloud_Native_2021_Akanksha_Sheoran_save_grow_innovate_databases)

By Akanksha Sheoran.

- Self-managed databases force over-provisioned capacity planning, while managed services handle patching, backups, failover and storage scaling on a pay-as-you-go model.
- Self-managed MySQL and PostgreSQL can be lifted and shifted to Amazon RDS or Amazon Aurora without re-architecting, with Aurora cited at three to five times better throughput.
- Amazon Aurora replicates each 10 GB storage segment six ways across availability zones, keeping writes through the loss of two copies and reads through the loss of three.
- Pick purpose-built engines instead of one database for everything: key-value, document, in-memory, graph, time series and ledger databases each fit specific access patterns.
- AWS Database Migration Service moves data between homogeneous or heterogeneous engines, and the Schema Conversion Tool converts schemas, stored procedures and embedded SQL.

### [Architectural Caching Patterns for Kubernetes](https://www.conf42.com/Cloud_Native_2021_Rafal_Leszko_architectural_caching_patterns_kubernetes)

By Rafal Leszko.

- Never use a plain concurrent hash map as a cache: it lacks eviction, size limits, expiration and statistics, so use a library such as Guava or Ehcache, and change Spring's default cache manager.
- Separate embedded caches behind a load balancer duplicate work, so an embedded distributed cache like Hazelcast, which auto-discovers peers through the Kubernetes API, forms one consistent cluster.
- Client-server and cloud caching decouple scaling and are language agnostic, but add latency, so keep the cache in the same local network or use VPC peering in the same region.
- Sidecar caching puts a cache server on localhost in every pod, giving low latency and language independence while still scaling together with the application.
- Reverse proxy caching with Nginx or an Envoy-based sidecar adds caching declaratively without code changes, but cache invalidation is then limited to HTTP mechanisms like timeouts and ETags.

### [Automation is where a project starts](https://www.conf42.com/Cloud_Native_2021_Ricardo_Miranda_automation_is_where_a_project_starts)

By Ricardo Miranda.

- Monoliths scale up on bigger machines, which is slow and costly, while services scale out and in independently, so only the services under load get more instances.
- Moving to services shifts complexity to coordination: contracts, discoverability, secure communication and deployment, so the automation code can outgrow the functional code.
- A typical toolset is one Git repo per service, an automation server like Jenkins, an artifact repository such as Artifactory, and infrastructure as code with Terraform.
- Every merge to main should publish a new artifact version, and deployment should be a script that places a chosen version in an environment, with humans acting only as gatekeepers.
- Build automation iteratively from day one, like test-driven development, so nothing is left behind and the automation layer gets hardened by real use before production.

### [Multi-Cloud Magic: Leveraging Multi-Cloud Clusters in Real-World Scenarios](https://www.conf42.com/Cloud_Native_2021_Adrienne_Tacke_multicloud_magic_clusters)

By Adrienne Tacke.

- No cloud is spared from outages: Google Cloud in June 2019, an AWS cooling-control failure and the November 2020 AWS Kinesis outage all show a single provider is a single point of failure.
- An emergency services app bound to Canadian data residency rules added GCP Montreal and two Azure Canada regions alongside AWS Montreal to survive a provider or whole-city outage.
- Running an analytics node on GCP inside a MongoDB Atlas multi-cloud cluster let a team feed Google AutoML with live data while production workloads on AWS stayed untouched.
- A cross-cloud migration from AWS to Azure can be done by changing the highest priority provider: Atlas moves secondaries first, elects a new primary, and keeps the same connection string.
- Use an odd number of electable nodes, such as a 2-2-1 distribution across three providers, so elections cannot split and read and write availability is preserved.

### [Doing GitOps for multi-cloud resource management using Crossplane and Flux2](https://www.conf42.com/Cloud_Native_2021_Leonardo_Murillo_gitops_multicloud_crossplane_flux2)

By Leonardo Murillo.

- GitOps rests on four principles: declarative desired state, immutable versioned state, continuous automated reconciliation, and no way to change the system except by committing new state.
- Bootstrap a cluster with the flux bootstrap command against a GitHub repository; Flux commits its own manifests so the repo and the cluster start from a consistent state.
- Install Crossplane without running helm install by committing Flux HelmRepository and HelmRelease manifests, keeping every change in Git.
- Crossplane providers plus ProviderConfigs holding cloud credentials let you declare an AWS RDS instance and a GCP Cloud SQL instance as Kubernetes manifests and create them with a git push.
- The writeConnectionSecretToRef field makes Crossplane store database endpoints and credentials as Kubernetes secrets, and deleting a manifest from the repo destroys the cloud resource.

### [Enabling multi-cloud and breaking vendor lock-in with Cloud Sidecar](https://www.conf42.com/Cloud_Native_2021_Lawrence_Finn_multicloud_breaking_cloud_sidecar)

By Lawrence Finn.

- Rewriting software for another cloud means building wrappers for every language times every service, which becomes unmanageable across many languages and hundreds of microservices.
- Cloud Sidecar runs next to an application in the sidecar pattern and translates cloud API calls, so code using boto against S3 and SQS can transparently use Google Cloud Storage and Pub/Sub.
- Cloud Sidecar is written in Go for a small memory and CPU footprint, and supports plugins and middleware for logging, metrics or encryption without recompiling.
- Service gaps need emulation: S3 multipart upload is mimicked with the GCS combine operation, and Redshift SQL is rewritten to BigQuery behind a Postgres-compatible interface.
- ActionIQ used Cloud Sidecar to run its customer data platform on both AWS and Google Cloud with very little code change and shipped multi-cloud ahead of its deadline.

### [Autonomous Multi-Cloud serverless deployment and optimized management](https://www.conf42.com/Cloud_Native_2021_Pawe_Skrzypek_Alicja_Reniewicz_autonomous_multicloud_serverless_deployment)

By Paweł Skrzypek & Alicja Reniewicz.

- The open source Melodic platform deploys one cloud-agnostic application model automatically to AWS, Azure, Google Cloud or OpenStack, covering VMs, containers, serverless functions and Spark.
- Applications are modeled once in CAMEL, a TOSCA-like language that also captures requirements, constraints and a utility function used as the optimization goal.
- Optimizing on cost alone would mean deploying nothing, so the utility function should express business metrics such as response time or job completion time from custom sensors.
- When a monitored metric crosses a threshold, Melodic re-runs its reasoning and reconfigures the running deployment by adding, removing or replacing resources instead of redeploying.
- In the demo, a Spark genome analysis job with a 60-minute target started with one worker, and Melodic added workers automatically when the estimated finish time exceeded the time left.

### [Embracing change: Policy-as-code for Kubernetes with OPA and Gatekeeper](https://www.conf42.com/Cloud_Native_2021_Ara_Pulido_poilcyascode_kubernetes_opa_gatekeeper)

By Ara Pulido.

- RBAC only covers who can do which verb on which resource, so rules like trusted registries, mandatory labels or resource limits need a policy engine such as OPA.
- OPA decouples policy decisions from enforcement: it takes a JSON query, evaluates rules written in Rego plus optional data, and returns a JSON decision.
- Gatekeeper enforces OPA decisions through the validating admission webhook and is Kubernetes-native, with ConstraintTemplates defining parameterized policies and Constraints instantiating them.
- The Gatekeeper library ships tested templates with sample constraints, so teams can enforce common rules such as required labels without writing Rego.
- The Gatekeeper audit pod reports violations by existing objects instead of deleting them, and a sync config lets policies like unique ingress hosts compare against objects already in the cluster.

### [Kubernetes Security Jumpstart](https://www.conf42.com/Cloud_Native_2021_Mofizur_Rahman_kubernetes_security_jumpstart)

By Mofizur Rahman.

- Security is a spectrum, not a yes or no state: the aim is to stack enough layers that breaking in is no longer worth an attacker's time.
- Pin container base images by digest SHA rather than the latest tag, prefer small bases like Alpine or scratch for compiled binaries, and run as a non-root user.
- By default any pod can reach any other pod, so use NetworkPolicy to allow only required traffic, such as frontend to backend.
- Use RBAC roles and role bindings for least privilege, set resource quotas and limits to contain compromised pods, encrypt etcd at rest, and keep secrets in a manager like Vault since Kubernetes secrets are only base64 encoded.
- Fail CI builds on findings from image scanners such as Trivy and Dockle and manifest checkers such as kubeaudit and Kubesec, and enforce policy at deploy time with admission webhooks or Open Policy Agent.

### [Securing Containers by Breaking In](https://www.conf42.com/Cloud_Native_2021_Brian_Vermeer_containers_breaking_in)

By Brian Vermeer.

- Prefer a minimal base image: all ten of the most popular free Docker Hub images had known vulnerabilities, and slim or Alpine variants remove many of them.
- Containers run as root by default, so create a system user with no shell or home directory, give it only the app folder, and switch to it with USER, or use an existing user like node.
- About 44% of Docker image vulnerabilities can be fixed with a newer base image and 20% just by rebuilding, so rebuild regularly with no cache even when the app has not changed.
- An outdated ImageMagick binary in the image allowed remote code execution through a crafted JPEG, showing that binaries shipped with the base image are part of your attack surface.
- Multistage builds keep Maven, the full JDK and registry tokens in the build stage, shrinking a Java image from over 600 MB to about 100 MB and keeping secrets out of production.

### [Journey towards Secure Architecture in the Cloud](https://www.conf42.com/Cloud_Native_2021_Vandana_Verma_secure_architecture)

By Vandana Verma.

- A regular pen test does not cover the overall architecture design, so a secure architecture review is needed to find weaknesses such as open buckets and credentials committed to public code.
- Under the shared responsibility model the cloud provider secures the platform, but your data, identities, application code and configuration always remain your responsibility.
- Start an architecture review with data flow diagrams and trust boundaries, then threat model the cloud environment with a method such as STRIDE, followed by a risk-based plan and gap analysis.
- Require multifactor authentication for everyone, apply least privilege, never let developers use root credentials, and protect internal applications as carefully as external ones.
- Plan logging, audit retention, encryption at rest and in transit, incident response and exit options for vendor lock-in, and consider a cloud access security broker for multi-cloud visibility.

### [Cloud Threat Landscape - 2021](https://www.conf42.com/Cloud_Native_2021_Stuart_Green_loud_thread_landscape_2021)

By Stuart Green.

- Cloud threats depend on maturity: reluctant newcomers mostly suffer misconfigurations, lift-and-shift teams hit architecture and missing-control gaps, and cloud-native teams resist any control that slows changes.
- In the cloud, developers own code, deployment and much of security, and serverless leaves no place for a traditional firewall, so old perimeter controls no longer cover workloads.
- Misconfiguration, especially of storage, networks and databases, is the biggest risk; Gartner predicts that through 2025, 99% of cloud security failures will be the customer's fault.
- Weak IAM lets attackers who exploit one vulnerability move laterally; assign permissions through groups, limit blast radius, and use AWS permissions boundaries so users cannot exceed set limits.
- Start with visibility: turn on network, API and user logs and free native checks such as AWS Trusted Advisor, and automate configuration but test that automation before rolling it out.

### [Truth about running Cloud Security Assessments in 2021](https://www.conf42.com/Cloud_Native_2021_Ashish_Rajan_Cloud_Security_Assessments_in_2021)

By Ashish Rajan.

- Start a cloud assessment from a baseline such as NIST CSF or ISO 27001, then layer the requirements of the specific cloud provider and the data you hold on top.
- Few organizations actually follow the AWS, Azure or Google Cloud well-architected frameworks, so first learn how they adopted the cloud and what stage of migration they are at.
- Most initial-access threats fall into three buckets: exploited public-facing applications, stolen staff or machine credentials, and poorly managed third parties with access to your cloud.
- CSPM tools are API-driven checklists without architectural context, which produces walls of red alerts and false positives, so pair them with point-in-time expert assessments.
- A successful compliance certification does not mean you are secure; it only means an auditor was convinced the boxes were ticked.

### [Improving reliability using health checks and dependency management](https://www.conf42.com/Cloud_Native_2021_Andrew_Robinson_improving_reliability_health_check_dependency_management)

By Andrew Robinson.

- A shallow health check that just returns HTTP 200 only proves the app is running; a deeper check that calls the dependency returns 503 when it fails so the load balancer stops routing there.
- Load balancers fail closed for a single unhealthy instance but fail open when every target is unhealthy, which protects against all instances flapping out of service at once.
- Turn hard dependencies into soft ones: wrap the external recommendation call in a try block and serve a predetermined static response when it fails, so the application still works.
- Spread instances and NAT gateways across multiple availability zones and use an Auto Scaling group so failed instances are replaced automatically.
- Use rate-limited thresholds or circuit breakers on fleet-wide automation so humans are brought into the decision before automation removes every server.

### [Static stability using availability zones](https://www.conf42.com/Cloud_Native_2021_Eduardo_Janicas_stability_availability)

By Eduardo Janicas.

- A statically stable service keeps working through an availability zone impairment without launching new instances, instead of reacting by scaling up in the other zones.
- Separate the control plane from the data plane: the data plane keeps its last known state and continues working even if the more complex control plane is impaired.
- Over-provision stateless fleets across three availability zones by 50%, so each zone runs at only 66% of its load-tested capacity and the loss of one zone needs no action.
- For stateful systems like Amazon RDS, keep a warm standby in another availability zone and fail over by promoting it rather than provisioning a replacement just in time.
- Chaining N regional services gives a (2/3)^N chance of avoiding an impaired zone versus a constant 2/3 for zonal services, which is why EC2 NAT gateways are zonal.

### [Global Active-Active Serverless](https://www.conf42.com/Cloud_Native_2021_Jorge_Fonseca_global_activeactive_serverless)

By Jorge Fonseca.

- Amazon has reported a 1% drop in sales for each extra 100 milliseconds of load time, which is why latency-sensitive APIs benefit from running in several regions close to users.
- Combine Amazon CloudFront with Route 53 latency-based routing to send users to the nearest regional API while keeping one URL, and use Transit Gateway peering to connect regions privately.
- Asynchronous cross-region replication survives regional outages, while synchronous replication couples every region to the others, so one failure takes them all down.
- Use CQRS for read-heavy workloads: write to a normalized relational store such as Aurora, and serve reads from denormalized DynamoDB Global Tables via API Gateway or AppSync.
- A read local, write global pattern forwards mutations to the primary region to avoid cross-region write conflicts, while Step Functions implement the saga pattern for multi-service transactions.

### [Monitoring Microservices The Right Way](https://www.conf42.com/Cloud_Native_2021_Dotan_Horovits_monitoring_microservices)

By Dotan Horovits.

- The StatsD and Graphite stack used a dot-notation hierarchy that breaks down when microservices and Kubernetes add high-cardinality dimensions like pod, node and version.
- Prefer a labeling model like PromQL over hierarchies: each metric carries key-value labels, so you can filter and aggregate ad hoc on any combination of dimensions.
- Pull beats push in dynamic systems: Prometheus auto-discovers targets through Kubernetes and cloud service discovery and scrapes their metrics endpoints.
- OpenMetrics, based on the Prometheus format, is exposed out of the box by tools such as Kafka, RabbitMQ, MongoDB, MySQL and NGINX, which makes third-party monitoring practical.
- Prometheus is a single-node design, so scale it with federation or by remote writing to long-term storage such as Thanos or Cortex.

### [Observability across serverless asynchronous managed services](https://www.conf42.com/Cloud_Native_2021_Aviad_Mor_observability_serverless_asynchronous_managed_services)

By Aviad Mor.

- Serverless means more than functions: managed services like DynamoDB and S3 and third-party APIs are part of the application and must be observed too.
- Asynchrony is often implicit: a Lambda writing to a DynamoDB table with a stream triggers a second Lambda, so a failure's root cause may sit several services upstream.
- CloudWatch and X-Ray work out of the box on AWS but are hard to query, offer only partial asynchronous support and rarely show the business impact of a failure.
- A homebrewed approach generates a correlation ID at the first Lambda, propagates it through Kinesis, SQS, SNS and DynamoDB streams, and writes it into every log line.
- Homebrewed tracing with Lambda Powertools or OpenTelemetry is tailor-fit but high touch, since every new function and team member must keep adding it.

### [Hundreds of Microservices without breaking your APIs](https://www.conf42.com/Cloud_Native_2021_Michael_Haberman_microservice_apis)

By Michael Haberman.

- As the number of microservices grows, so does the risk of production issues, because developers must track who calls whom, how, and with which contract.
- Moving from HTTP to asynchronous messaging such as Kafka prevents data loss when a service is down, but hides who produces and consumes each topic and makes local debugging harder.
- OpenTelemetry propagates a trace ID header between services so each span links into one trace, and Jaeger visualizes the full request flow across services, Lambdas and DynamoDB calls.
- Always log the trace ID with every log line, so an exception found in logs can be pasted into Jaeger to see the whole request that caused it.
- Store spans via the OpenTelemetry Collector in a database such as Elasticsearch and reuse them to generate realistic test mocks, API documentation and endpoint-level dependency maps.

### [Monitoring Kubernetes VS Serverless-based applications](https://www.conf42.com/Cloud_Native_2021_Erez_Berkner_monitoring_kubernetes_serverless_based_applications)

By Erez Berkner.

- Kubernetes monitoring has to cover five layers: the infrastructure, the cluster, the pods, overall pod availability and the application logs.
- For Kubernetes, Prometheus with Alertmanager and Grafana covers metrics and alerts, the ELK stack aggregates application logs, and a service mesh like Istio gives a central point for traffic metrics.
- Serverless is ephemeral with no servers to install agents on, so monitoring must rely on APIs and code libraries instead of agent-based tools.
- Containers cost per resource while serverless costs per request, and in serverless only the application layer is your responsibility to monitor.
- Serverless monitoring needs automatic distributed tracing across managed services such as DynamoDB, EventBridge and third-party APIs, because you still own monitoring.

### [Continuous Security - Building Security into your Pipelines](https://www.conf42.com/Cloud_Native_2021_Matt_Jarvis_conunuous_security_pipelines)

By Matt Jarvis.

- Over 70% of security vulnerabilities typically sit in indirect dependencies, the dependencies of dependencies, which teams control least and often do not know about.
- Over 40% of Docker image vulnerabilities can be fixed by upgrading the base image and around 20% just by rebuilding, so images in production need ongoing rescanning.
- Kubernetes is insecure by default: no resource limits, containers may run as root with writable file systems and full kernel capabilities, so teams must set these guardrails themselves.
- Shift security left with checks at every stage: local CLI and IDE scans, secure Git practices with two-factor auth and pre-commit hooks, pull request and registry scans, CI/CD scans, and admission control such as Open Policy Agent.
- Security teams should act as advisors and toolsmiths rather than gatekeepers, giving developers severity, exploitability and remediation advice instead of raw CVE lists.

### [CI/CD in the serverless era](https://www.conf42.com/Cloud_Native_2021_Efi_MerdlerKravitz_cicd_serverless)

By Efi Merdler-Kravitz.

- Give every developer their own AWS account under AWS Organizations, and treat code as not ready until it has run on a real AWS environment.
- Run integration tests against real AWS services rather than mocks, because mocks of services like SQS, SNS and Kinesis lag the real APIs and can hide or invent bugs.
- Deploying to three parallel integration environments cut test time from about 90 to 40 minutes at almost no extra cost, since serverless resources bill per use except Kinesis shards.
- Tagging each CloudFormation stack with the repo's latest commit hash lets the deploy tool skip unchanged services, reducing redeployment from about 30 to 5 minutes.
- Feed test results into Elasticsearch and look at which tests fail across many branches, since those usually point to a flaky test rather than a real bug.

### [The Need for Speed (in your CI/CD setup)](https://www.conf42.com/Cloud_Native_2021_Zan_Markan_need_for_speed_cicd_setup)

By Zan Markan.

- Before optimising a slow build, measure it: pipeline duration, per-job time, how often builds go red and how long they stay red, down to the slowest or flakiest test suites.
- If a build runs in minutes on a developer laptop but takes 20 minutes in CI, the CI machine is likely underpowered; a bigger resource class is the easiest speed-up.
- Run independent jobs in parallel and split large test suites across parallel containers, ideally by recorded test timings so each chunk finishes at roughly the same time.
- Cache dependencies keyed on the lock file, bake extra tools into a custom Docker image, and enable Docker layer caching to avoid repeating work on every build.
- Reduce scope: run only the most valuable tests on feature-branch commits, a larger set on merges to main and the full suite on release tags.

### [Kubernetes won't save you](https://www.conf42.com/Cloud_Native_2021_Lian_Li_kubernetes_wont_save_you)

By Lian Li.

- Cloud native transformations fail more often from culture and attitude than from technology, so adopting Kubernetes alone does not fix systemic organizational problems.
- A maturity matrix covering culture, architecture, provisioning and other axes shows that microservices in a waterfall culture will not deliver the speed and flexibility of cloud native.
- Form follows function: pick technology to solve the customer's problem, and beware the sunk cost fallacy of keeping a cloud native platform after the use case changes.
- Teams learn best with both high psychological safety and high accountability; high accountability without safety leads to anxiety and burnout.
- Team Topologies defines collaboration, facilitation and X-as-a-service interaction modes, and a self-service platform API is the fastest way for platform and development teams to work together.

### [Building a Serverless FinTech Startup on Azure](https://www.conf42.com/Cloud_Native_2021_Daniel_Bass_serverless_fintech_startup_azure)

By Daniel Bass.

- Serverless is more than functions: any utility-like service you pay for per use, that scales and needs no management, such as CDNs or pay-per-transaction databases, counts.
- Pay-per-use billing suits startups because costs stay small while revenue is small; the whole Zeti platform runs for less than 100 pounds a month.
- With fully managed services the only security surface left is your own code, with no servers to patch, power or physically protect.
- Zeti ingests vehicle events with Azure Functions, normalizes them across vehicle makes, publishes them to Event Grid and pushes them to browsers with SignalR, with Cosmos DB in serverless mode for data.
- Static web apps remove the last bucketed-usage component and separate the frontend from the backend, while Azure AD B2C handles customer login so no credentials are stored.

### [Containing an Elephant: How we took HBase and HDFS from private data centers into Kubernetes and Public Cloud](https://www.conf42.com/Cloud_Native_2021_Dhiraj_Hegde_hbase_hdfs_kubernetes_public_cloud)

By Dhiraj Hegde.

- Immutable containers fix the drift of in-place deployments on thousands of hosts, where failed installs and hand-edited configs left servers inconsistent for long periods.
- StatefulSets give each HBase and HDFS pod a stable hostname bound to its persistent volume claim, but the pod's IP address still changes when it moves to another host.
- A custom controller working with the OnDelete update strategy enabled batch upgrades, replaced unhealthy pods first to respect the pod disruption budget, and updated the leader last.
- Because HBase and HDFS cached resolved IP addresses forever, a Kubernetes service with a static IP was put in front of each metadata server while the bugs were fixed.
- external-dns copies CoreDNS records to global DNS for clients outside the cluster, and HDFS rack topology mapped to three availability zones keeps replicas alive through a zone loss.

### [Graviton2: How Honeycomb Reduced Infra Spend by 40% on Its Highest-Volume Service](https://www.conf42.com/Cloud_Native_2021_Shelby_Spees_graviton2_honeycomb_infra_spend_highestvolume_service)

By Shelby Spees.

- Start a big migration with a measurable goal and a baseline: Honeycomb used SLOs, error budgets and burn-rate alerts to judge whether Graviton2 helped without hurting reliability.
- Pick a safe first candidate: the stateless, CPU-scaled ingest service was moved first, and for Go it only took adding an arm64 compilation target to the CI build.
- Running Graviton2 instances side by side in a dogfood environment showed about 10% faster median latency, less tail latency, and CPU utilization near 85% versus about 60% before.
- The query engine gained roughly triple the performance by paying a bit more for double the cores, holding P99 latency steady while traffic nearly tripled.
- Change one variable at a time: combining Kafka tiered storage, a new CPU architecture and Nitro in one move caused an incident and had to be reverted.

### [Why you should take care of infrastructure drift](https://www.conf42.com/Cloud_Native_2021_Stephane_Jourdan_infrastructure_drift)

By Stephane Jourdan.

- Infrastructure drift is the gap between the real cloud account and what Terraform manages, caused by console changes, unmanaged scripts and Lambdas, other teams' tools, or services the provider plugin does not cover yet.
- Terraform only sees changes within its own scope, so a manually attached admin policy or a new access key on an IAM user goes unnoticed by terraform apply.
- A security group rule opening all traffic, added in the console, is a separate object that Terraform will not report, which can leave the group open for months.
- Terraform refresh silently writes out-of-band changes such as enabled S3 versioning into the state, and that unnoticed change can drive up the bill.
- driftctl compares the cloud account with the Terraform state and reports unmanaged resources and IaC coverage, with JSON output, JMESPath filters and a .driftignore file, and can run in CI before or after terraform apply.

### [Your Java code Cloud Native ready: a live experience](https://www.conf42.com/Cloud_Native_2021_Elder_Moraes_java_code_cloud_native_ready)

By Elder Moraes.

- A service mesh lets you shift traffic between blue, green and canary versions, or route users by browser or device, by changing YAML routes with no downtime.
- Quarkus dev mode hot-deploys every code change in about a second, which keeps the feedback loop fast even for Java applications.
- Adding the Quarkus Kubernetes and container image extensions lets a single Maven package command build the image, push it and deploy the app to a Kubernetes cluster.
- Orchestrators need separate liveness and readiness probes: liveness decides whether to restart the app, readiness whether to send it traffic, and SmallRye Health adds both.
- Quarkus covers further cloud-native needs with a REST client for remote services, Micrometer metrics via annotations like Counted, and reactive endpoints with Mutiny and Kafka.

### [Get ready to spend more on Cloud Native than you expect and be happy about it](https://www.conf42.com/Cloud_Native_2021_Marco_Coulter_spend_more_on_cloud_native)

By Marco Coulter.

- Jevons paradox applies to cloud native: when demand is elastic, the efficiency and agility of microservices drive usage up faster than the per-unit savings, so total spend grows.
- Every IT cycle has produced sprawl, from mainframe partitions to physical servers, VMs and containers, and microservice sprawl is next; 67% of IT directors in one study did not know how many they ran.
- Ephemeral microservices cannot be found by counting boxes or image files, so discovery means inspecting orchestrators and correlating executions back to their triggers.
- A buggy caller can create a thundering herd of invocations that costs money and hits provider execution caps, crowding out legitimate customer calls.
- Control microservice sprawl with naming conventions that reveal owner and purpose, performance monitoring, and a service mesh such as Istio or Linkerd for layer 7 visibility and control.

### [Pragmatic App Migration to the Cloud: Quarkus, Kotlin, Hazelcast and GraalVM in action](https://www.conf42.com/Cloud_Native_2021_Nicolas_Frankel_app_migration_cloud_quarkus_kotlin_hazelcast_graalvm)

By Nicolas Frankel.

- Good reasons to move to the cloud are cost visibility, elastic capacity instead of sizing for peak load, and low entry cost for small teams; expecting to save money is usually a wrong assumption.
- Lift and shift often runs but wastes CPU and memory, because a traditional JVM web app breaks several twelve-factor principles: undeclared dependencies, server-side configuration, slow startup and file-based logs.
- A full rewrite costs budget without business advantage, chases a moving legacy target, adds new bugs and splits the team, so it is rarely the right path.
- The middle path reuses existing code and annotations such as JAX-RS but runs them on a cloud native framework like Quarkus, which can compile to a native executable with GraalVM.
- GraalVM native images start fast and use less memory than the JVM, at the cost of reflection configuration, platform-specific builds and no JIT adaptation to the workload.

### [Low-Level Computing in a Cloud Native World](https://www.conf42.com/Cloud_Native_2021_Rob_Zuber_cs_fundamentals_fail_us)

By Rob Zuber.

- Schemaless databases always have a schema somewhere, and storing field names in every MongoDB document makes records larger and forces full-document scans to find a field.
- MongoDB's addToSet locks the document and scans the whole array, so 100 parallel builders writing 30,000 artifacts to one build document slowed builds badly; switching to push was the quick fix.
- Moving MongoDB to EBS made snapshots consistent and restores of multi-terabyte volumes take minutes, but restored blocks load lazily, so random reads stay slow until warming queries pull in recent data.
- Cloud and tool providers solve the general 80/20 case, so check whether your workload is the one they designed for, or adapt your approach to fit.
- Distributed systems are concurrency problems: a separate dispatcher and builder sent GitHub statuses out of order, leaving pull requests stuck until sequencing was coordinated across services.

### [Building the Stonehenge using Gall’s law](https://www.conf42.com/Cloud_Native_2021_Fabricio_Buzeto_stonehenge_galls_law)

By Fabricio Buzeto.

- Gall's law says a complex system that works evolved from a simple system that worked, while a complex system designed from scratch never works and cannot be patched into working.
- Stretch the simplest architecture until it hurts, then migrate incrementally: a social TV analytics app moved to Apache Storm one metric at a time over six months and reached over a million tweets a day.
- Monoliths are simple to develop, test, deploy and use, and moving slow external calls to asynchronous Sidekiq jobs let a Rails monolith with 15-plus integrations scale quickly.
- Do not trust yourself, trust the machine: automate tests, code quality checks, security scans, deployments and monitoring so every change is verified.
- The Stonehenge pattern splits new contexts into self-sufficient, context-focused applications that can integrate with each other but do not need each other to work.

### [Save The World And Money with MongoDB Data Lakes](https://www.conf42.com/Cloud_Native_2021_Joe_Karlsson_save_the_world_data_lakes)

By Joe Karlsson.

- Data growth compounds with scaling strategies: every sharded MongoDB database is usually backed by two replicas, so storing stale data multiplies cost and power use.
- Separate hot data from cold data: IoT time series readings lose value as they age and can move from expensive database storage to cheap blob storage.
- MongoDB Atlas Data Lake queries archived JSON files in AWS S3 with standard MongoDB queries and drivers, trading some query speed for much cheaper storage.
- A scheduled serverless Realm function can find documents older than a date threshold and move them to S3; the demo archived 240 of 24,000 IoT documents.
- Atlas Online Archive configures the same age-based archiving rules through the UI, so no custom archiving code is needed.

### [Getting back to sleep as soon as possible for the on-call developer](https://www.conf42.com/Cloud_Native_2021_Tom_Granot_on_call_developer)

By Tom Granot.

- Observability means understanding how a system works on the inside without shipping new code, which separates it from simply monitoring logs, metrics and traces.
- Logs, infrastructure metrics, service-level metrics, distributed tracers like Zipkin and Jaeger, profilers and error monitoring each cover a layer, but none reveal incorrect application state or logic.
- Common blind spots are swallowed exceptions, data structures growing until an out-of-memory error, odd external API behavior, unexpected user flows and race conditions that only appear under load.
- In the demo, logs showed a transaction completing normally while an empty catch block in the fraud service had silently swallowed an exception, found only by reading the code.
- Prepare for on-call by documenting every incident in searchable form, keeping emergency debugging scripts at hand, writing postmortems with input from all teams, and asking DevOps for help on infrastructure.

## Conf42 Chaos Engineering 2021 (2021-02-25)

### [Chaos Engineering in 2021](https://www.conf42.com/Chaos_Engineering_2021_Mikolaj_Pawlikowski_chaos_engineering_2021)

By Mikolaj Pawlikowski.

- Scale, cloud, the cloud native ecosystem around Kubernetes and the complexity they add are the trends that make chaos engineering necessary today.
- A chaos experiment follows four steps: ensure observability, measure the steady state, form a hypothesis, and run the experiment, and either outcome is a win.
- In a LinkedIn poll, difficulty generating buy-in (50%) and inadequate training (27%) blocked chaos engineering far more than missing tools (11%).
- Chaos engineering is not only Chaos Monkey or production testing: it spans random failure to tailored experiments and can be applied even to a single legacy process.
- To win buy-in, tell on-call engineers it means fewer night pages, and show managers numbers on controlled blast radius, since people misjudge risk like sharks versus hamburgers.

### [Chaos Engineering + Generic Mitigations: The Path to Self-Healing Systems](https://www.conf42.com/Chaos_Engineering_2021_Leonid_Belkind_generic_mitigations_self_healing_systems)

By Leonid Belkind.

- Each extra step of resilience costs more than the last, so the right target lies between the minimum service level customers accept and the cost they are willing to pay.
- Resilience proficiency means delivering the same service level for less cost, which usually comes from combining several tools and methods rather than one strategy.
- Generic mitigations restore service during triage, before root cause analysis, saving at least the roughly 15 minutes a good pipeline needs to ship a fix, without replacing the real fix.
- Common generic mitigations include multi-component rollback, scaling up or down, draining traffic to another region, quarantining an instance, block lists and throttling noisy neighbours.
- Run mitigations from infrastructure separate from production, and use chaos experiments to verify they work and to find where the next resilience investment should go.

### [Shift up: Continous Security and feedback loop in production](https://www.conf42.com/Chaos_Engineering_2021_Swapnil_Deshmukh_shift_up_security_feedback_loop)

By Swapnil Deshmukh.

- Shift-left tooling and red team, MITRE ATT&CK or chaos exercises are point-in-time checks, so code pushed after a test can reintroduce issues that were already found.
- Shift up means a continuous feedback loop where new policies learned in production flow into non-production testing, and application-level learnings flow back into production defenses.
- Start the integration manually to gather historical data on policies and controls before automating their sync between environments.
- Mirror production layered defenses in non-production, for example run SQL injection tests both with and without the WAF, and keep WAF rules synced in both environments.

### [Cyber Chaos Engineering: How to Implement Security without a Blindfold](https://www.conf42.com/Chaos_Engineering_2021_Aaron_Rinehart_David_Lavezzo_cyber_chaos_engineering)

By Aaron Rinehart & David Lavezzo.

- Security chaos engineering deliberately introduces conditions like a misconfigured port or downgraded S3 encryption to verify that controls detect, block, log and alert as intended.
- ChaoSlinger's PortSlinger experiment at UnitedHealth Group found firewalls caught unauthorized security group changes only about 60% of the time, due to drift between environments.
- The same experiment showed alerts reached the SOC without account or instance metadata, which could have cost hours of IP tracing during a real incident.
- Start small with non-destructive tests such as living-off-the-land binaries and PowerShell against critical alerts that have not fired lately, then automate them daily as a baseline.
- Running attacks on a fixed schedule builds historical alert uptime metrics, exposes false negatives from over-tuning, and provides continuous evidence for audits.

### [Leveraging the crowd power to regain faith in Internet’s zero trust architecture](https://www.conf42.com/Chaos_Engineering_2021_Thibault_Koechlin_crowd_power_internets_zero_trust_architecture)

By Thibault Koechlin.

- CrowdSec, open source under the MIT license, works like Fail2ban: it parses logs from sources such as web servers or AWS CloudTrail, normalizes them and matches them against attack scenarios.
- Detection and reaction are separated: bouncers decide the response per environment, such as banning an IP at the firewall or Nginx, showing a captcha, or enforcing multifactor authentication.
- Users share only the blocked IP, the triggering scenario and a timestamp, never logs, and the curated signals feed a crowdsourced reputation list back to everyone.
- Poisoning and false positives are fought with a trust rank based on persistence and consistency, whitelists of known-good bots, honeypots, and expiry of IPs not seen attacking for 72 hours.
- Scenarios can be replayed against old logs to check for false positives before going live, and metrics are exposed to Prometheus with Metabase dashboards for visualization.

### [Risk-Driven Fault Injection: Security Chaos Engineering for the Fast & Furious](https://www.conf42.com/Chaos_Engineering_2021_Kennedy_Torkura_fault_injection)

By Kennedy Torkura.

- Security chaos engineering verifies that preventive, detective and corrective controls such as firewalls, intrusion detection and incident response actually work, exposing security blind spots.
- Misconfiguration drives most cloud attacks, caused by knowledge gaps and weak tooling, such as large AWS IAM policies that people still edit by hand.
- Cloud native security tools for code, containers, clusters and cloud each work in isolation, and security chaos engineering can act as the layer that tests them together.
- Risk-driven fault injection runs a feedback loop adapted from MAPE-K: execute with a clear hypothesis and rollback plan, monitor, analyze with OWASP risk rating, plan, and store results in a knowledge base.
- CloudStrike chains attacks into scenarios, such as creating a user, attaching a malicious policy and granting S3 bucket access, at 30%, 60% or 90% intensity to see whether CloudTrail or CSPM tools detect it.

### [Securing the Cloud: Empowering Developers to practice Security Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2021_Yury_Nino_Jhonnatan_Gil_Chaves_cloud_security_chaos_engineering)

By Yury Nino & Jhonnatan Gil Chaves.

- The AWS, Azure and GCP well-architected guidance converges on least privilege, traceability, security at every layer, encryption in transit and at rest, and automated security tasks.
- A survey of 130 ADL engineers found about 14% had no interest in security, 23% had no security steps in their pipelines, and only 3 used Black Duck and 2 used Snyk versus 49 using Sonar.
- Security chaos engineering proactively tests whether security controls fail, and gamified chaos game days with before, during and postmortem phases engage developers better than classroom training.
- Example game day experiments include adding latency to security controls, disclosing a secret in clear text, disabling logging or MFA, creating permission collisions, and creating an unencrypted S3 bucket.
- Practical controls: no clear-text data in logs, MFA on critical actions, short-lived document links, rootless container images, hash checks on artifacts, and blocking users after repeated failed logins.

### [Attacking/Defending Mobile Apps Training](https://www.conf42.com/Chaos_Engineering_2021_Romansh_Yadav_mobile_apps_attack_defend)

By Romansh Yadav.

- Android sandboxes apps by giving each one a unique Linux user ID, so one app cannot read another app's data directory.
- A practical Android pen testing lab needs an emulator such as Genymotion on VirtualBox plus ADB to push and pull files and open a root shell on the device.
- Static testing starts by decompiling the APK with apktool and reading AndroidManifest.xml for permissions, exported components and flags like allowBackup and debuggable.
- Converting the DEX to a JAR with dex2jar and searching it in JD-GUI for words like password, key or token quickly surfaces hard-coded credentials and API keys.
- Dynamic testing hooks the running app with Frida, whose server and client versions must match, and intercepts traffic in Burp Suite to find access control, token and WebView flaws.

### [Chaos Engineering: When The Network Breaks](https://www.conf42.com/Chaos_Engineering_2021_Tammy_Bryant_Butow_breaking_network)

By Tammy Bryant (Butow).

- Start chaos engineering with your company's top five critical services, such as observability, caches like Redis, payments and databases, rather than low-hanging fruit.
- Mean time to detection matters most: if detecting an incident takes a week and fixing it five minutes, the customer still waited a week and five minutes.
- Whiteboard the architecture and separate the critical path from non-critical services, then test whether failing a non-critical service hurts critical ones.
- In the e-commerce demo, black-holing the ad service degraded gracefully, but black-holing recommended products took the whole site down, revealing a hard-coded dependency.
- Packet loss on the cart service made the site unusable and exposed logs on a 500 error page, though no cart items were lost, so check detection, mitigation and data loss after each run.

### [Forecasting based proactive optimization of cloud resources](https://www.conf42.com/Chaos_Engineering_2021_Pawe_Skrzypek_Alicja_Reniewicz_proactive_optimization_cloud_resources)

By Paweł Skrzypek & Alicja Reniewicz.

- Melodic, an open source platform under the Mozilla Public License 2.0, deploys virtual machines, containers, serverless and big data workloads across multiple clouds from one model.
- Applications are modelled in CAMEL, which is turned into a constraint programming problem and solved against a utility function that trades off cost, performance and availability.
- When metrics breach a threshold (an SLO violation), Melodic recalculates the optimal deployment and reconfigures the application automatically, without hand-written scaling rules.
- AI Investments bursts model training from on-premises to cloud workers only when the deadline is at risk, saving an estimated 175,000 US dollars over three years.
- The successor Morphemic project adds proactive adaptation, forecasting workload so resources are ready before demand rises, plus polymorphic architecture changes to serverless, GPU or FPGA.

### [How to avoid breaking other people's things](https://www.conf42.com/Chaos_Engineering_2021_Lisa_Karlin_Curtis_breaking_things)

By Lisa Karlin Curtis.

- Even improvements can break integrators: halving an endpoint's latency let a customer's webhook handler hammer its own database, and fixing an untranslated error broke code that relied on English.
- Integrators lock onto observed behaviour such as header casing, batch timings or latency; an HAProxy upgrade that lowercased HTTP headers caused a major outage for key integrators.
- Document behaviour that might change instead of hiding it, put edge cases in examples (like a registration number starting with zero), and enforce documented limits such as events per webhook in code.
- Treat breaking changes as a probability, not a yes or no, and measure reliance with observability, such as the spike in payment creation just before the daily payment run.
- Roll out risky changes incrementally or in the sandbox first, target communications only at affected integrators, keep marketing out of them, and keep a kill switch ready.

### [Increasing Kubernetes Resilience for an SRE](https://www.conf42.com/Chaos_Engineering_2021_Uma_Mukkara_cloud_native_at_scale)

By Uma Mukkara.

- Cloud native systems need a different approach to chaos engineering because microservices change weekly and developers provision infrastructure themselves through declarative APIs.
- Cloud native chaos engineering principles: open source tooling, community-shared experiments, versioned experiments with open APIs, GitOps automation, and open observability.
- Litmus installs with a Helm chart and a central portal that pulls experiments from public or private chaos hubs and runs them against many Kubernetes clusters or non-Kubernetes targets.
- A Litmus chaos workflow is an Argo Workflow of experiments in sequence or parallel, with steady-state hypotheses defined as probes and results exported to Prometheus.
- Chaos stages plug into CI pipelines through a Litmus library for GitLab, GitHub Actions, Spinnaker and Keptn, and cloud resources like EC2 or EBS can be targeted through their APIs.

### [Maximizing Error Injection Realism for Chaos Engineering with System Calls](https://www.conf42.com/Chaos_Engineering_2021_Long_Zhang_error_injection_system_calls)

By Long Zhang.

- Linux has more than 300 system calls and over 100 error codes, so blindly combining them wastes limited experiment time on errors that never occur in production.
- Even healthy applications see system call errors naturally, such as EAGAIN on futex or ENOENT on execve, which Phoebe observes in production to build realistic error models.
- Phoebe amplifies natural error rates by category: sporadic errors get a fixed injected rate, fluctuating ones use the observed maximum, and steady ones multiply the maximum by a factor.
- Experiments on an email server and the TTorrent client showed some injected errors crashed the app or corrupted state even after injection stopped, while others were tolerated.
- Using eBPF to monitor and rewrite system call return codes keeps overhead low enough for production, with only small increases in response time, CPU load and memory use.

### [Normalizing Chaos: A Cloud Architecture for Embracing Failover](https://www.conf42.com/Chaos_Engineering_2021_Ryan_Guest_cloud_architecture_embracing_failover)

By Ryan Guest.

- Design systems so failures surface at 2 p.m. with the full team on hand rather than at 2 a.m., and reward engineers who build reliable systems, not only the firefighters.
- A University of Toronto study of systems like Cassandra, Hadoop and Redis found most catastrophic failures could have been prevented by simple testing of error handling code.
- Instead of try-primary-then-secondary logic, route requests across a pool of servers all the time so the happy path and the failover path never diverge.
- Choosing a server becomes a probability function, for example 90% to the local pool and a few percent each to another cloud, another region and an on-premises substrate, so failover paths are always exercised.
- Always-on failover suits read-mostly data and cases where reliability beats latency, but not write-heavy databases, chatty protocols or requests that must be fast or fail.

### [Sensory Friendly Monitoring: Keeping the Noise Down](https://www.conf42.com/Chaos_Engineering_2021_Quintessence_Anx_monitoring_sensory_friendly)

By Quintessence Anx.

- Even a quick interruption such as dismissing a notification costs about 25 minutes of refocus time, and research cited shows noise lowers test scores and triples error rates on simple tasks.
- Muting Slack or alert sources creates an artificial silence that can hide critical alerts, so fix noise at the source instead of tuning it out.
- For every alert decide what needs to be known, who needs to know it, how soon and how, routing tier 0 and tier 1 services to pages and lower tiers to email or chat.
- Low-priority alerts still need a backup route, such as email when a chat platform has an outage, so silence can be trusted to mean nothing is wrong.
- Run regular sprint cleaning: for each alert ask if it was needed, urgent, resolved, automatable or permanently fixed, and alert on failed self-healing rather than the failure itself.

### [Taming the spatio-temporal-causal uncertainty in Chaos Engineering and Observability](https://www.conf42.com/Chaos_Engineering_2021_Mahesh_Venkataraman_spatio_temporal_causal_uncertainty_observability)

By Mahesh Venkataraman.

- Observability should serve two goals: diagnosis, inferring causes from effects, and prognosis, giving early warning of an impending failure from current behaviour.
- More logs and dashboards often mean less insight, since a low signal-to-noise ratio across interacting systems creates data deluge and decision dilemmas.
- Failure prediction carries a timing trade-off: early alerts bring false alarms and alert fatigue, while late alerts are often too late to act on, and longer causal chains add more uncertainty.
- Failures usually come from a network of conditions rather than one chain, so data analysis alone cannot establish causality without separating correlation, confounders and coincidence.
- Modelling observability data in space and time with Bayesian networks, Markov models and a knowledge graph built from logs can recommend likely fault pathways, complementing human experts rather than replacing them.

### [5-Technology Trends and Opportunities for Start-ups & Fortune 500 Companies](https://www.conf42.com/Chaos_Engineering_2021_Derris_Boomer_technology_trends_startups_fortune_500_companies)

By Derris Boomer.

- A late-2020 survey of job openings ranked software development first, cloud second and security third, with AI, machine learning and NLP growing fast.
- IoT sensors on assembly lines let manufacturers track output per line across plants worldwide and schedule maintenance proactively, for example during local holidays.
- Machine learning spots behavioural trends, such as a weekly gym or fuel stop, and turns them into proactive suggestions, the same pattern businesses use for virtual agents and speech recognition.
- SaaS subscriptions like Microsoft 365, Salesforce and Slack keep growing in both consumer and business markets, creating steady demand for SaaS developers and support engineers.
- Large consulting firms such as Deloitte, PwC, EY, KPMG and Accenture offer junior engineers on-the-job training and exposure to many clients in these technologies.

### [Clear the ring for Chaos Engineering at Vertrieb Deutsche Bahn! One year sensations and attractions!](https://www.conf42.com/Chaos_Engineering_2021_Maik_Figura_Oliver_Kracht_clear_the_ring_deutsche_bahn)

By Maik Figura & Oliver Kracht.

- Deploying Chaos Monkey for Kubernetes without a plan, prepared services or observability failed, because nobody could even detect the errors it caused.
- The first DB Vertrieb game day, a rolling update under load, produced a 100% error rate for 15 minutes, exposing a gap where ops only ever tested updates without traffic.
- Game days that put developers, ops, architecture, QA and business in one room find unknown technical debt and build the cross-team communication that reduces friction.
- Counter excuses such as crunch time or a product owner who does not prioritize it by folding experiments into the test plan and running one small-scope game day to show value.
- After more than 80 game days and about 120 production-relevant weaknesses fixed, the team only started automating experiments after roughly 50 manual game days.

### [In the kitchen: A sprinkle of fire and chaos](https://www.conf42.com/Chaos_Engineering_2021_Ana_Margarita_Medina_fire_chaos)

By Ana Margarita Medina.

- Downtime costs the average company around $300,000 per hour, plus unquantifiable costs like brand damage and engineer attrition from constant firefighting.
- Keep chaos experiments thoughtful and planned with three safeguards: blast radius (how much is targeted), magnitude (how intense), and abort conditions (when to stop).
- Follow the scientific method: observe the system, baseline metrics with SLOs and SLIs, form a hypothesis, run the experiment, analyze, then expand or fix and rerun.
- Test autoscaling by raising CPU to around 60% across hosts and measuring how long a new node takes to join and report to monitoring, aborting on HTTP errors.
- Inject latency into dependencies that diagrams treat as minor, such as a Redis cache, to check whether the user experience survives and to find hidden single points of failure.

### [One year of SRE failures](https://www.conf42.com/Chaos_Engineering_2021_Bart_Enkelaar_sre_failures)

By Bart Enkelaar.

- SRE as a part-time role failed at bol.com: five engineers with 40% of their time saw backlog pressure always outcompete reliability work, leading to a dedicated full-time team.
- Developers asking for DevOps often just want better CI/CD and ops teams want infrastructure as code; SRE is valuable because it joins both so developers still learn from production.
- A central SRE team that enables product teams instead of taking run responsibility keeps operations and development close, though it must keep re-explaining concepts team by team.
- A product catalog value chain yielded 45 candidate SLIs trimmed to five high-level ones, but with six teams involved nobody owned them, so error budgets were never really used.
- Pair high-level product SLIs with lower-level team SLIs and a clear link between them, and secure buy-in from management for the error budget policy.

### [Organizational Chaos and recipes for Service Ownership](https://www.conf42.com/Chaos_Engineering_2021_Joey_Parsons_service_ownership_organizational_chaos)

By Joey Parsons.

- Service ownership covers far more than on call and deploys: observability, performance tuning, bug tracking, capacity and cost, and running game days for failure injection.
- Clear ownership must come before chaos engineering, since a game day that takes down a shared database stalls if nobody knows which teams to coordinate with.
- Never allow unowned services, and give each service exactly one owning team, because when two teams own a service nobody really does.
- Make contact details intuitive and consistent, and tie on-call rotations to the user directory such as LDAP or Active Directory so people who left are never still paged.
- Every reorg should reassign every microservice along with the people, and operational readiness like runbooks and dashboards should be tracked continuously, not just at launch.

### [Role of Quality Engineers in SRE](https://www.conf42.com/Chaos_Engineering_2021_Reuben_Rajan_George_sre_quality_engineers)

By Reuben Rajan George.

- Modern quality engineers bring a curious, adaptable and exploratory mindset, and their habit of building what-if scenarios is the basis of hypothesis-driven chaos testing.
- Validate CloudFormation and Terraform templates by creating the full stack through the SDK in a test and failing the deployment if stack outputs do not match expectations.
- Add APM-based observability to lower test environments to catch performance regressions between builds, such as extra database or API calls, during functional testing.
- Continuous performance optimization combines load tools like JMeter with Ansible, scripting and dashboards as code to tune runtime, database and cloud settings automatically.
- Quality engineers can automate checks of resilience patterns like circuit breaking, rate limiting, bulkheads and timeouts, use FMEA to find single points of failure, and inject failures in test and production.

### [Sleeping with one eye open: Experiences with production support](https://www.conf42.com/Chaos_Engineering_2021_Quintin_Balsdon_production_support_experiences)

By Quintin Balsdon.

- During a call-out, split roles early: one person monitors and diagnoses while another handles all incoming communication from chat, email and calls.
- Ask questions such as could it be this component, what are users seeing, how many unique users are affected and how will we know it is fixed, rather than pushing your own agenda.
- Keep runbooks per feature with the owning team, emergency contacts, a status report link, an architecture diagram and the repository, and never let one person hold the only production access.
- Do not bypass code review under pressure: a woken-up reviewer once caught an error in a 3 a.m. hotfix that would have caused a massive crash.
- Run a wash-up after every incident, keep release notes for each release, and use a primary and secondary on-call buddy rota with agreed time off in writing.

### [Software won't make a noise when it breaks](https://www.conf42.com/Chaos_Engineering_2021_Piyush_Verma_breaking_software)

By Piyush Verma.

- After every outage ask three questions: how do we mitigate it now, where else is it breaking, and how do we stop this whole class of failure from happening again.
- A manually edited security group that dropped port 443 took everything down unnoticed by monitoring; the real fix is a culture of no manual changes, with all cloud state in Terraform or Pulumi.
- A database shard that missed one Ansible fix lost data on reboot and cost ten engineers 20 hours; a startup osquery check for configuration drift would have caught the class of error.
- An etcd lock failing with key not found led to a week-long migration to Consul, but the real cause was clock drift longer than the lock TTL, which a basic NTP check would have revealed.
- Ask how a system was working before it broke: most root causes are skipped first principles and checklists, not missing monitoring, alerting or anomaly detection tools.

### [Onboarding Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2021_Karolina_Rachwa_onboarding_chaos_engineering)

By Karolina Rachwał.

- Legacy systems benefit from chaos engineering too, since downtime averages around $100,000 an hour and outsourced third-party dependencies are hard to predict on any platform.
- Monitoring is the prerequisite: track resource use, state and performance plus SLOs, and measure mean time to detect, mean time to recovery and mean time between failures.
- Building a sophisticated fault injection platform takes several engineers roughly 14 to 18 months, while buying gives support and wider stack compatibility from day one.
- Start with a small, precisely defined part of the system in dev or test, state a hypothesis, use a magnitude far below expected failure, fix what you find, then rerun to confirm.
- After onboarding, run regular game days, automate experiments in CI/CD pipelines, and spread the practice through centers of excellence or departmental champions.

### [Postmortems, Continuous Learning and Enabling Blameless Culture](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture)

By Julie Gunderson.

- PagerDuty completes postmortems within three business days for a SEV-1 and five for a SEV-2, with one named owner to avoid the bystander effect, who is never the person who caused it.
- Counter blame-prone biases by asking what and how questions instead of why, starting the timeline before the incident and working forward, and bringing in an outsider to question assumptions.
- Ground every timeline entry in a data source such as a monitoring graph or log search, and quantify impact with a product-specific business metric.
- Write action items that are actionable, specific and bounded, such as adding alerting when a service returns more than 1% errors, with SEV-1 fixes due in 15 days and SEV-2 in 30.
- Share postmortems widely through an open postmortem calendar and a reports mailing list, and use a dedicated facilitator who keeps the meeting on track without adding opinions.

### [Embracing the Fear of Failure](https://www.conf42.com/Chaos_Engineering_2021_Humaira_Ahmed_fear_failure)

By Humaira Ahmed.

- Fear of failure, rejection and not being good enough holds people back, while fear of regret is worth listening to because it pushes you to act.
- When something does not feel right, it probably is not: listening to your gut and body can be the first step out of a situation you never chose.
- Commit to yourself with concrete action, such as earning a place at a top engineering school, which gives far more leverage than objecting alone.
- Only about 5% of tech CEOs are women and most startups fail early, yet asking what if you were one of the few successes is a reason to try rather than to stop.
- Challenge the status quo when it is the right thing to do, persevere, and sometimes put yourself first instead of always giving more than you take.

### [Incident Ready: How to Chaos Engineer Your Incident Response Process](https://www.conf42.com/Chaos_Engineering_2021_Robert_Ross_incident_response_process)

By Robert Ross.

- Run chaos experiments on process, not just systems: a surprise request to update the status page revealed in 30 seconds that only one person held the credentials.
- Teach incident response as individual techniques, like finding logs, purging a cache or rolling back a deploy, that combine like Lego bricks, instead of prescribing one runbook path.
- Have a small secret group break staging at a scheduled time without hints, then watch how the team finds and mitigates the problem to expose missing access, runbooks and capabilities.
- Mine postmortems for the techniques people used, then record a new teammate on a call rolling back a benign production change or querying logs for 500 errors to find gaps and better methods.
- Practice boring individual techniques regularly, as marching bands drill single steps, because logging systems and metric labels keep changing.

### [Blameless Postmortem Culture](https://www.conf42.com/Chaos_Engineering_2021_Pranjal_Deo_postmortem_culture_blameless)

By Pranjal Deo.

- A postmortem template covers an executive summary, background, impact, root cause and trigger, lessons learned including where we got lucky, measurable action items with owners, and a glossary.
- Define postmortem criteria before incidents happen, such as users affected, revenue lost, canary regressions or risky changes during a freeze, and group similar small incidents into one.
- Blameless postmortems assume good intent and focus on what went wrong instead of who did wrong, because blame makes people hide facts and firing someone does not fix the system.
- Rewrite blameful, dramatic root causes as objective facts with metrics, for example a storage cluster ran out of space unnoticed due to missing alerting, plus an owned action item.
- Leaders build the culture by writing and sharing postmortems themselves, running Wheel of Misfortune exercises, rewarding closed action items, and reviewing action items for recurring themes.

### [Creating a learning culture](https://www.conf42.com/Chaos_Engineering_2021_Amir_Shaked_learning_culture)

By Amir Shaked.

- Fix the process, not the person: buggy code reached production through an auto-scaling deploy because nobody had aligned on the rule that the main branch equals production.
- Run a four-step loop: incident, immediate fix, a debrief 24 to 72 hours later, and a checkpoint two weeks on to confirm the action items were actually done.
- Start each debrief with a timeline from when the issue truly began plus its full impact, then ask whether it was detected within 5 minutes and fixed within an hour.
- Label every debrief action item in Jira, review open items monthly, and publish debriefs company-wide to build trust and catch gaps the team missed.
- Feature flags let you disable a suspect feature instead of rolling back thousands of containers, and in-place changes are safer split into add new behaviour, verify, then remove old.

### [Día de los Muertos - Postmortems that saves lives](https://www.conf42.com/Chaos_Engineering_2021_Fabricio_Buzeto_dia_de_los_muertos_postmortems)

By Fabricio Buzeto.

- Postmortems are the raw material for good pre-mortems: learning from past failures is how a team foresees and mitigates the risks of future projects.
- Beyond closure reports and root cause analyses, a detective postmortem retells step by step in the first person how an issue was handled, so others can learn the reasoning.
- An open problem postmortem documents an unsolved issue or pain point, inviting others to help investigate and giving a head start if it comes back later.
- Celebration postmortems record why an achievement mattered to each person, recognizing that teammates see successes from different perspectives.
- To build the habit, schedule time to write, agree on one place to store postmortems, collect feedback, and share them again when something similar happens.

## Conf42 Chaos Engineering 2020 (2020-01-23)

### [How to be WRONG](https://www.conf42.com/Chaos_Engineering_2020_Russ_Miles_how_to_be_wrong)

By Russ Miles.

- Fire drills are a poor model for chaos engineering because routine practice breeds complacency; treat each exercise as real and watch for people going through the motions.
- Call outages surprises rather than incidents: in complex, fast-changing sociotechnical systems some failures cannot be predicted and do not imply someone did something wrong.
- Dark debt is the unknown weakness hiding in any complex system that cannot be designed out or measured upfront, only surfaced through experiments and real failures.
- Blame is a shortcut to the wrong fix: an operator who wiped a grid cluster was one character away from the right command, a trap the system itself had built.
- Frame chaos experiments as verification of a measurable business objective, such as 99% availability, so results can be tied to impact and turned into prioritized improvements.

### [Chaos Monkey for Spring Boot](https://www.conf42.com/Chaos_Engineering_2020_John_Fletcher_Manuel_Wessner_chaos_monkey_for_spring_boot)

By John Fletcher & Manuel Wessner.

- Chaos Monkey for Spring Boot is enabled by adding one dependency, activating the chaos-monkey Spring profile and setting chaos.monkey.enabled, with no extra tools or server permissions needed.
- Watchers pick which Spring beans get attacked (controllers, rest controllers, services, repositories, components), and the assault level sets roughly one in N requests to hit.
- Exposing the Spring Boot Actuator chaos endpoint lets you switch assaults like latency or exceptions on and off at runtime instead of restarting the application.
- Chaos Toolkit experiments can define a steady state (HTTP 200 in under a second), enable the monkey, throw a ConnectException on repositories, and roll back automatically at the end.
- Runtime assaults such as killing the app on a cron schedule or filling memory to 95% test behaviour outside the request path, though memory assaults vary across JVM versions.

### [Application-Level Chaos Engineering in JVM](https://www.conf42.com/Chaos_Engineering_2020_Long_Zhang_jvm)

By Long Zhang.

- Research suggests close to 90% of failures relate to exception handling, so try-catch blocks with weak or empty recovery logic are a prime target for chaos experiments.
- ChaosMachine uses a Java agent to instrument bytecode at runtime and throw an exception at the start of a try block, testing catch blocks in production without source access.
- Four hypotheses classify each try-catch block: resilience, observability (user-visible effect), debug (enough logged information) and silence (failure with no useful signal).
- TripleAgent combines monitoring, exception injection and failure-oblivious computing, sorting injection points into fragile, sensitive and immunized ones and suggesting better handling.
- Swapping a Dockerfile base image such as OpenJDK 8 for an augmented one adds monitoring and fault injection to dockerized Java apps without changing the application.

### [Journey To Resilience: Building the Ramp to accelerate The Adoption of Chaos Engineering Practices](https://www.conf42.com/Chaos_Engineering_2020_Vilas_Veeraraghavan_resilience_adoption)

By Vilas Veeraraghavan.

- Treat every outage as an unintentional chaos exercise and calculate a per-incident cost, aiming to resolve issues at initial on-call triage rather than via escalation.
- A good observability test is whether an on-call engineer can find and fix an issue within the P1 resolution SLA, beyond just having Splunk or Kibana dashboards.
- Each service should list its critical and non-critical dependencies, with a continuously tested playbook or automated fallback for every critical dependency failure.
- A five-level resilience maturity model at Walmart cut support costs from five-digit dollar figures per minute at level one to a few hundred dollars at level five.
- Avoid vanity roles like a single designated chaos practitioner; involve dependent teams, verify claims about observability, and let each team set its own resilience goals.

### [Who is responsible for Chaos?](https://www.conf42.com/Chaos_Engineering_2020_Joyce_Lin_who_is_responsible_for_chaos)

By Joyce Lin.

- Whoever gets paged usually has the strongest incentive to start chaos engineering, which is why SRE and ops teams have pioneered most chaos programs.
- Chaos engineering shifts the focus from the postmortem to the pre-mortem, proactively hunting for weaknesses before they cause incidents.
- Testing in production gives the most accurate picture of an attack's consequences, but regulated sectors like finance and healthcare often cannot do it.
- A new pattern is emerging where SREs design chaos experiments and testers then run and automate them, bringing resilience earlier in the delivery lifecycle.
- Starting a chaos program takes insight into vulnerabilities, access to roll back, and organizational pull, and you should expect not to get it right on the first try.

### [Postmortem Culture: Learning from Failure](https://www.conf42.com/Chaos_Engineering_2020_Yury_Nino_postmortem_culture)

By Yury Nino.

- A survey of 45 engineers in Colombia found 60% do not practice postmortems, mostly from not knowing what they are or seeing them as an ops-only activity.
- The five whys technique tends to drift toward asking who rather than why, producing root causes that tag and blame a human instead of fixing the system.
- Chaos game days teach postmortem culture with three roles: a master of disaster who secretly picks the failure, a first on-call person who triages, and the team that writes the postmortem.
- Planning a game day covers agenda and roles, communications, experiment design, provisioning chaos agents like Gremlin or Chaos Toolkit, and an observability tool.
- Automating game day logistics with Terraform for infrastructure, Slack for reminders, and Jira or Confluence for postmortem actions cuts the long planning effort.

### [Shipping Quality Software in Hostile Environments](https://www.conf42.com/Chaos_Engineering_2020_Luka_Kladaric_quality_software_hostile_environments)

By Luka Kladaric.

- Unaddressed tech debt breeds more tech debt: once a codebase becomes the bad neighbourhood, engineers contribute lower quality work and new hires learn the bad habits.
- Track every known problem as a ticket in a dedicated backlog and chip away at it in spare minutes, the approach one team called Monsters Under the Bed.
- Rebuild infrastructure incrementally and in code: the Jenkins server and roughly 80 servers were recreated with Ansible, and build jobs defined in code used inheritance.
- Split a monolithic repository one team at a time with history preserved, so changes deploy only the affected project and commit-to-live drops from hours to seconds.
- Rename tech debt to sustainability work and give each team a regular time budget for it, letting engineers choose what to fix instead of negotiating debt sprints.

### [Chaos Engineering for SQL Server](https://www.conf42.com/Chaos_Engineering_2020_Andrew_Pruski_sql_server)

By Andrew Pruski.

- Choose experiments from past incident analysis and a likelihood-impact map, and ask sysadmins, developers and end users for failure modes your own team has not considered.
- Verified backups are not enough: regularly restore random databases to a test server, for example automated with the dbatools PowerShell module, using the same settings you would use in a real emergency.
- A T-SQL manual failover is a sanitized test; stopping the database engine service on the primary node is a more realistic check that the availability group listener stays online.
- The experiment exposed the default cluster role setting of one failure per six hours, which left the availability group in a failed state on a second failover, a setting worth checking in production.
- SQL Server on Kubernetes recovers by recreating pods to match the desired state, and KubeInvaders makes killing pods a playful way to test that high availability.

### [Chaos Engineering: Getting out of the Starting Blocks](https://www.conf42.com/Chaos_Engineering_2020_Adrian_Hornsby_getting_out_of_the_starting_blocks)

By Adrian Hornsby.

- Do not pitch it to leadership as chaos engineering, since the word chaos loses their trust; present it as engineering that builds confidence.
- Good intentions do not work, mechanisms do: like Toyota's andon cord, a mechanism needs a tool, an adoption framework that makes use automatic, and auditing.
- Analyze past postmortems for patterns instead of relying on gut feeling, look at culture, process and tools for contributing factors, and give every corrective action a due date that leadership reviews.
- Start with a middle-performing team rather than the best or worst, and track mean time to recovery (MTTR) as the single first metric because it reflects the team's confidence during outages.
- Before running any experiment, have everyone write down independently what they expect to happen; the divergent answers expose stale specs, wrong assumptions and single points of knowledge.

### [Cloud Native Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2020_Uma_Mukkara_cloud_native)

By Uma Mukkara.

- Your own code is often about 1% of a cloud native stack, and Kubernetes plus surrounding microservices upgrade far more often than Linux, so the whole stack needs continuous verification.
- Cloud native chaos engineering means declaring chaos intent in a YAML manifest kept in Git and applied with kubectl, the same GitOps way applications are deployed.
- Litmus defines chaos through Kubernetes custom resources: ChaosExperiment for the smallest fault, ChaosEngine to bind experiments to an app, and ChaosResult for metrics.
- Chaos logic is pluggable: any fault packaged as a Docker image, such as Pumba or PowerfulSeal, can be wrapped as a new Litmus experiment.
- Developers can publish application-specific experiments with built-in pre and post checks to the Chaos Hub, so SREs can run them in production without knowing app internals.

### [Psychology of Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2020_Matty_Stratton_psychology)

By Matty Stratton.

- Words shape how people think about a practice: saying contributing factors instead of root cause avoids implying a single cause that complex systems rarely have.
- Risk-focused colleagues may hear chaos engineering as adding risk, so pick framing that gets you into the conversation with a CFO rather than the most technically accurate term.
- PagerDuty runs Failure Fridays during business hours as real incidents, and new incident commanders must run one before going on call to practice under low stress.
- Chaos experiments should not be used to stress-test people or simulate on-call pressure; never surprise anyone, and keep everything transparent.
- Define abort conditions on key business metrics such as average cart size rather than server stats, remembering that 0.1% of users can still mean thousands of people.
