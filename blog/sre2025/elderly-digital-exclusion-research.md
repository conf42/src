# Who gets left offline? Digital exclusion among older adults

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/sre2025/elderly-digital-exclusion-research

In short: Rinku Mohan of Bettercoach at Conf42 SRE 2025 on research comparing digital exclusion of older adults across ten countries, and what drives it.

Every system we keep reliable assumes someone can actually use it. At Conf42 Site Reliability Engineering (SRE) 2025, Rinku Mohan, Senior Software Engineer at Bettercoach, presented research on how many older adults are digitally excluded, why, and how that changes between richer and poorer countries. The gap she found is wide: in her data, 11% of older adults in the United Kingdom were digitally excluded, against 91% in India.

This sat in the event's accessibility track, and it is a research talk rather than an engineering one. The abstract mentions tools like SSO; the talk itself spends its time on the study and its policy recommendations, so come for the evidence, not for an implementation.

## The study

Rinku compared five high-income countries (the United Kingdom, Germany, Austria, France and Estonia) with five lower and middle-income ones (India, Mexico, Brazil, Bulgaria and Romania), using ageing survey data from 2019 to 2023. The analysis combined principal component analysis to find the main drivers, chi-square tests to see whether exclusion tracks country type and age group, and ANOVA to compare life satisfaction and self-rated health between included and excluded people.

The context slide is sobering on its own. Internet use drops sharply in the older age bands, and old-age dependency ratios in most of the countries studied sit above 50 older people per 100 working-age adults (India is lower, at 37).

## Three drivers, not one

The factor analysis points to three groups of causes:

- **Socioeconomic**: country type, education and marital status. People without a partner (single, divorced or widowed) were more likely to be excluded everywhere, and the gap was wider in middle-income countries.
- **Health**: physical and health conditions are real barriers, which argues for folding digital literacy into healthcare support.
- **Age-related limitations**: the case for age-friendly design and accessibility improvements.

Among the high-income group, Estonia and France had the highest exclusion rates at around 30%. Among middle-income countries, Mexico had the lowest at 33%. The chi-square results confirm a strong association between country type and exclusion, with older groups in middle-income countries hit hardest.

## Why engineers should care

The consequences she lists are the ones product teams create without noticing: reduced access to essential services, social connection and banking. When a bank, a clinic or a government service goes digital-only, the excluded users are no longer counted in your error rate. They just stop showing up. Rinku also found that digitally included people reported better health ratings than excluded people in every country except Mexico.

Her recommendations are aimed at policymakers and organisations: expand digital literacy programs (she points to Austria's Digital Seniors among the promising ones) into remote areas, make devices and internet access affordable, focus on the most excluded groups, and back community-based and public-private efforts. She also calls for longitudinal studies to measure whether interventions work.

## Who should watch

Product engineers, designers and accessibility advocates who need data to argue for inclusive design, and anyone building services that are quietly becoming digital-only. Infrastructure-focused SREs looking for operational detail can skip this one.

## Related Conf42 talks

- [Victoria Nduka on making accessibility observable as a fifth golden signal](https://www.conf42.com/Observability_2026_Victoria_Nduka_accessibility_slos_goldensignals), which brings accessibility into SLOs.
- [Gian Wild on why security and accessibility can be friends](https://www.conf42.com/DevOps_2026_Gian_Wild_accessibility_security_inclusion).
- [Vignesh Kuppa Amarnath on AI-powered cognitive support for digital accessibility](https://www.conf42.com/Machine_Learning_2025_Vignesh_Kuppa_Amarnath_accessibility_support_cognitive).

[Watch Rinku Mohan's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Rinku_Mohan_ensuring_sustainable_digital)

[Watch the talk on YouTube](https://youtu.be/cRtnJMuCYy8).

## Watch the talk

[Ensuring Sustainable Digital Inclusion for Elderly Users](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Rinku_Mohan_ensuring_sustainable_digital) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
