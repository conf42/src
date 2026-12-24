# The kiosk is an iPhone now - NFC, Bluetooth and QR for touch-free service

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/ios-contactless-kiosks-nfc-qr

In short: Sai Krishna Paladugu (FedEx) at Conf42 Internet of Things (IoT) 2024 on building contactless self-service kiosks on iOS with NFC, Bluetooth, QR and Apple Pay

The self-service kiosk you scanned a return label at was probably an iPad. Sai Krishna Paladugu, iOS Mobile Specialist at FedEx, used his Conf42 Internet of Things (IoT) 2024 talk to map out how iOS devices become contactless kiosks: NFC for tap-to-pay and tickets, Bluetooth for proximity, the camera for QR and barcodes, Apple Pay for payments, and a custom app tying it to the back office.

It is a broad survey of building blocks and use cases across retail, healthcare, transport and hospitality, not an architecture walkthrough. One note for readers of the abstract: the 30% cut in transaction times it mentions doesn't come up in the talk itself.

## The three ways a phone talks to a kiosk

**NFC** handles the moments that need a tap. Customers pay by holding an iPhone to the kiosk, present digital tickets for validation and access control at a cinema or an airport, and authenticate securely for personalised services.

**Bluetooth** gives proximity. A kiosk can check a user in automatically as they approach (a doctor's appointment, for instance), greet them by name based on their preferences, and push location-based offers. His example is a shopping mall where a shopper's iOS app surfaces promotions from the stores around them.

**QR and barcode scanning** follows a three-step flow he calls scan, process, respond: the camera reads the code, the kiosk software looks up the customer's data in the back end, and the kiosk shows information or completes the transaction. The example closest to his day job is a return shipment: a customer arrives with the retailer's QR code from an email, scans it, and the kiosk prints the label. "they don't need to print at their home," Sai Krishna Paladugu said at Conf42 Internet of Things (IoT) 2024.

## Payments and the custom app

Apple Pay is the payment layer he recommends, for three reasons: transactions are encrypted and tokenised, which protects card data and limits fraud; Face ID and Touch ID add biometric authentication; and Apple Pay is widely accepted across industries.

Around that sits a custom iOS app with a brand-specific interface, back-end integration with CRM and ERP systems for real-time data synchronisation, and multi-language support, such as switching to Spanish for a store whose customers mostly speak it. The point of a custom build, he argues, is that retail, shipping and air travel each want a different flow.

## Where the kiosks earn their keep

- **Retail**: product search against store inventory, barcode price and availability checks, and self-checkout with Apple Pay. With 150 customers and two or three staff in a store, he notes, kiosks take the questions people would otherwise queue to ask.
- **Healthcare**: digital check-in, appointment scheduling and bill payments, which cut waiting and paper. He points to the pandemic as the moment touch-free interactions became expected in clinics and labs.
- **Transportation**: check-in with a QR code, digital boarding passes stored on the device, real-time gate and departure changes, and self-service bag tags paid with Apple Pay.
- **Hospitality**: room keys issued to the wallet, a digital concierge for restaurant recommendations and bookings, and express checkout.

## What comes next

His outlook has three parts: AI for personalised and predictive interactions, which he says needs more research into what customers want and where the limits are; augmented reality for product demos and navigation; and deeper IoT integration, with kiosks and iOS devices tied into smart sensors, HVAC, lights and cameras.

## Who should watch

iOS developers asked to build a kiosk or point-of-service app, and product teams scoping contactless flows who want the menu of Apple technologies in one place. Engineers looking for kiosk hardening, offline modes or device management will need to look elsewhere.

## Related Conf42 talks

- Sai Krishna Paladugu's own [self-service kiosks with JavaScript and iOS](https://www.conf42.com/JavaScript_2024_Sai_Krishna_Paladugu_59_selfservicekiosks_ios) at Conf42 JavaScript 2024.
- Matteo Crippa (Intent) on [telemetry for mobile apps that talk to IoT devices](https://www.conf42.com/Internet_of_Things_IoT_2024_Matteo_Crippa_mobile_telemetry).
- Silpa Potluri (GoodLeap) on [IoT payment systems and microservices](https://www.conf42.com/Internet_of_Things_IoT_2025_Silpa_Potluri_payments_microservices_architecture) at Conf42 Internet of Things (IoT) 2025.

[Watch Sai Krishna Paladugu's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Sai_Krishna_Paladugu_kiosk_ios)

[Watch the talk on YouTube](https://youtu.be/fJuWXSpzWyc).

## Watch the talk

[Enhancing IoT-Enabled Self-Service Kiosks with iOS Devices: A Data-Driven Approach to Contactless Interactions](https://www.conf42.com/Internet_of_Things_IoT_2024_Sai_Krishna_Paladugu_kiosk_ios) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
