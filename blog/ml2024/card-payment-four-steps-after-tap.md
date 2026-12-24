# Your card tap is four processes, and the last one is the hard part

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/ml2024/card-payment-four-steps-after-tap

In short: Michael A Johnson (Meta) at Conf42 Machine Learning 2024 on authorization, capture, settlement and reconciliation, and where ML fits in card payments

You tap, the terminal beeps, you walk off with your coffee. At Conf42 Machine Learning 2024, Michael A Johnson, Software Engineer at Meta, unpacked what happens after the beep: authorization, capture, settlement and reconciliation, five or six parties passing messages around, and a reconciliation step he rates as the most daunting part of the whole thing. Then he shows where machine learning earns its keep.

Johnson has worked in payments since 2014, at Meta, Adyen and Wise among others, starting at a company embedding EMV data into card chips. This is a clear explainer for engineers who are moving into payments or already in it and never got the full picture.

## Why should an ML engineer care about payments plumbing?

The numbers he opens with, for 2022: over 600 billion card transactions a year, $4.2 trillion in spending, and a $30 billion annual loss to fraud. That last figure is where most ML budgets in payments come from.

## Who is actually involved in a card payment?

The cast list: the payment card (physical or virtual, with its 16 to 18 digit primary account number, the PAN), the cardholder, the issuing bank, the card scheme or network (Visa, Mastercard, American Express, China UnionPay), the merchant, the acquiring bank that processes payments for the merchant and usually supplies the terminals, and an optional payment gateway or processor, mostly for online payments.

## What happens between the tap and the money?

From the customer's side it's tap, maybe a PIN or 3DS, approved or declined. Behind it:

- **Authorization**: the merchant sends the request to the acquirer, which routes it to the right network from the leading PAN digits. The network uses the first six digits, the BIN (or IIN), to find the issuer. The issuer checks balance, fraud and limits, freezes the funds and the approval travels back the same way.
- **Capture**: no money has moved yet. Usually once a day, sometimes two or three days later, the merchant sends a batch to the acquirer, which splits it per network; the network splits it again per issuer, and each issuer matches every capture record to a transaction it authorized. This is why your banking app shows pending versus completed, or an available balance below the booked one.
- **Settlement**: the issuer moves the actual money, via the scheme or directly to the acquirer, which then pays the merchant.
- **Reconciliation**: making the money in and the money out agree, across authorizations, reversals, chargebacks, fees and multi-currency transactions settled in another currency.

"Reconciliation, as far as I'm concerned, is, like, the most difficult, the most daunting part of this whole process," Michael A Johnson said at Conf42 Machine Learning 2024. Authorization needs speed; everything after it is back-end work that can be computationally heavy.

## Why does a fuel pump make reconciliation hard?

Pre-authorization. In countries where you tap before you fill up, the pump authorizes, say, 100 pounds, you buy 60 pounds of fuel, and the capture arrives for 60. The issuer has to know it's the same transaction. Hotels do the same with damage deposits. And the clock is running: capture too late, within the seven to 15 day window he cites for pre-authorizations and authorizations, and the transaction is reversed and the money goes back, even if the guest already slept in the bed.

## Where does machine learning come in?

Four places:

- **Fraud detection and prevention**: issuers, networks and acquirers all run fraud systems, and models that keep learning new tactics make them more effective.
- **Discrepancy detection**: not fraud, just the many things that go wrong across authorization, capture, settlement and reconciliation, flagged for a human before a human would have found them.
- **Predictive analysis for treasury**: a global issuer settles in pounds, dollars, Swedish krona and more, and has to hold liquidity in each. Models can narrow down how much to hold per currency, given rates and volatility.
- **Customer experience**: personalised authentication methods, rewards and promotions, plus credit scoring and risk management.

The challenges are the ones you'd expect in a regulated industry: data privacy and security ("where there's money, there's tendency for fraud"), compliance with GDPR and PCI, and models that introduce bias against certain groups, which need monitoring.

## Who should watch

Engineers joining a payments team, ML engineers about to build fraud or reconciliation models without knowing the flow underneath, and anyone who has wondered why a hotel charge sits pending for days. The ML section is a survey; the payment lifecycle walkthrough is the reason to press play.

## Related Conf42 talks

- Sandeep Katuri on [fraud detection in digital payments](https://www.conf42.com/Cloud_Native_2025_Sandeep_Katuri_fraud_detection_digital_payments_security) at Conf42 Cloud Native 2025.
- Adhikar Babu on [a product manager's take on AI-fication in fintech](https://www.conf42.com/Machine_Learning_2024_Adhikar_Babu_product_manager_aification) at Conf42 Machine Learning 2024.
- Jaya Chand Bandi on [migrating payment platforms](https://www.conf42.com/Feature_Flags_2026_Jaya_Chand_Bandi_migration_payment_platforms) at Conf42 Feature Flags 2026.

[Watch Michael A Johnson's talk](https://www.conf42.com/Machine_Learning_2024_Michael_A_Johnson_card_payments_lifecycle)

[Watch the talk on YouTube](https://youtu.be/v5ukDRFwfb8).

## Watch the talk

[Card Payments Lifecycle Explained](https://www.conf42.com/Machine_Learning_2024_Michael_A_Johnson_card_payments_lifecycle) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
