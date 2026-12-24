# Copy-paste documentation is a bug - moving Salesforce articles to DITA

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/im2024/salesforce-articles-to-aem-guides-dita

In short: Bhanu Gogula at Conf42 Incident Management 2024 on a six-step automated pipeline that moves Salesforce articles into DITA topics in AEM Guides

If the same paragraph about a product feature lives in 400 knowledge base articles, the 401st edit is the one somebody forgets. At Conf42 Incident Management 2024, Bhanu Gogula, a full stack web engineer with more than 10 years of experience, walks through a six-step, mostly automated pipeline for moving articles out of Salesforce and into Adobe Experience Manager (AEM) Guides as structured DITA content, with validation at the end so the migration itself does not become the incident.

It is a practical, tool-by-tool talk with small Python snippets for each stage. Nobody is getting paged for a documentation migration, but the incident angle is real: broken links, missing images and lost metadata are what users report the week after a careless one.

## Why leave Salesforce for AEM Guides?

Salesforce is a strong CRM, Gogula says, but it lacks the tooling for complex content management. AEM Guides brings DITA support, structured authoring and multi-channel delivery.

The real argument is the content model. In linear documentation, "When the same content is needed in the other document or sections, it has to be copied again and again," Gogula said at Conf42 Incident Management 2024. Document A and document B both describe the same product feature, so every change has to be made twice, and twice becomes dozens as the library grows. A component content management system (CCMS) breaks content into topics, links them into documents through maps, and keeps each chunk in exactly one place. Update the topic, and every document that links it changes. It is DRY, applied to prose.

## The six steps

1. **Extract.** Selenium Wire drives the Salesforce articles pages and pulls the title, body and metadata of each article. In his words, it acts like a robot collecting the data, so nobody copy-pastes thousands of articles by hand.
2. **Create HTML pages.** Each article becomes its own small HTML file with title, content and metadata, an intermediate format before DITA.
3. **Clean and fix paths.** Rewrite relative paths so images and links resolve inside AEM, then run JTidy to fix malformed markup. Skip this and the conversion step chokes on someone's unclosed tag from years ago.
4. **Convert HTML to DITA.** Articles become DITA XML topics and maps.
5. **Upload.** The ACS Commons Asset Importer moves titles, body text, images and metadata into AEM Guides.
6. **Validate.** Check every article in AEM: does it render, do the links work, did the metadata land where it should. Anything broken gets fixed before the migration is declared done.

The snippets in the deck are deliberately minimal (a Selenium Wire loop, an f-string HTML template, a string-replace for paths, a DITA topic wrapper), more a sketch of the pipeline shape than production code. Fine for understanding; expect to add error handling and retries before you point it at a real org.

## What does DITA buy you afterwards?

Gogula spends a good part of the talk on the after-migration payoff. DITA content is typed (concept, task, reference topics, organised by maps), which keeps it findable and reusable. The DITA Open Toolkit publishes the same source to web pages, PDFs and mobile-friendly formats without rewriting anything.

His favourite benefit is rebranding. Change a logo or design style once and it applies everywhere. Rename a product mentioned in thousands of articles by changing one central variable in a key map instead of editing each article. Anyone who has grepped a docs repo for an old product name will feel this one.

## Who should watch

Teams moving a knowledge base off Salesforce, technical writers evaluating a CCMS, and engineers asked to script a content migration who want a sensible order of operations. If you already run DITA at scale, it will be familiar ground.

## Related Conf42 talks

- Rakesh Konda on [dynamic rebranding in DITA](https://www.conf42.com/Machine_Learning_2025_Rakesh_Konda_dynamic_rebranding_dita) at Conf42 Machine Learning 2025.
- Bhanu Gogula's own [AEM performance with single page applications](https://www.conf42.com/JavaScript_2024_Bhanu_Gogula_aem_performance_single_page_app) at Conf42 JavaScript 2024.
- Jaymin Sutarwala on [de-risking a legacy Salesforce CRM migration](https://www.conf42.com/Feature_Flags_2026_Jaymin_Sutarwala_crm_migration_salesforce) at Conf42 Feature Flags 2026.

[Watch Bhanu Gogula's talk](https://www.conf42.com/Incident_Management_2024_Bhanu_Gogula_11_data_salesforce_aem)

[Watch the talk on YouTube](https://youtu.be/kaVbTudUtT4).

## Watch the talk

[Data-Driven Incident Management: Streamlining Content Migration from Salesforce to AEM Guides](https://www.conf42.com/Incident_Management_2024_Bhanu_Gogula_11_data_salesforce_aem) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
