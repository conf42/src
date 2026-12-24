# What a mobile-first rebuild did for a lender's loan portal

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/mobile-first-loan-portal-temple-view

In short: Ravi Chandra Chinta of Temple View Capital at Conf42 Python 2025 on replacing a legacy loan application flow with a mobile-first borrower portal.

When most of your mobile visitors quit a loan application halfway, the problem is not your marketing. At Conf42 Python 2025, [Ravi Chandra Chinta](https://www.conf42.com/Python_2025_Ravi_Chandra_Chinta_loan_mobile_portal), Principal Salesforce Developer and Architect at Temple View Capital, told the story of rebuilding a lender's borrower experience as a responsive, mobile-first portal, and what changed in the numbers afterwards.

It is a short case study told from the product and architecture side. The stack is Salesforce-centred (MuleSoft and Agentforce come up by name), and Python is not discussed in the recording, so watch it for the transformation story rather than for code.

## The legacy portal was leaking borrowers

Chinta lists three pain points. Performance was inconsistent, which frustrated users and hurt conversion. Mobile accessibility was poor: he describes a 60 percent abandonment rate among mobile users, the digitally native customers the lender most wanted. And outdated infrastructure produced complex workflows that made applying harder than it needed to be.

## Three pillars of the rebuild

The new portal rests on three ideas:

- **An adaptive interface** that works equally well on phone, tablet and desktop.
- **A streamlined application** with intelligent document processing through MuleSoft's IDP tool and secure e-signatures, so borrowers stop emailing PDFs of payslips.
- **A loan management hub**: a real-time dashboard giving borrowers visibility and control over their loans after they apply.

Underneath, the design principles are mobile-first layout, user-centred design that adapts to preferences, and a backbone of cloud infrastructure, APIs and multi-factor authentication.

## What changed

The results section is where the talk earns its slot. Chinta reports that average application time fell from 25 minutes to under 15, support call volume dropped by 40 percent, and customer satisfaction scores rose by 35 percent. Later slides add larger figures for processing time, loan approvals and operating costs; the talk does not break down how each was measured, so the application-time and support-call numbers are the most concrete ones to take away.

## Lessons that travel

His lessons are the transferable part. Use data on real borrower behaviour to decide what to optimise. Communicate clearly, with real-time status updates, because confident borrowers make fewer application errors. Keep a continuous feedback loop so the portal follows borrower expectations instead of the original spec.

Looking ahead, he describes three directions the team was exploring: an AI chatbot for round-the-clock guidance through complex steps, voice-driven loan applications for accessibility, and blockchain-backed loan records for transparency and fraud reduction. He frames all three as future work, not shipped features. He also ties the work to financial inclusion: a simpler mobile flow reaches borrowers that a desktop-only process quietly excluded.

## Who should watch

Product engineers and architects at lenders or other regulated businesses who are planning a front-end modernisation and want a compact before-and-after story. Engineers looking for implementation detail will want his longer Cloud Native session on the same platform.

## Related Conf42 talks

- [Transforming Borrower Engagement with a Mobile-First Loan Application Platform](https://www.conf42.com/Cloud_Native_2025_Ravi_Chandra_Chinta_loans_engagement_mobilefirst), Chinta's talk on the same project at Conf42 Cloud Native 2025.
- [Building Agentic AI Platforms: Lessons from Autonomous Mortgage Processing at Scale](https://www.conf42.com/Platform_Engineering_2025_Naganarendar_Chitturi_mortgage_autonomous_lessons) by Naganarendar Chitturi at Conf42 Platform Engineering 2025.
- [Building Resilient MLOps Pipelines for Illiquid Loan Portfolio Valuation](https://www.conf42.com/MLOps_2026_Ankur_Mehra_loan_valuation_pipelines) by Ankur Mehra at Conf42 MLOps 2026.

[Watch Ravi Chandra Chinta's talk](https://www.conf42.com/Python_2025_Ravi_Chandra_Chinta_loan_mobile_portal) or the [YouTube recording](https://youtu.be/orodWcDYrb0).

## Watch the talk

[Transforming Loan Applications with a Mobile-First Borrower Portal](https://www.conf42.com/Python_2025_Ravi_Chandra_Chinta_loan_mobile_portal) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
