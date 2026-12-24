# What a Phase 3 UTI trial says about antibiotic resistance

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/sulopenem-vs-ciprofloxacin-resistant-uti-trial

In short: Karthik Akinapelli of Takeda at Conf42 Cloud Native 2025 walks through a Phase 3 trial of oral sulopenem vs ciprofloxacin and the resistance data it surfaced.

Roughly a quarter of the bacteria in this trial already shrugged off one of the most prescribed antibiotics before treatment began. At Conf42 Cloud Native 2025, Karthik Akinapelli, Associate Director of Statistical Programming at Takeda, presents the findings of a Phase 3 study comparing oral sulopenem with ciprofloxacin for uncomplicated urinary tract infections, and what the resistance data says about where treatment is heading.

It's an unusual slot for a cloud event. The session as recorded is a results briefing on the trial itself: design, efficacy, resistance patterns and safety. The surveillance in the title is the trial's resistance analysis; the recording doesn't walk through the cloud or AI stack behind it, so come for the data rather than the architecture.

## A big, blinded comparison

The study was double-blind and multicenter, run across 142 sites in four countries, and enrolled 1,671 women with symptomatic uncomplicated UTIs, the group these infections hit hardest. Karthik frames the stakes with a US figure: uncomplicated UTIs account for roughly 30 million antibiotic prescriptions a year, which makes them one of the most common reasons anyone is handed antibiotics at all.

## Where the drugs actually separate

Across the whole study population, sulopenem was statistically non-inferior to ciprofloxacin, with clinical cure rates of 65.6% against 67.9%. That headline hides the interesting part, which is what happens when the bug is already resistant:

- About 27% of urinary pathogens in the study were resistant to ciprofloxacin.
- In those ciprofloxacin non-susceptible infections, sulopenem succeeded in 62.6% of cases against 26.6% for ciprofloxacin, a highly significant difference.
- In patients with extensively drug-resistant pathogens (resistant to beta-lactams, fluoroquinolones or Bactrim), sulopenem reached an 80% combined clinical and microbiological cure rate.

The argument for an oral option here is practical: if a pill works where older antibiotics fail, fewer patients end up hospitalised on intravenous last-resort drugs.

## Resistance is a moving target

For anyone who works with data, the resistance numbers are the most striking slides. Across all pathogen species, 32% of isolates were resistant to trimethoprim-sulfamethoxazole and 18% to nitrofurantoin. Then the uncomfortable one: 41% of isolates that started out susceptible to ciprofloxacin were resistant after treatment. Treatment itself shifted the susceptibility pattern, which is exactly why Karthik keeps returning to ongoing surveillance and antimicrobial stewardship.

The trial also found 63% of patients had beta-lactamase non-susceptible infections and 13.5% had ESBL-positive infections, the populations with the fewest oral options.

## Safety, and a finding about follow-up tests

The safety profile was mild. The one notable adverse event was transient diarrhoea, in about 12.4% of sulopenem patients against 2.5% on ciprofloxacin; no serious adverse events were attributed to the drug, and discontinuation stayed below 3%. A secondary analysis found 18% of patients had asymptomatic bacteriuria after treatment, with no difference between arms. His reading: routine follow-up urine cultures in patients without symptoms may not be clinically useful, and dropping them would cut unnecessary antibiotic exposure.

He ends on next steps: personalised treatment, more work on resistance mechanisms, broader studies in diverse populations, and getting the findings into clinical guidelines.

## Who should watch

Engineers and data people working in healthcare and life sciences who want to see what a Phase 3 readout looks like from the statistical programming side, and anyone curious about antimicrobial resistance in numbers. It's a short clinical briefing, not a technical build, and a summary of trial results rather than treatment advice.

## Related Conf42 talks

- [Combatting Antibiotic Resistance in UTI Treatment: Phase 3 Insights on Sulopenem vs. Ciprofloxacin](https://www.conf42.com/DevOps_2025_Karthik_Akinapelli_antibiotic_treatment_resistance) by Karthik Akinapelli at Conf42 DevOps 2025.
- [AI-Powered Clinical Trials: Transforming Statistical Programming for Speed, Compliance, and Precision](https://www.conf42.com/Cloud_Native_2025_Vamsi_Upputuri_biotech_analysis_compliance) by Vamsi Upputuri at Conf42 Cloud Native 2025.
- [DevOps Pipelines for Clinical AI: Deploying Real-Time Sepsis Detection at Scale](https://www.conf42.com/DevOps_2026_Swapna_Chimanchodkar_clinical_healthcare_ai) by Swapna Chimanchodkar at Conf42 DevOps 2026.

[Watch Karthik Akinapelli's talk](https://www.conf42.com/Cloud_Native_2025_Karthik_Akinapelli_intelligence_computation_monitoring) from [Conf42 Cloud Native 2025](https://www.conf42.com/cloud2025).

[Watch the talk on YouTube](https://youtu.be/kKneZdbrHMs).

## Watch the talk

[Harnessing Cloud-Native AI for Real-Time Surveillance of Antibiotic Resistance: Insights from a Phase 3 UTI Treatment Trial](https://www.conf42.com/Cloud_Native_2025_Karthik_Akinapelli_intelligence_computation_monitoring) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
