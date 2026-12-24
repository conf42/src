# The safest email attachment is the one you never attach

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/email-attachments-become-expiring-links

In short: Gaurav Mittal (ThermoFisher Scientific) at Conf42 Platform Engineering 2024 on replacing PII attachments with zipped, password-locked, expiring S3 links

Every company that emails customers their insurance documents, medical receipts or e-visas is one wrong forward away from leaking someone's PII. At Conf42 Platform Engineering 2024, Gaurav Mittal, a data science manager at ThermoFisher Scientific, shows a small, all-AWS pattern that takes the attachment out of the email entirely: password-protect the file, park it in S3, and send a pre-signed link that expires.

It is a short, practical talk with one architecture and one piece of code. No new product, no framework, just four building blocks most teams already have access to.

## What goes wrong with a plain attachment?

Mittal's scenario is the everyday one: an insurer sending a renter's insurance document, a hospital sending receipts, a country sending an e-visa that carries passport details. The risks he lists are man-in-the-middle interception, insecure email servers, and missing or inadequate encryption that lets anyone with access to the transmission read the attachment.

User education and antivirus help on the receiving end. His focus is the sender's side: what an organisation can do so that a misdirected email is useless to whoever receives it.

## Layer one: a password the customer already knows

The first layer is a password-protected zip built with pyminizip, an open-source Python library. Its compress call takes the source file, the destination, a password and a compression level.

The neat bit is the choice of password. Mittal suggests something only the recipient knows, such as their date of birth or the last four digits of their phone number. The fraudster who receives a mis-forwarded email cannot open it, and the legitimate customer is not emailing support for a password reset.

To run it in AWS Lambda, install the library locally with `pip install pyminizip -t .`, zip it, and upload it as a Lambda layer so the function's code can import it.

## Layer two: links that die on schedule

The second layer is access control through S3 pre-signed URLs, which grant time-limited access to an object without touching the bucket policy or handing out AWS credentials. How long a URL can live depends on what signed it:

- an IAM instance profile: up to 6 hours
- AWS Security Token Service: up to 36 hours
- an IAM user (Signature Version 4): up to 7 days

After that, the link simply stops working. Mittal's demo uses an IAM user to get the full seven days.

## Sending it with SES, politely

The email goes out through Amazon SES, which needs a verified sender identity and can send to verified or unverified recipients. The constraint he calls out is a sending rate of 40 emails per second, so his final code puts a one-second `time.sleep` between sends to stay clear of throttling. He notes that the right pacing depends on your own implementation.

The full flow fits in one Lambda: generate the CSV, compress it with a password, store it in S3, generate the pre-signed URL, send the email through SES.

## Why it beats attaching the file

Three wins, in his words and order. A wrong recipient lacks the password. The link has a time limit. And the email itself carries nothing: "if you look in the emails, there is no attachment," Mittal said at Conf42 Platform Engineering 2024. That last one also has a cost angle: attaching files from Lambda takes time, sending a URL does not, and Lambda bills for duration.

A fair caveat the talk does not dwell on: a password built from a birth date is guessable for anyone who knows the customer, and zip encryption strength varies by tool. Treat it as a strong improvement over a bare attachment, not as end-to-end encryption.

## Who should watch

Engineers at insurers, healthcare providers or any business that emails documents with PII, especially if those emails come out of a Lambda today. It is a quick watch and the pattern can be shipped in an afternoon.

## Related Conf42 talks

- Sharath Chandra Adupa on [protecting PII in cloud environments](https://www.conf42.com/Golang_2025_Sharath_Chandra_Adupa_security_pii_cloud) at Conf42 Golang 2025.
- Natalia Grybovska on [building privacy-aware infrastructure](https://www.conf42.com/Platform_Engineering_2024_Natalia_Grybovska_privacy_aware_infrastructure), the same event.
- Durgaprasad Budhwani on [serverless, scalable apps with gqlgen and AWS Lambda](https://www.conf42.com/Golang_2023_Durgaprasad_Budhwani_serverless_scalable__costeffective_apps_gqlgen_aws_lambda).

[Watch Gaurav Mittal's talk](https://www.conf42.com/Platform_Engineering_2024_Gaurav_Mittal_email_attachment_security)

[Watch the talk on YouTube](https://youtu.be/VWVP6PTq0SU).

## Watch the talk

[Implementing Email Attachment Security](https://www.conf42.com/Platform_Engineering_2024_Gaurav_Mittal_email_attachment_security) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
