# Four small models for the four big headaches of omnichannel retail

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/ml2024/four-ml-models-for-omnichannel-retail

In short: Jubin Thomas (Signet Jewelers) at Conf42 Machine Learning 2024 on using ARIMA, random forests, KNN and Q-learning for order fulfillment

A product gathering dust on one store's shelf while the same item is sold out two towns over is an inventory visibility problem, and Jubin Thomas, Technical Architect at Signet Jewelers, thinks a handful of classic machine learning models can fix a good chunk of it. At [Conf42 Machine Learning 2024](https://www.conf42.com/Machine_Learning_2024_Jubin_Thomas_ecommerce_omni_channel_optimization) he walks through four omnichannel fulfillment problems and attaches a model to each: ARIMA for sales forecasting, a random forest plus k-nearest neighbours for sourcing and delivery dates, another random forest for stock levels, and Q-learning for routing.

Fair warning on scope: this is a tour with toy data. Every use case runs on a made-up Company A with about 10,000 records, and he says so up front.

## What problem is an order management system failing to solve?

Thomas has 14 years in supply chain and retail, mostly on IBM Sterling Commerce, one of the two big order management vendors alongside Manhattan. These systems take an order from a store, website, mobile app, kiosk or call centre and deliver it wherever the customer chose, governed by piles of fulfillment and orchestration rules. What they don't give you is a live picture of where stock actually sits.

"In a non AI world, it is very hard for a retailer to have that kind of inventory visibility," Jubin Thomas said at Conf42 Machine Learning 2024. The second problem is suboptimal sourcing: shipping from the wrong node, which costs money, carbon and customers.

## Can ARIMA still win a forecasting bake-off?

On his small dataset, yes. He builds a sales forecast from transaction date, quantity and price, and compares three Python time series models: ARIMA, SARIMAX and exponential smoothing. Auto ARIMA picks the (p, d, q) parameters for him and lands on (5, 0, 1). On the 20-row test set ARIMA came out ahead with a mean absolute error of 1.8 units, with the other two higher. The broader point he stresses is the loop: feed the model daily sales, refit, adjust parameters, repeat, because a forecast that stops learning starts lying.

He is also clear that real retail training data runs into the millions of records, so treat the numbers as a worked example rather than a benchmark.

## Why does the estimated delivery date matter so much?

The delivery date on a product page is usually a stack of lead-time buffers: store to carrier, carrier to door. Pad it too much and people leave; he cites an e-commerce article claiming 47% of shoppers abandon a cart when that date misses their expectations.

His fix trains a random forest regressor (100 estimators, random state 42) and a k-nearest-neighbours classifier (five neighbours) on historical delivery data: customer zip, store zip, shipping option and whether fulfillment succeeded. Ask for 100 units with standard shipping and it finds a store holding 110 and predicts a date about six days out; switch to overnight and the date becomes the next day; drop the quantity to ten and it picks a store 2.4 miles away. Ask for more than any store holds and it says there is no available inventory nearby, which is the correct answer and more honest than many storefronts.

## How do you decide how much stock to keep?

The third demo is a small Flask app over a random forest trained on product data: product ID, unit cost, revenue, day of week, holiday flag, expected delivery days. Feed it a known product and it predicts an inventory level close to the training value; bump revenue and the recommended stock rises from 23 to 41. Running the same input twice gives the same answer, which he uses to explain what that random state of 42 is for.

## Is Q-learning overkill for warehouse routing?

For the finale he uses Q-learning, which he calls "one of the simplest reinforcement learning algorithm", to find a route from North Carolina to New York across a graph of East Coast states, tuning gamma, alpha and epsilon and letting the reward matrix do the work. The path it finds runs up the coast through Virginia, Washington DC, Delaware, Pennsylvania and New Jersey, which matches what a map would tell you. Scaled up, the same idea picks fulfillment centres.

## Who should watch

Retail and supply chain engineers who know their order management system inside out and want a first map of where ML could plug in. Data scientists who already ship demand forecasts won't find new techniques here; the value is in seeing which retail pain maps to which model.

## Related Conf42 talks

- Jubin Thomas came back a year later on [forecasting for supply chains](https://www.conf42.com/Machine_Learning_2025_Jubin_Thomas_forecasting_supply_chain) at Conf42 Machine Learning 2025.
- Ancilia Dmello on [forecasting inventory in retail](https://www.conf42.com/Machine_Learning_2026_Ancilia_Dmello_forecasting_inventory_retail) at Conf42 Machine Learning 2026.
- Pawel Skrzypek and Anna Warno on [time series forecasting methods](https://www.conf42.com/Machine_Learning_2021_Pawel_Skrzypek_Anna_Warno_Time_Series_Forecasting_Methods) at Conf42 Machine Learning 2021.

[Watch the talk on YouTube](https://youtu.be/uZlH4cKGyVI).

## Watch the talk

[Ecommerce OMNI Channel optimization using AI](https://www.conf42.com/Machine_Learning_2024_Jubin_Thomas_ecommerce_omni_channel_optimization) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
