# Serverless ML pays off first on spiky inference workloads

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/ml2025/serverless-ml-inference-deployment-playbook

In short: Presidio's Tarun Kumar Chatterjee shows at Conf42 Machine Learning 2025 where serverless ML cuts cost and deploy time, and how to migrate in three phases.

Most ML models spend their lives idle, then get hammered. At Conf42 Machine Learning 2025, Tarun Kumar Chatterjee, .NET Senior Lead Developer at Presidio, argued that this traffic shape is exactly why serverless fits model serving, and gave a three-phase plan for moving inference workloads over without betting the business on it.

The talk leans on industry research figures rather than a single case study. The headline numbers he cites: around 40% lower cost than traditional ML deployments, a 65% reduction in infrastructure management overhead, and organisations shipping 3.4 times more models a year once deployment stops being a ticket queue.

## Weeks to hours is the real story

The slide that sticks is deployment time. Chatterjee describes three stages. Traditional deployment takes two to three weeks of provisioning, environment setup and manual scaling. A transitional setup, where teams configure an API gateway and containerise functions, gets that to three to five days. Fully serverless, with everything automated, he puts at two to four hours.

That is the argument for platform work in general: the savings on the bill are nice, but the bigger change is that a data scientist can try an idea on Tuesday and see it in production on Tuesday.

## Pay-per-use matches how ML actually behaves

On cost, the case is the pay-per-use model. Training and inference spike, then sit quiet, and a provisioned cluster bills you for the quiet part too. Serverless bills for the spikes. Chatterjee breaks the savings into infrastructure, maintenance, scaling and DevOps effort, and he describes elastic scaling holding stable, low-latency responses through a tenfold traffic surge.

## A four-layer reference architecture

He sketches a layered pattern for serverless ML:

1. **Data ingestion**: event-driven, with streaming input, automatic feature extraction and optimised storage.
2. **Training**: ephemeral compute that spins up on demand, including GPU access, hyperparameter tuning and distributed training jobs.
3. **Inference**: containerised models behind an API gateway, with auto-scaling endpoints, model versioning and A/B testing, and caching for hot queries.
4. **Monitoring**: performance metrics, drift detection and automated retraining triggers.

The benefit of the split is that each layer scales and gets optimised on its own schedule.

## Cold starts and package size are the tax

Serverless has known costs, and the optimisation section addresses them directly. Model compression through quantisation, pruning and knowledge distillation can shrink models by 60 to 80%, which matters when your function has a size limit. Cold starts get handled with warm pools, preloaded models and managed concurrency. Memory gets right-sized per model and combined with adaptive batching. Caching at the gateway, function and database layers removes repeated work. Chatterjee reports that teams combining these saw a further 25% cost reduction on top of the initial serverless savings.

## Migrate the boring models first

The roadmap is sensible and low-drama. Start with an assessment: find inference workloads with variable traffic or frequent updates, and do a cost-benefit pass. Then pilot with non-critical models, refactor them for serverless, set a performance baseline and wire up CI/CD. Only then scale out to higher-value models and write down what you learned. He cites research that 87% of pilots following this phased approach reached full production within three months.

## Who should watch

ML engineers and platform teams who run inference on always-on clusters and suspect they are paying for idle GPUs. It is an overview with research-backed figures rather than a provider-specific demo, so bring your own AWS, Azure or GCP details. Teams with steady, high-volume inference traffic may find the cost argument weaker for them, and the talk is honest that the first candidates are variable-traffic workloads.

## Related Conf42 talks

- Neetu Gangwani on [energy-efficient and cost-optimised serverless computing](https://www.conf42.com/Cloud_Native_2025_Neetu_Gangwani_costoptimized_serverless).
- Murali Mallina on [building a serverless GenAI platform](https://www.conf42.com/Platform_Engineering_2024_Murali_Mallina_serverless_genai_platform).

[Watch Tarun Kumar Chatterjee's talk](https://www.conf42.com/Machine_Learning_2025_Tarun_Kumar_Chatterjee_serverless_architecture_deployment)

[Watch the talk on YouTube](https://youtu.be/l96-Wvqy_zI).

## Watch the talk

[Serverless AI: How Modern Architecture Slashed Costs and Doubled ML Model Deployment Speed](https://www.conf42.com/Machine_Learning_2025_Tarun_Kumar_Chatterjee_serverless_architecture_deployment) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
