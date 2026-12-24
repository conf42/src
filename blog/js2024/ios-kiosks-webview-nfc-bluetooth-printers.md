# An iPad, a WKWebView and a Zebra printer make a shipping kiosk

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/js2024/ios-kiosks-webview-nfc-bluetooth-printers

In short: Sai Krishna Paladugu (Fedex) at Conf42 JavaScript 2024 on contactless iOS kiosks: WKWebView, NFC and Apple Pay, Bluetooth printers and MDM

A self-service kiosk is mostly an iPad with a job. At Conf42 JavaScript 2024, Sai Krishna Paladugu, iOS Mobile Specialist at Fedex, walked through the parts that turn one into a shipping-store kiosk: a WKWebView that loads the existing web app inside a native container, NFC and Apple Pay at checkout, Bluetooth to reach the receipt and label printer, QR and barcode scanning, and MDM to keep a fleet of them alive without sending anyone to the store.

It is an overview talk, built from the stack he works on. The abstract mentions a 30% cut in transaction times; the talk itself doesn't come back to that figure, so treat it as a tour of the building blocks rather than a measured case study.

## Why put JavaScript inside a native iOS app?

Because the web team already built the features. The JavaScript angle of the talk is the WebView bridge: create an Xcode project, add a `WKWebView` to the view controller, import WebKit, load a page with a `URLRequest`, and optionally enable JavaScript and register a `WKScriptMessageHandler` so the page can post messages back to Swift. His demo URL was the Conf42 JavaScript 2024 page itself, which is a nice touch.

"this web view is more helpful when your primary application, is a web application where you want to use the same features into your application," Sai Krishna Paladugu said at Conf42 JavaScript 2024. The native shell then handles what a browser can't: payments, printers and the camera.

## Which hardware does a contactless kiosk need?

He goes through the pieces in the order a customer meets them:

- **NFC and Apple Pay.** Payment uses Apple's own frameworks; the app passes the sensitive payment token at the end of the shipment, with Face ID or Touch ID on the customer's phone as the extra check. No team member needed at the till.
- **Bluetooth.** In the shipping kiosk, BLE is how the iPad discovers and connects to a Zebra printer for receipts and shipping labels. The same proximity idea covers automatic check-ins in hotels and clinics.
- **QR codes and barcodes.** The built-in camera works, but third-party scan guns are faster and more accurate, and easy to integrate. Either way, a scan produces a string, the string goes to the backend, and the response gets printed or shown to the customer.

## Who keeps a hundred kiosks updated?

Not the store staff. The most practical section is about Mobile Device Management. Apps get installed and updated from the MDM console, iOS updates are handled centrally, and when a device stops responding the team looks it up by location ID and serial number, checks its logs, and reboots it remotely. Devices are tracked as they go online and offline, so a support ticket can often be closed before anyone drives out to the store.

He also covers custom kiosk apps wired to CRM, ERP and loyalty systems (swipe a membership card, see your points), and the usual industries: retail self-checkout, patient check-in in healthcare, boarding passes in transport and hotel check-in.

## Who should watch?

Web developers who have been asked to put the company web app on an iPad in the lobby, and iOS developers who want a checklist of the integrations a kiosk project will need. Expect a short, high-level walk-through with a WebView code sample, not a detailed guide to payment certification or Bluetooth pairing quirks.

## Related Conf42 talks

- Rizel Scarlett on [JSON Web Tokens and mobile security](https://www.conf42.com/JavaScript_2024_Rizel_Scarlett_56_jsonwebtokens_mobile_security) at Conf42 JavaScript 2024.
- Ivan Besarab on [iOS background modes](https://www.conf42.com/Mobile_2022_Ivan_Besarab_iOS_background_modes_timeframes_availability) at Conf42 Mobile 2022.
- Lucas Cesar Nogueira Fonseca on [shipping app updates without going through the stores](https://www.conf42.com/Mobile_2022_Lucas_Cesar_Nogueira_Fonseca_update_apps_perform_rollouts_no_going_through_stores__singl) at Conf42 Mobile 2022.

[Watch Sai Krishna Paladugu's talk](https://www.conf42.com/JavaScript_2024_Sai_Krishna_Paladugu_59_selfservicekiosks_ios)

[Watch the talk on YouTube](https://youtu.be/ECztxZlRGr4).

## Watch the talk

[Revolutionizing Self-Service Kiosks with JavaScript and iOS: A Data-Driven Approach to Contactless Interactions](https://www.conf42.com/JavaScript_2024_Sai_Krishna_Paladugu_59_selfservicekiosks_ios) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
