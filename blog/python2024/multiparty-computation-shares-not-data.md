# Multi-party computation lets two banks score a client without sharing data

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/python2024/multiparty-computation-shares-not-data

In short: Petr Emelianov (Bloomtech) at Conf42 Python 2024 on secure multi-party computation, from secret-shared addition to private credit scoring.

Encryption keeps thieves out; it does nothing about the well-meaning company that just wants your data. At Conf42 Python 2024, Petr Emelianov, CEO of Bloomtech, introduced secure multi-party computation (MPC), the family of protocols that lets several parties compute a result together while each one learns nothing but that result, and worked through the arithmetic with numbers small enough to check in your head.

It's an introduction with real maths, not a product pitch: secret sharing, addition, multiplication, and the security caveats that separate a classroom protocol from one you'd ship.

## Security and privacy are not the same problem

Petr Emelianov said at Conf42 Python 2024: "The point is that the security measures protect your data from being stolen. It protects you from bad guys." Privacy is wider, because most of the people who want your data are not bad guys; they want to build better services.

He makes it concrete with Bob. A stolen credit card is a classic security incident with a clear playbook: block the card in the banking app, done within ten minutes. Bob's annual income leaking is milder but stickier, because the targeted promotions and ads don't stop even after his income changes. His face is the worst case, since it logs him into his phone, pays for his coffee and gets him through airport gates. "Bob can easily block his bank card. He can even change his annual income. But it's really hard to change one's face."

The IBM Cost of a Data Breach figures on his slides show the trend: the average cost of a breach rose from $3.62 million in 2017 to $4.45 million in 2023, and the cost per record from $141 to $165. His diagnosis: "We have created a lot of brilliant security measures, but ended up with data security without data privacy."

## How do you add numbers nobody can see?

MPC rests on secret sharing. Split a secret into random numbers that sum to it; any single share is meaningless, and even all shares but one reveal nothing.

Bob holds 3, Alice 6, Mallory 1, and they want the total. Bob splits his 3 into 2, minus 5 and 6, keeps the 2 and sends one share to each friend; Alice and Mallory do the same with theirs. Each person adds up the shares they hold (Bob gets 0, Alice minus 3, Mallory 13), they swap those partial sums, and everyone arrives at 10. Nobody learns anyone else's input.

## Multiplication takes three servers and a rectangle

Multiplying is harder. He uses replicated secret sharing with three servers that are assumed not to collude, possibly run by different organisations or cloud providers. Bob splits 3 into 1, 4 and minus 2 and gives each server two of the three shares, so no single server can reconstruct the secret but any two could. Alice does the same with 6.

The intuition is geometric: the area of an a-by-b rectangle equals the sum of the nine smaller rectangles you get by cutting each side into three. Each server computes the pieces it can, and the pieces add up to 18. Because some pieces could be computed by more than one server, simply exchanging them could leak data, so each server's result is treated as a private input and fed back through the addition protocol. Chain enough additions and multiplications and you get real functions without ever revealing an intermediate value.

## From toy arithmetic to credit scores

A linear regression is just additions and multiplications. Picture two banks whose client data is protected by banking secrecy laws, and a third party holding trained regression weights. Run the regression under MPC across three servers and the banks get an accurate credit score while neither reveals its data and the model owner keeps the weights private. He calls the example a bit toyish, but says Bloomtech solves similar tasks every day.

## What does MPC cost you?

The price is infrastructure beyond what ordinary computing needs, protocol complexity (real protocols are much harder than these examples), and overhead: one arithmetic operation turns into many messages over comparatively slow networks. Then there are the four security considerations on his list:

- **Randomness**: cryptography needs cryptographically secure random number generators, and he warns that "using simple generators like one from the Python standard library can be completely insecure."
- **Modular arithmetic**: real protocols work over finite algebraic structures such as cyclic groups, not unbounded integers.
- **Malicious parties**: the protocol must hold up even if someone deliberately deviates from it.
- **Collusion**: two servers in the multiplication example could combine shares and recover every secret; more complex protocols reduce that risk.

To experiment, he recommends Meta's CrypTen library, as a playground rather than for production. His conclusion compares MPC with the alternatives: it reveals only the final result, unlike federated learning; it is less resource-hungry than homomorphic encryption, more practical than differential privacy, and runs in software on commodity hardware rather than depending on enclaves like Intel SGX.

## Related Conf42 talks

- Justin Patriquin on [protecting sensitive data and machine learning models](https://www.conf42.com/Python_2023_Justin_Patriquin_sensitive_data_machine_learning_models).
- Pratik Thantharate on [the privacy predicament of data-hungry language models](https://www.conf42.com/Machine_Learning_2024_Pratik_Thantharate_privacy_predicament_datahungry).
- Natalia Grybovska on [building privacy-aware infrastructure](https://www.conf42.com/Platform_Engineering_2024_Natalia_Grybovska_privacy_aware_infrastructure).

[Watch Petr Emelianov's talk](https://www.conf42.com/Python_2024_Petr_Emelianov_nextgeneration_multiparty_computation)

[Watch the talk on YouTube](https://youtu.be/_h4IhB6KCHs).

## Watch the talk

[Next-Generation PeT: Exploring the Future of Multi-Party Computation Software](https://www.conf42.com/Python_2024_Petr_Emelianov_nextgeneration_multiparty_computation) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
