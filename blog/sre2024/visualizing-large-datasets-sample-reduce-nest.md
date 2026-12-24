# Too much data for one chart? Sample it, shrink it, then nest it

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/visualizing-large-datasets-sample-reduce-nest

In short: Serter Kazim Solak (Yapı Kredi) at Conf42 SRE 2024 on visualising large, complex datasets with sampling, dimensionality reduction and interactive charts

A chart of ten million points shows you a blob. Serter Kazim Solak, Head of Data Warehouse and Data Mining Development at Yapı Kredi, used his Conf42 SRE 2024 talk to cover how to make large, complex datasets readable: pick the right chart type, make it interactive, and shrink the data first with sampling, aggregation, dimensionality reduction and clustering, then show structure with hierarchical views.

It is an introductory survey rather than a tooling demo: no specific library or product appears, and the abstract's promise of pipelines and model tuning doesn't really feature. What it does offer is a compact checklist for anyone whose dashboards have outgrown a single line chart.

## Why visualise at all?

Solak lists five benefits: complex information becomes easier to understand, visuals are more engaging and memorable than raw tables, they cross language and expertise barriers, interactive views give faster insight than traditional analysis, and they tell a story. That last one he ranks as the most important. "Visualization helps convey the story behind the data," Solak said at Conf42 SRE 2024.

The chart menu is the familiar one: pie charts and histograms, line and area charts, scatter plots and bubble charts, Gantt charts and heat maps, network and tree diagrams.

## What does interactivity buy you?

His case for interactive visualisation is that it lets people explore rather than just read. In practice that means:

- **Highlighting** key points by changing colour, size, shape or opacity, and adding annotations, labels and tooltips for context.
- **Focus** by zooming, panning and filtering out noise.
- **Filtering and selecting** categories, data points or time windows.
- **Drill-down and drill-up** between detailed records and higher-level summaries.
- **Sorting and ranking** by value, frequency or name to spot top performers and outliers.
- **Exploratory analysis**, where users change the view and parameters to test hypotheses and find hidden patterns.

For SRE readers, that list doubles as a decent spec for an incident dashboard.

## How do you visualise a dataset that's too big?

This is the core of the talk, a multi-phase approach in four parts.

**Sampling and aggregation.** Random sampling works when the population is homogeneous; stratified sampling splits the population into groups (by age or location, say) and samples each so every subgroup is represented. Then aggregate the sample into summary statistics such as averages and counts, which cuts the computational cost while keeping the trends.

**Data reduction and summarisation.** Reduce the number of variables with dimensionality reduction (principal component analysis is his example) or with feature selection, which can be supervised or unsupervised depending on whether it uses a target variable. Then summarise with medians, standard deviations, percentiles, histograms and box plots, which also expose outliers.

**Clustering and dimensionality reduction.** Clustering groups similar points, such as customers with similar buying behaviour, with k-means, hierarchical or density-based algorithms depending on the data. Projecting high-dimensional data down to two or three dimensions makes it plottable.

**Hierarchical and nested visualisations.** Treemaps, dendrograms, nested pie and bar charts show data at several levels of granularity and support drilling down through the hierarchy.

## Best practices, in order

His four rules: know your audience and match their expertise; choose the visualisation that carries your message, considering data type and what the audience already understands; tell a story with a clear narrative flow; and simplify, with clear labels and annotations and nothing extra. His closing takeaways compress it further: clear data for good information, storytelling, a goal behind every function, and the right visual metaphor.

## Who should watch

Data engineers and analysts building their first dashboards over large tables, and SREs who want a quick refresher on why their 400-series time-series panel is unreadable. Experienced visualisation practitioners will find it basic.

## Related Conf42 talks

- Robert Hodges on [monitoring with open source analytics and visualisation](https://www.conf42.com/DevSecOps_2023_Robert_Hodges_monitoring_open_source_analytics_visualization).
- Erwin de Keijzer on [GitOps dashboards with Perses](https://www.conf42.com/Kube_Native_2024_Erwin_de_Keijzer_gitops_perses_dashboard_visualization).
- Mark Needham on [a real-time analytics dashboard with Streamlit, Apache Pinot and Kafka](https://www.conf42.com/Python_2022_Mark_Needham_realtime_analytics_dashboard_streamlit_apache_pinot_apache_kafka).

[Watch Serter Kazim Solak's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Serter_Kazim_Solak_visualization_techniques_datasets)

[Watch the talk on YouTube](https://youtu.be/Exx3BOZz8MM).

## Watch the talk

[Advanced Visualization Techniques for Complex Data Sets](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Serter_Kazim_Solak_visualization_techniques_datasets) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
