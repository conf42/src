# Your platform is generic; RAG is where the banking knowledge goes in

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/rag-for-domain-platforms-bfsi

In short: Ajay Chankramath (Brillio) at Conf42 Platform Engineering 2024 on augmenting domain-specific platforms with LLMs and RAG, with a banking case study

Most of an internal developer platform looks the same whether you build payments software or hospital systems; the domain knowledge is the part nobody can buy off the shelf. At Conf42 Platform Engineering 2024, Ajay Chankramath, CTO and Managing Director for Platforms and Products at Brillio, argues that retrieval-augmented generation is how that domain knowledge gets into an AI-augmented platform, and walks through an eight-step blueprint for banking and financial services (BFSI) developers.

His most quotable claim is also the one he is most careful with: that platform engineering plus RAG could push developers' productive time far beyond where it sits today.

## Why bother with AI on the platform at all?

Chankramath anchors it in the reasons platforms exist: time to market, cost and developer productivity. None of those, he stresses, have anything to do with GenAI. The metrics stay the same; LLMs are a way to move them, through code and test generation, smoother CI/CD, better ephemeral environments, less repetitive work and less cognitive load.

He also gives a working definition of platform engineering as eight or nine axes: application runtime (containers, Kubernetes), service mesh (Istio), pipelines with compliance and governance built in, service catalogues, observability strategy as well as tooling, data infrastructure, and developer experience reporting, all tied together by internal developer platforms and their orchestrators. In his picture DevOps is the cultural paradigm, platform engineering enables it, developer experience requires it and SRE is supported by it.

## Which models for which job?

He sorts AI into predictive (forecasting, trend analysis, incident management, predictive observability) and generative (code, tests, documentation, automated decisions), then maps models to platform work: GPT-4 for code generation and DevOps assistance, Codex for autocompletion, infrastructure as code and API integration, BERT for log analysis and doc retrieval, T5 for data transformation and config management, RoBERTa for semantic search across repos, Llama for chatbots and code review.

If you train or fine-tune, epochs matter: too few and the model underfits, too many and it overfits, and the training loop is about finding convergence. His conclusion, though, is that training LLMs is still hard and costly, and RAG is where most teams will see the difference: it bridges the gaps in what a model learned by adding domain and organisation data to each query.

## The eight-step BFSI blueprint

The case study's problem statement is improving the developer experience for BFSI engineers by combining traditional platform work with RAG:

1. **Identify the critical domain APIs**: account creation, balances and transactions, payment processing, loan and investment management, reporting, trading, customer management. Bring product management in, because two banks doing similar things can still have different priorities.
2. **Build domain-specific RAG sources**: internal docs, regulatory guidelines, ontologies and taxonomies, open banking APIs, market data, research publications, vendor APIs, financial data lakes, community forums and SDKs, plus models and knowledge graphs.
3. **A platform abstraction layer** that exposes APIs for the common banking tasks alongside APIs for RAG usage, such as document retrieval and augmented query responses.
4. **A self-service portal** with documentation and a sandbox.
5. **Ephemeral environments** as dev containers with the banking tools and RAG integrations preinstalled.
6. **End-to-end observability**: logging, monitoring dashboards, distributed tracing, exposed to developers.
7. **CI/CD pipelines** published as templates, with security, compliance and automated testing stages.
8. **Automated security and compliance** checks that alert developers.

His point about the list is that only the first two steps are domain-specific. Steps three to eight are the same for any platform, which is exactly why a team can reuse its platform playbook and concentrate the domain effort on APIs and retrieval sources.

## The 70:30 claim, with an asterisk

The pitch for the whole exercise is a ratio. In a typical organisation without much platform investment, he says, "it's only about 30 percent of your developers time is productive" and the remaining 70% is overhead and duplicated work. Platform engineering, by the data he cites, moves that to 60% value-add. With GenAI and RAG he suggests it could reach 90%, and he is upfront that this last number is a hope, not a measurement: "I haven't seen a lot of data yet," Ajay Chankramath said at Conf42 Platform Engineering 2024, adding that what he is seeing looks promising and asking anyone with data to get in touch. He also sees leverage beyond coding and testing, in solution architecture, requirements analysis and user research.

## Who should watch

Platform leads in regulated industries who are being asked what GenAI means for their roadmap, and want a structured answer that does not start with buying a chatbot. The case study is pseudocode and architecture, not a running system.

## Related Conf42 talks

- Romano Roth on [AI-augmented DevOps with platform engineering](https://www.conf42.com/Platform_Engineering_2024_Romano_Roth_aiaugmented_devops_engineering), also at Conf42 Platform Engineering 2024.
- Murali Mallina on [building a serverless GenAI platform](https://www.conf42.com/Platform_Engineering_2024_Murali_Mallina_serverless_genai_platform), also at Conf42 Platform Engineering 2024.
- Ofer Mendelevitch on [measuring hallucinations in RAG](https://www.conf42.com/Large_Language_Models_LLMs_2024_Ofer_Mendelevitch_rag_measuring_hallucinations) at Conf42 Large Language Models 2024.

[Watch Ajay Chankramath's talk](https://www.conf42.com/Platform_Engineering_2024_Ajay_Chankramath_aiaugmented_platform_engineering)

[Watch the talk on YouTube](https://youtu.be/NTLmY4UdCa8).

## Watch the talk

[AI-Augmented Platform Engineering](https://www.conf42.com/Platform_Engineering_2024_Ajay_Chankramath_aiaugmented_platform_engineering) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
