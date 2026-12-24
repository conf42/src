# Three outages no new monitoring tool would have caught

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/ce2021/outages-that-never-paged-anyone

In short: Piyush Verma (last9.io) at Conf42 Chaos Engineering 2021 on three outages whose real root cause was a missing first principle, not missing tooling

A deleted port 443, a disk mount that didn't survive a reboot and a clock running behind: none of these needed a smarter alerting stack. Piyush Verma, CTO and co-founder of last9.io, has held a pager for about a decade, and at [Conf42 Chaos Engineering 2021](https://www.conf42.com/Chaos_Engineering_2021_Piyush_Verma_breaking_software) he dissected three outages to show that the real root cause is usually a first principle the team skipped.

The title is the premise. A popping balloon or a failing RAM stick used to make a noise. Modern software fails quietly. He sorts failures into software, human, network, process and culture. Software failures are the easiest to catch: a 500 in a log line, a rule, a page. Culture failures surface last, and they are the ones he cares about.

## Three questions after every fire

His routine has three steps: put the fire out, ask where else the same thing is breaking, then ask how to stop it happening again. Most teams stop at the first. "Unlike product, reliability cannot be improved as one feature at a time," Verma said at Conf42 Chaos Engineering 2021. Customers do not give you enough chances to fix one failure at a time.

## Outage one: the security group edited by hand

Customer service reported that login was down. Datadog, Papertrail and CloudWatch all looked fine, which makes sense: requests that never reach you never trip your monitoring. Twitter knew before the alerts did. A DevOps engineer had been whitelisting home IP addresses during the lockdown and deleted the 443 inbound rule on a load balancer's security group by accident. So it was not just login: everything was down, and the real impact could not even be measured.

The fix he argues for is not an audit-trail policy that someone then has to read. "The answer to solve a human problem cannot be another human reviewing it every time," he said. The root cause was a culture that allowed manual changes, because a Terraform apply took around ten minutes. His answer: if Terraform is too slow, make it faster, but never allow the manual shortcut.

## Outage two: the shard that forgot its mount

About 25 hours before a country launch, in a data centre, PagerDuty went off for 500s, auto-resolved, then fired again as the public API became unreachable. The team checked Rundeck for changes, the firewall, Grafana, Stackdriver, Docker restarts and APM, and found nothing. Ten engineers worked on it for 20 hours. In the end it was a mount command that had not run on one database shard. A fix for mounts that did not persist across reboots had been applied to ten machines with Ansible, but not to the machine that was out for repair at the time. It was added back before the launch, rebooted, lost a slice of data, failed health on those requests, got cut off by the load balancer and came back, over and over.

He doubts this one could have been prevented the first time. The class of error could be: a startup script using osquery to check the machine for configuration drift would have caught it.

## Outage three: blaming etcd for a clock problem

A hosted Terraform service used an etcd lock with compare-and-swap and a TTL, so a dead process would not hold the lock forever. Yet both competing jobs got key-not-found errors. A GitHub issue about etcd TTLs expiring too early during leader elections looked like the answer. The team spent a week-long sprint replacing etcd with Consul. Then someone asked the question Verma rates above all others: how was it working before? The real cause was clock drift between cluster machines, larger than the short TTL. A basic check that NTP is installed and running, a few lines of bash, would have saved the team all those hours.

## Outage four is tomorrow's

His last outage hasn't happened yet: the one where you learned nothing from the previous three. He then shows what last9.io was building, a knowledge graph that maps how infrastructure components relate, so you can ask questions like how instances are spread across availability zones today versus a few days ago, or what else a bucket permission change will hit. It was not open source at the time. That closing part is a product pitch, and the talk says so openly.

## Who should watch

SREs who write RCAs whose only action item is another alert, and anyone who has replaced a component because of a GitHub issue. The three stories are the value here. Each one is a few lines of checklist away from never happening again.

## Related Conf42 talks

- Robert Ross on [the incident response process](https://www.conf42.com/Chaos_Engineering_2021_Robert_Ross_incident_response_process) at Conf42 Chaos Engineering 2021.
- Ravi Bellam, Chris Ashton and Rohith Gundreddy on [certificate outages](https://www.conf42.com/Chaos_Engineering_2023_Ravi_Bellam_Chris_Ashton__Rohith_Gundreddy_certificate_outages_resilient_dist) at Conf42 Chaos Engineering 2023.
- Ayelet Sachto on [minimizing incident impact](https://www.conf42.com/Chaos_Engineering_2022_Ayelet_Sachto_reliable_systems_minimize_incidents_impact) at Conf42 Chaos Engineering 2022.

[Watch Piyush Verma's talk](https://www.conf42.com/Chaos_Engineering_2021_Piyush_Verma_breaking_software)

[Watch the talk on YouTube](https://youtu.be/WHc_9QRIpL4).

## Watch the talk

[Software won't make a noise when it breaks](https://www.conf42.com/Chaos_Engineering_2021_Piyush_Verma_breaking_software) at Conf42 Chaos Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
