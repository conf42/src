# A phase 3 trial of sulopenem against resistant UTIs, explained

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/sulopenem-vs-ciprofloxacin-uti-trial

In short: Karthik Akinapelli of Takeda at Conf42 DevOps 2025 walks through a phase 3 trial of oral sulopenem versus ciprofloxacin in uncomplicated UTIs.

This one is not about pipelines. Karthik Akinapelli, Associate Director of Statistical Programming at Takeda, used his slot in the healthcare track at Conf42 DevOps 2025 to present the results of a phase 3 trial comparing sulopenem, an oral antibiotic, with ciprofloxacin for uncomplicated urinary tract infections in adult women. The headline: sulopenem was clearly better against pathogens resistant to ciprofloxacin, not as good against susceptible ones, and comparable overall.

For engineers, the appeal is watching how a clinical statistician reads a result: endpoints, populations, and why a "worse" number can turn out to be a good sign. It is not medical advice, and neither is this post.

## Why a new oral antibiotic

The background is fluoroquinolone resistance. When a first-line drug like ciprofloxacin stops working in outpatient settings, patients end up in hospital. Sulopenem is, as Karthik describes it, the first oral penem developed specifically for multi-drug resistant gram-negative uropathogens.

The trial was double blind: five days of sulopenem versus the standard three days of ciprofloxacin. The primary endpoint is composite, requiring both clinical symptom resolution and microbiological eradication at the test-of-cure visit on day 12.

## Who was in the numbers

1,672 women were enrolled; 1,660 made the safety population (at least one dose) and 1,072 the microbiological intent-to-treat population where the primary endpoint was measured. E. coli caused about 85 percent of infections, and 27 percent of those were not susceptible to ciprofloxacin. Around 13.5 percent of isolates produced extended-spectrum beta-lactamase, a marker of multi-drug resistance.

## Three results, three different stories

Against non-susceptible pathogens, sulopenem was superior, with a treatment difference of 26.6 percent. Against susceptible pathogens it did not reach non-inferiority: 66.8 percent response versus 78.6 for ciprofloxacin. Across the whole population it did reach non-inferiority, 65.6 versus 67.9.

The explanation is the interesting part. Clinical response at day 12 was similar (81.1 versus 84.1 percent overall, and 83 versus 62.6 in the resistant group). The gap came from asymptomatic bacteriuria: patients who feel cured but still have a positive culture, which the composite endpoint counts as failure. That was 15.2 percent with sulopenem versus 7.8 with ciprofloxacin, yet outcomes at the day-28 follow-up were equivalent. The trial's conclusion is that this likely reflects normal flora returning, not persistent infection. A metric that punishes the right behaviour is a problem engineers will recognise from their own dashboards.

## Resistance and side effects

After ciprofloxacin, 41.7 percent of initially susceptible pathogens developed resistance, and some picked up ESBL genes. Sulopenem's MIC distribution stayed stable. On safety, sulopenem had more adverse events (25 versus 14 percent), mainly diarrhoea (12.4 versus 2.5 percent), most of which resolved on its own. No deaths occurred.

Karthik is upfront about limitations: the trial predates updated treatment guidelines, including asymptomatic bacteriuria in the endpoint may not match clinical practice, and follow-up was too short to judge long-term resistance. His takeaway is that empiric ciprofloxacin should be avoided where resistance exceeds 10 percent, and that local resistance data belongs in prescribing decisions.

## Who should watch

Engineers building software for clinical research or healthcare data, and anyone curious how trial results are argued. If you came to Conf42 DevOps for Kubernetes, this is the scenic route.

## Related Conf42 talks

- [Building Clinical Research Platforms: From Manual Chaos to Automated Excellence](https://www.conf42.com/Platform_Engineering_2025_Lalitha_Potharalanka_research_clinical_manual) by Lalitha Potharalanka covers the platforms behind trials like this.
- [DevOps Pipelines for Clinical AI: Deploying Real-Time Sepsis Detection at Scale](https://www.conf42.com/DevOps_2026_Swapna_Chimanchodkar_clinical_healthcare_ai) by Swapna Chimanchodkar brings infection medicine back to pipelines.
- [Cloud-Native Data Engineering in Healthcare](https://www.conf42.com/Cloud_Native_2025_Santhosh_Kumar_Rai_data_engineering_healthcare_precision) by Santhosh Kumar Rai looks at the data side of precision medicine.

[Watch Karthik Akinapelli's talk](https://www.conf42.com/DevOps_2025_Karthik_Akinapelli_antibiotic_treatment_resistance)

[Watch the talk on YouTube](https://youtu.be/2wCHiRSV_rU).

## Watch the talk

[Combatting Antibiotic Resistance in UTI Treatment: Phase 3 Insights on Sulopenem vs. Ciprofloxacin](https://www.conf42.com/DevOps_2025_Karthik_Akinapelli_antibiotic_treatment_resistance) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
