# One DITA source, many partner brands, no copy-paste docs

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/one-dita-source-many-partner-brands

In short: RingCentral's Rakesh Konda at Conf42 Machine Learning 2025 on co-branded documentation with DITA, AEM Guides, key maps and DITAVAL filters.

When AT&T and Vodafone both resell your product under different names, with different feature sets, your documentation team either copies everything or gets clever. Rakesh Konda, Engineering Team Lead at RingCentral, showed the clever route at Conf42 Machine Learning 2025: a single-source DITA content system on Adobe Experience Manager Guides that rebrands and filters itself per partner and publishes to web, PDF and JSON without duplicating source.

This is a documentation-architecture talk rather than an ML one, and it is upfront about that. If you have ever maintained a fork of the user guide for one customer, keep reading.

## How docs sprawl happens

Konda describes the usual mess: organisations acquire products, each arrives with its own content system and publishing process, tribal knowledge fills the gaps, and every partner wants their own name, logo, screenshots, support contacts and feature subset. Each new partner multiplies the work. Channels add more: website, chatbot, mobile app, PDF, each with its own format.

His prescription is a single source of truth with modular, reusable content blocks, automated brand controls and multi-channel publishing. When picking a platform, he looks for structure, scalability, omnichannel output and a short learning curve for new authors, and AEM Guides with native DITA support is his choice.

## Three mechanisms do the work

The middle of the talk is the useful part, because it names the moving pieces:

- **Key maps** swap product names and assets per partner. His example: partner A calls the product Smart Meet, partner B calls it Global Connect, and each has its own key map defining the product name, logo, UI screenshots and support contact. The topics reference the key; publishing resolves it.
- **Conditional attributes and DITAVAL files** control which content appears for which audience. Tag a section with a feature or audience attribute, then include or exclude it per brand in a DITAVAL file. Features one partner lacks simply vanish from their output.
- **Output presets** tie it together: one preset per partner and channel, each linking the right DITAVAL and key map, so producing a partner's PDF or HTML is one click.

Content then assembles like Lego: modular topics combine into maps that become user guides or troubleshooting docs, with AEM providing version control underneath. Platform differences (Android versus iOS) fit the same filtering model as partner differences.

## The payoff

Konda reports faster time to market, lower error rates and easier partner onboarding from teams that adopt this model, with branding consistent and updates reflected everywhere at once. He doesn't give hard numbers, so judge it on the mechanism, which is sound and widely used in technical publishing.

## Who should watch

Technical writers, docs engineers and anyone building documentation pipelines for white-label or partner products. Engineers who have only seen Markdown docs-as-code will find the DITA vocabulary (key maps, DITAVAL, presets) a useful addition to their toolkit.

## Related Conf42 talks

- Bhanu Gogula on [migrating content from Salesforce to AEM Guides](https://www.conf42.com/Incident_Management_2024_Bhanu_Gogula_11_data_salesforce_aem).
- Bhanu Gogula on [optimising AEM performance with single-page apps](https://www.conf42.com/JavaScript_2024_Bhanu_Gogula_aem_performance_single_page_app).
- Tomas Fernandez (Semaphore) on [technical writing as a career in the age of AI](https://www.conf42.com/DevSecOps_2023_Tomas_Fernandez_technical_writing_ai_career_path).

[Watch Rakesh Konda's talk](https://www.conf42.com/Machine_Learning_2025_Rakesh_Konda_dynamic_rebranding_dita)

[Watch the talk on YouTube](https://youtu.be/zhvk33VO1mY).

## Watch the talk

[Dynamic Rebranding in DITA: Scaling Content for Co-Branded Experiences](https://www.conf42.com/Machine_Learning_2025_Rakesh_Konda_dynamic_rebranding_dita) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
