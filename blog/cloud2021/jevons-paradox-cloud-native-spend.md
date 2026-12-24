# Cloud native will cost you more, and Jevons says that is good news

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/cloud2021/jevons-paradox-cloud-native-spend

In short: Marco Coulter (Tech-Whisperer.com) at Conf42 Cloud Native 2021 on why Jevons paradox makes microservice spend grow, and how to keep the sprawl useful

Moving to microservices means paying for less stack, so the bill should shrink. Marco Coulter, Technical Evangelist at Tech-Whisperer.com, used his Conf42 Cloud Native 2021 talk to argue the opposite: a 19th-century economist predicts you will spend more on cloud native than you expect, and that this is fine as long as the extra spend is controlled sprawl rather than accidental sprawl.

It is a short, economics-flavoured talk about what happens after the microservices are written and running in production, aimed at your opex rather than your code.

## Why would cheaper units mean a bigger bill?

Coulter grants every usual benefit first. A microservice is a small piece of code that new hires can understand, it can be rolled back on its own, it can fail without taking the application down, and teams can ship in parallel. In a pay-as-you-go cloud you pay for the code and the data, not the operating systems and hypervisors underneath.

Then he brings in William Stanley Jevons. James Watt's steam engine got the same work out of less coal, and the sensible prediction was that coal use would fall. It rose, for about a century. Jevons worked out in 1865 that with elastic demand, efficiency gains drive more consumption, not less. Coulter's variant for IT: the efficiency and agility of cloud native make people use so much more of it that usage outruns the savings.

## Hasn't IT seen this film before?

Several times, and he walks the reels. Mainframes ran one program at a time, so logical partitions arrived, and so did partition sprawl. That pushed work onto servers and physical server sprawl. Underused hardware led to virtual machines, VM sprawl and software licence sprawl inside every VM. VM overhead led to containers and container sprawl, and containers lead to microservices.

The VM chapter has the best war story: scripted ping sweeps to find unknown nodes, which got his team yelled at by security for setting off the DDoS sensors. He also cites research from a division of Deloitte: 67% of IT directors admitted they did not know the exact number of microservices used in their organisation. Marco Coulter said at Conf42 Cloud Native 2021: "Do you know how many microservices you have in production today? No. Then you have sprawl."

## Why the old sprawl tools fall short

The tools from earlier cycles still help. Write processes and standards, which are good for onboarding. Make naming conventions that let a stranger guess who owns a thing and why it exists. He is gentle about the Rick and Morty server names, but useful beats fun. Run occasional audits, and lean on performance monitors to find orphans.

Microservices break the counting, though. You could count physical boxes and scan disks for VM image files, but a microservice only exists while it runs: a trigger arrives, the work happens, the taximeter stops. Because it is independent, it cannot check whether its trigger was valid. His example: a function called 10,000 times, where 1,000 are real customer calls and the other 9,000 come from a typo in some code that keeps calling it. That is a cost leak, and with the execution caps some providers set, it can crowd out real work like a self-inflicted denial of service.

## The fix is a mesh, and the happiness is philosophical

His answer: keep the standards and the monitoring, look inside the orchestrators (Kubernetes, VMware, Azure, Lambda) to find what exists, then add a service mesh as a layer 7 network for microservice APIs. He mentions Istio and Linkerd and the popular sidecar proxy pattern. A mesh gives you security, circuit breakers, layer 7 load balancing and, as a bonus, blue-green and canary deployments. Most of all it gives you one place to see what runs and why.

The last section is a detour through hedonic and eudaimonic happiness and the idea of regeneration: leave things better than you found them, and build for the next engineer who has to maintain your code. The cost argument lands there too. When you can tie each microservice back to its business value, spending more just means people found more uses for what you made efficient, which is Jevons paradox working in your favour.

## Who should watch

Architects and engineering managers who have promised that the move to microservices will cut the cloud bill, and anyone starting a FinOps practice who wants the history behind the problem. Don't expect dashboards or tooling demos. It is an argument, told with steam engines.

## Related Conf42 talks

- Maksymilian Kalek on [AWS cost efficiency](https://www.conf42.com/Cloud_Native_2025_Maksymilian_Kalek_aws_cost_efficiency) at Conf42 Cloud Native 2025.
- Prathamesh Sonpatki on [cost instrumentation](https://www.conf42.com/DevOps_2023_Prathamesh_Sonpatki_cost_instrumentation) at Conf42 DevOps 2023.
- Rosemary Wang's [introduction to service mesh](https://www.conf42.com/Cloud_Native_2022_Rosemary_Wang_introduction_service_mesh) at Conf42 Cloud Native 2022.

[Watch Marco Coulter's talk](https://www.conf42.com/Cloud_Native_2021_Marco_Coulter_spend_more_on_cloud_native)

[Watch the talk on YouTube](https://youtu.be/mjzqcW5w-eI).

## Watch the talk

[Get ready to spend more on Cloud Native than you expect and be happy about it](https://www.conf42.com/Cloud_Native_2021_Marco_Coulter_spend_more_on_cloud_native) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
