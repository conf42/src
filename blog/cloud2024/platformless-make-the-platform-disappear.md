# Your platform team is building Atlas when it should build dark matter

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/platformless-make-the-platform-disappear

In short: Asanka Abeysinghe (WSO2) at Conf42 Cloud Native 2024 on platformless engineering, where the internal developer platform fades from developers' focus

Enterprise application teams spend their time on Kubernetes, service meshes and microservice resiliency instead of the applications the business asked for. At Conf42 Cloud Native 2024, Asanka Abeysinghe, CTO of WSO2, argues for platformless: the platform still exists, but like dark matter it holds everything together without anyone having to look at it, so developers can get back to shipping digital experiences.

It is a 20-minute concept talk from a vendor. The ideas are general, and the last stretch shows where WSO2's own product, Choreo, fits. Worth knowing going in.

## What is the problem with platforms?

He opens with Atlas holding up the world, which is how the platform looks inside most enterprises: everything an IT team does depends on it. The trouble is who carries it. In the CTO clubs he joins in the Bay Area, the talk is about teams consumed by infrastructure.

"The problem is application development teams are focusing on building a platform rather than delivering applications," Asanka Abeysinghe said at Conf42 Cloud Native 2024.

His layering explains why that matters. On top sit digital experiences, owned by product owners. Below is the business platform, owned by the chief architect and application architects. At the bottom is the internal developer platform (or portal), the domain of platform engineering teams. Competitive advantage comes from the top two. The internal developer platform is technical plumbing that looks much the same in every company, so investing your best engineers there buys little differentiation.

## The delivery pipeline is not the whole platform

He splits the internal developer platform into an infrastructure and delivery layer and an enterprise software engineering layer. Most platform teams build the first and neglect the second. When developers aren't productive on the platform, they drift back to shadow IT and build outside it.

The engineering layer covers both development time and runtime. At development time there is API design and a marketplace where services are published for discovery and consumption, with domain-driven design grouping workloads. At runtime the same grouping shows up as cells, his cell-based architecture: components inside a cell talk over a mesh, and authentication, authorization and entitlements around each cell build a zero trust environment.

## What makes an experience platformless?

Four ingredients, with platform engineering as the foundation:

- **API-first** everywhere: data, domain and edge APIs, exposed, secured and published without the application team hand-crafting the plumbing.
- **Cloud native middleware**: the old word still matters, but the capabilities (security, service mesh, message brokers, API gateways) are now disappearing into code and infrastructure, and the platform should provide them.
- **Developer experience**: self-service, wired into the organisation's approved pipelines by default, and open to developers' own tools, whether that's VS Code, a CLI or system APIs for extending the platform.
- **Platform engineering** that covers the full lifecycle (create, run, manage, deprecate) with observability and debugging, and that includes people who understand application development, not only DevOps and SRE skills.

His best analogy is email. Companies used to run their own mail, chat and calendar servers, with LDAP, spam filters and backups. Now they sign up for Google Workspace or Microsoft 365 and just collaborate. Platformless aims for the same shift for developers: just add developers.

## Build or buy?

Building means a dedicated platform team that treats the platform as a product and keeps maintaining it; handing it over and walking away does not work. A framework such as Backstage is one starting point, with API gateways, marketplaces, cells and a service mesh added on top. Buying means a SaaS internal developer platform; his examples include hosted Backstage providers, Harness, Red Hat Developer Hub and WSO2 Choreo. Whichever you choose, check it against the four ingredients.

He closes with the Platformless manifesto, written with Sanjiva Weerawarana and Paul Fremantle and published on GitHub under CC BY 4.0, with pull requests welcome.

## Who should watch

CTOs, architects and platform leads who suspect their platform team has become the product. Engineers looking for implementation detail will find a framework and a vocabulary rather than code.

## Related Conf42 talks

- Christian Denich and Robert Hoffmann on [developer productivity over developer platforms](https://www.conf42.com/Cloud_Native_2024_Christian_Denich_Robert_Hoffmann_developer_productivity_platforms) at the same event.
- Gal Bashan on [platform engineering as a product](https://www.conf42.com/DevOps_2023_Gal_Bashan_platform_engineering_product) at Conf42 DevOps 2023.
- George Hantzaras and Dan McKean on [self-service DBaaS in an internal developer platform](https://www.conf42.com/Cloud_Native_2023_George_Hantzaras_Dan_Mckean_self_service_dbaas_internal_developer_platform).

[Watch Asanka Abeysinghe's talk](https://www.conf42.com/Cloud_Native_2024_Asanka_Abeysinghe_embracing_platformless_engineering)

[Watch the talk on YouTube](https://youtu.be/ku7FOuaYcjU).

## Watch the talk

[Embracing Platformless: A Revolutionary Approach to Enterprise Software Engineering](https://www.conf42.com/Cloud_Native_2024_Asanka_Abeysinghe_embracing_platformless_engineering) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
