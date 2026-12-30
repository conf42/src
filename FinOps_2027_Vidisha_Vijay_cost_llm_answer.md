# Stop Measuring Cost per Call: Cost per Correct Answer for LLM Systems

A talk at [Conf42 FinOps 2027](https://www.conf42.com/finops2027) by [Vidisha Vijay](https://www.conf42.com/speaker_Vidisha_Vijay) (Senior Data Scientist @ CVS Health), February 4 2027. Page: https://www.conf42.com/FinOps_2027_Vidisha_Vijay_cost_llm_answer

## Abstract

FinOps teams track LLM spend as cost per call or cost per million tokens. Those numbers are misleading. A cheap model that answers wrong half the time is not cheap, and an expensive model is sometimes the most cost efficient option once quality is counted.

This talk introduces cost per correct answer: a simple unit economics metric that combines token spend with eval results, so engineering and finance can compare LLM options on the same scale.

Using a public dataset and an open source RAG pipeline, we will:

* **Compute cost per correct answer** for several models and prompt configurations
* **See where the rankings flip:** cases where the "cheapest" option is actually the most expensive per useful result
* **Turn it into a decision rule** teams can use for model selection, prompt changes and budget reviews

You will leave with a metric you can start tracking this week and a small open source script to calculate it.

## How to cite this talk

Vidisha Vijay, "Stop Measuring Cost per Call: Cost per Correct Answer for LLM Systems", Conf42 FinOps 2027, February 4 2027. https://www.conf42.com/FinOps_2027_Vidisha_Vijay_cost_llm_answer
