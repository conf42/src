# Rebuilding a desktop-only loan application for phones

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/mobile-first-loan-portal-salesforce

In short: Ravi Chandra Chinta of Temple View Capital at Conf42 Cloud Native 2025 on moving a desktop-only loan application to a mobile-first Salesforce portal.

If 40% of your borrowers can't finish a loan application on their phone, the problem isn't the borrowers. At Conf42 Cloud Native 2025, Ravi Chandra Chinta, Principal Salesforce Developer and Architect at Temple View Capital, told the story of replacing a desktop-only loan application with a responsive borrower portal on Salesforce Experience Cloud, and the numbers the lender tracked before and after.

It's a product case study more than an architecture talk: what was broken, which features fixed it, and how the team kept measuring. Useful if you build customer-facing portals in a regulated industry, where every abandoned form is a lost customer.

## The desktop-only tax

Ravi opens with the before picture. The legacy system only worked on desktop, and 40% of borrowers couldn't complete applications on mobile. Timeouts and compatibility issues drove a 65% increase in support tickets and added two and a half hours to completing an application. And 58% of users abandoned midway, often in the middle of complex forms.

Anyone who has tried to upload a bank statement through a desktop form on a phone will recognise every one of those numbers.

## One portal, three screen sizes

The fix was a fully responsive portal for iOS and Android phones, tablets and desktop, each with a role. Phones got a touch-optimised interface for applying on the go. Tablets suited reviewing and filling out applications. Desktop kept the advanced tools for detailed reviews and document management. Built on Experience Cloud and the Lightning platform, it was one codebase serving all three.

Four features did most of the work: real-time document uploads with automatic validation so incomplete submissions get caught early, e-signature integration (which Ravi credits with cutting closing time by 80%), personalised dashboards showing loan status and outstanding tasks, and in-app messaging with loan officers to replace email and phone tag.

## What changed, by the numbers

Ravi reports a 30% gain in processing speed for the underwriting team, application time for borrowers dropping from 25 to 15 minutes, 95% fewer system errors through better error handling and automated testing, and a 60% increase in mobile completion rates. Support calls about technical issues fell 40%, freeing the support team for harder cases, and customer satisfaction rose 35%. Going paperless removed over 100,000 pages a year.

A couple of figures shift between slides (one gives the old application time as 45 minutes, another as 25), so read them as the direction of travel rather than audit-grade benchmarks. The direction is unambiguous.

## Ask, iterate, test on real devices

The lessons section is the most portable. Surveys and interviews showed 78% of users ranked mobile access as their priority, which settled arguments about scope. The team shipped five major UI revisions based on borrower feedback, and tested across many devices with thousands of users before calling it done. After launch they used Einstein Analytics in Salesforce to track completion patterns and navigation, find drop-off points (cutting abandonment by 45%) and watch load times. The mobile-first cycle (design for phones first, test across devices, optimise from real usage data) reflects that 76% of their borrowers arrive on mobile.

## Who should watch

Salesforce developers and architects building Experience Cloud portals, and product teams in lending or insurance whose funnels leak on mobile. If you're after cloud-native infrastructure detail, this isn't that talk; it's about the user journey and how to measure it.

## Related Conf42 talks

- [Ankur Mehra on loan valuation pipelines](https://www.conf42.com/MLOps_2026_Ankur_Mehra_loan_valuation_pipelines), what happens to a loan after the borrower clicks submit.
- [Srinivas Allam on banking modernization in fintech](https://www.conf42.com/Golang_2025_Srinivas_Allam_banking_modernization_fintech), the back-end side of retiring legacy financial systems.
- [Jaymin Sutarwala on a CRM migration to Salesforce](https://www.conf42.com/Feature_Flags_2026_Jaymin_Sutarwala_crm_migration_salesforce), another team's route onto the same platform.

[Watch Ravi Chandra Chinta's talk](https://www.conf42.com/Cloud_Native_2025_Ravi_Chandra_Chinta_loans_engagement_mobilefirst)

[Watch the talk on YouTube](https://youtu.be/F7lP07KXytI).

## Watch the talk

[Transforming Borrower Engagement with a Mobile-First Loan Application Platform](https://www.conf42.com/Cloud_Native_2025_Ravi_Chandra_Chinta_loans_engagement_mobilefirst) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
