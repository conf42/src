# Use prompts to write the forecasting scaffolding, not the forecast

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/prompts-that-write-forecasting-scripts

In short: Sijo Valayakkad Manikandan (Nike) at Conf42 Prompt Engineering 2024 on chain-of-thought, tree-of-thought and self-refine prompts for retail forecasting code.

Nobody asks ChatGPT for next quarter's T-shirt demand and ships the number. At Conf42 Prompt Engineering 2024, [Sijo Valayakkad Manikandan](https://www.conf42.com/Prompt_Engineering_2024_Sijo_Valayakkad_Manikandan_retail_forecasting_ai) of Nike, a data scientist focused on forecasting at scale, showed the useful version: tightly specified prompts that make an LLM write the SARIMA baseline, the feature pipeline and the EDA plots, so the data scientist spends the time on judgement instead of pandas boilerplate.

The abstract promises lessons from Amazon and Kroger; the talk itself is a practitioner's prompt cookbook, which is arguably more useful.

## Why is retail forecasting hard in the first place?

He starts with the value chain. A T-shirt might travel from a plant in China by road to a port, by ship to Europe, by truck to a distribution centre, through another warehouse and on to a store or your doorstep. Every hop adds uncertainty, and the product has to be designed and manufactured long before anyone knows whether grey with an abstract print is still trending.

Then the horizon changes the question entirely:

- **24+ months**: product design, contracts, strategy.
- **3 to 24 months**: assortment planning, space optimisation, sales and operations planning.
- **3 to 12 weeks**: workforce, capacity, inventory allocation, distribution centre replenishment.
- **1 to 3 weeks**: allocation, clear-outs, discounts.

Add granularity (one product in one store is far noisier than a region), fragmented data from IoT and payment devices, and COVID-19, which he calls an eye-opening moment that pushed retailers towards real-time forecasting.

## Which prompting techniques fit forecasting?

Three, each with a worked prompt:

- **Chain of thought** breaks the job into steps: prepare the data, explore and evaluate models, finish with evaluation on the test set, and list the key considerations at each step.
- **Tree of thought**, his favourite, asks for three approaches (traditional, machine learning, hybrid), each with steps, advantages and limitations, and a recommendation. The model's answer for large seasonal retail data was a hybrid: ARIMA for trend and seasonality, XGBoost on the residuals.
- **Self-refine** asks it to build a SARIMA model, score it with MAPE, critique it and fix it. The expected critique is the one every retail forecaster has written: seasonality captured, holiday peaks underestimated. The fix is adjusting seasonal parameters or adding an exogenous holiday indicator.

That last loop is just how data scientists work anyway: baseline, experiment, evaluate, repeat. The prompt makes the model walk it.

## What does a good forecasting prompt look like?

Closed, not open-ended. His proof-of-concept prompt names everything: time-based indexing, missing values, outlier detection, parameter search by grid search or AIC minimisation, an 80/20 train/test split, MSE and MAPE, actual-versus-forecast plots, residual diagnostics, a report on stationarity and autocorrelation, and the libraries (pandas, statsmodels, matplotlib). His data transformation prompt gives the exact column names of his dataset so the output pastes straight in. The EDA prompt asks for Plotly charts, STL decomposition and Z-score anomaly flags.

The point of all that detail is keeping the model on rails. "There is a lot of information that's given to the AI model So that it doesn't hallucinate," Sijo Valayakkad Manikandan said at Conf42 Prompt Engineering 2024, adding that "it is still your job to provide these specific instructions so that AI models can easily generate them."

The most forward-looking example extracts sentiment from news headlines with spaCy or Transformers and runs Granger causality tests against stock prices, a stand-in for the retail version: a social media sentiment index feeding demand sensing.

## Where does it go wrong?

Vague prompts produce models that ignore seasonality or intervals. Generated deep learning models can be hard to interpret and debug. No model trained on limited data anticipates a pandemic. And the generated code won't handle missing values, irregular intervals or outliers unless you ask it to, so data problems slip through silently. His practical advice is to lean on LLMs hardest for exploratory analysis and visualisation, where mistakes are easy to spot.

## Who should watch

Data scientists and analysts building forecasting pipelines who want reusable prompts for the tedious parts. Experienced forecasters won't learn new statistics here; the value is the prompt patterns, which transfer to any time-series work.

## Related Conf42 talks

- Sijo Valayakkad Manikandan returned with [forecasting for retail resilience](https://www.conf42.com/Incident_Management_2024_Sijo_Valayakkad_Manikandan_43_forecasting_retail_resilience) at Conf42 Incident Management 2024.
- [Piotr Stepinski](https://www.conf42.com/Machine_Learning_2024_Piotr_Stepinski_forecasting_timeseries) on time-series forecasting at Conf42 Machine Learning 2024.
- [Harpreet Singh](https://www.conf42.com/Prompt_Engineering_2024_Harpreet_Singh_druglaunch_promotions_pharmaceutical) of Gilead Sciences on pharmaceutical launch analytics, from the same event.

[Watch the talk on YouTube](https://youtu.be/In4O0C0BTAk).

## Watch the talk

[Optimizing Retail Forecasting Through Advanced AI Models: The Role of Prompt Engineering](https://www.conf42.com/Prompt_Engineering_2024_Sijo_Valayakkad_Manikandan_retail_forecasting_ai) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
