# Synthetic data works best mixed with real data, not instead of it

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/sre2025/synthetic-data-hybrid-beats-pure

In short: Pradeep Kumar Vattumilli at Conf42 SRE 2025 on synthetic data for AI training in healthcare and autonomous vehicles, and why hybrid sets win.

Synthetic data solves the privacy and scarcity problems of AI training, but it does not escape the need for real data: the generators still have to learn from something. At Conf42 Site Reliability Engineering (SRE) 2025, Pradeep Kumar Vattumilli of JNTU Kakinada gave an overview of synthetic data in AI, with healthcare and autonomous vehicles as the main examples, and the most useful slide in the deck is the one where real and synthetic data are combined.

This is an introductory survey rather than a hands-on build. If you need a map of where synthetic data helps and where it bites, it covers the ground in a short watch.

## What synthetic data is for

Pradeep frames synthetic data as artificially generated records that mirror real-world scenarios, produced with techniques such as GANs, variational autoencoders and transformer-based models. The pitch has three parts: privacy, because there are no real personal identifiers in the output; scarcity, because you can generate volume on demand; and coverage, because you can create the rare and dangerous edge cases real collection rarely captures.

He cites a projection that 60% of AI training data would be synthetic by 2025, and reports that organisations see around 40% shorter development cycles. In healthcare, he says, synthetic data can keep up to 90% of the original patient data's statistical significance while removing re-identification risk.

## The use cases: hospitals and highways

Healthcare gets the most time: drug discovery, diagnostics and clinical trial simulations that need fewer participants while keeping statistical power. Autonomous vehicles are the second showcase. Synthetic pipelines generate more than 50,000 unique traffic scenarios, including rare events and adverse weather, which is the kind of test set nobody wants to collect by actually driving into a hailstorm.

## The catch: generators need good real data

The section on data quality and validation is the honest middle of the talk. In medical imaging, Pradeep says current generative models need a minimum of roughly one thousand diverse real patient cases before synthetic production scales well, and quality metrics drop significantly with smaller datasets. Garbage in, plausible-looking garbage out.

That leads to his strongest argument: hybrid approaches. Combining real and synthetic data, he reports CT accuracy rising from 82% to 94%, MRI fidelity from 78% to 96%, rare disease representation from 61% to 88%, and model generalisation from 70% to 93%. Whatever your domain, the shape of the lesson travels: use synthetic data to fill the gaps in a real dataset, not to replace it.

## Validation and standards close the loop

Pradeep ends with technology and process. On the technology side, neural-network-based validation frameworks continuously check the quality of generated data. On the process side, standardised approaches and quality frameworks are what let organisations scale synthetic data while staying compliant. For anyone in reliability, the parallel is obvious: a data generator is a production dependency and deserves the same monitoring as any other.

## Who should watch

ML engineers and data teams weighing synthetic data for regulated domains, and SREs who support ML pipelines and want the vocabulary. The figures in the talk are reported results without much detail on how they were measured, so treat them as direction rather than benchmarks.

## Related Conf42 talks

- [The Privacy Predicament: Averting the Perils of Data-Hungry Language Models](https://www.conf42.com/Machine_Learning_2024_Pratik_Thantharate_privacy_predicament_datahungry) by Pratik Thantharate covers the privacy pressure that makes synthetic data attractive.
- [Data Quality and Validation in ML Pipelines](https://www.conf42.com/Machine_Learning_2025_Sunil_Kumar_Mudusu_data_quality_validation) by Sunil Kumar Mudusu goes deeper on the validation step.
- [AI for Chaos-Resilient Data Quality](https://www.conf42.com/Chaos_Engineering_2025_Shashank_Reddy_Beeravelly_ai_data_quality) by Shashank Reddy Beeravelly treats data quality as a reliability problem.

[Watch Pradeep Kumar Vattumilli's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Pradeep_Kumar_Vattumilli_synthetic_data_ai)

[Watch the talk on YouTube](https://youtu.be/7iXmBQ8E110).

## Watch the talk

[Synthetic Data in AI: Enhancing Privacy, Efficiency, and Accuracy for Future-Ready Solutions](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Pradeep_Kumar_Vattumilli_synthetic_data_ai) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
