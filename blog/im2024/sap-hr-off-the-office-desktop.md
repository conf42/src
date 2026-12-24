# Getting SAP HR off the office desktop and onto Fiori

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/im2024/sap-hr-off-the-office-desktop

In short: Lakshmi Gogula at Conf42 Incident Management 2024 on moving legacy SAP HR to Fiori for security, mobile access and forms that guide the user

Legacy SAP HR screens were built for a clerk at a desk in a world that still had Internet Explorer. At Conf42 Incident Management 2024, Lakshmi Gogula, an SAP specialist working across ABAP, Gateway OData, SAPUI5, Fiori and BTP, walks through migrating those HR processes to SAP Fiori: a responsive UI, tighter security, and forms that steer people away from the mistakes that end up as support tickets.

Set expectations: this is a structured overview of the migration's goals and building blocks, not a case study with metrics. The abstract mentions a 40% engagement boost and 35% fewer errors; the talk itself does not come back to those numbers, so treat them as the abstract's claim.

## What is actually wrong with legacy SAP HR?

Gogula lists four problems and then the bill they run up. Interfaces designed decades ago with little thought for the user, so people get lost and make errors. Slow processing in recruitment, onboarding and performance reviews. Security built for an era when it mattered less. And no mobile access. "HR systems that can be accessed only from an office desktop are no longer sufficient," Gogula said at Conf42 Incident Management 2024.

The business cost follows: lower employee engagement, slow hiring that pushes good candidates away, breach risk, and HR staff spending their days working around the system instead of with it. That last one, she notes, does not scale as the company grows.

## What does the migration aim for?

Three goals: security and compliance with industry standards, a modern responsive UI, and self-explanatory forms that cut training time.

On security she covers encryption of data in transit and at rest, multi-factor authentication, and role-based access control, so that only authorised staff can read or change a given type of HR data. Her reasoning for RBAC is blunt: not everyone needs to see the same level of information. That is also the hook for GDPR compliance, which she treats as non-negotiable for anyone holding personal data.

The responsive part is the obvious win: the same Fiori app on desktop, tablet and phone, so a manager in an off-site meeting can approve a leave request from their phone and an employee on the road can apply for leave without waiting to be back at a desk.

## Forms that ask only what matters

The most practical thread is form design. Fiori forms guide users through multi-step processes and only ask for what is relevant given earlier answers; her example is a benefits application that adapts to previous selections. Fewer fields, fewer wrong formats, fewer calls to HR.

Onboarding is the worked use case. HR starts the process in a few clicks, the new hire gets a welcome email pointing to a mobile-friendly portal, and documents, signed forms and training modules all happen there, without a visit to the office.

## What sits under the hood?

On the back end, Gogula names the tooling: object-oriented ABAP, dialog programming and remote function calls (RFCs) to speed up key HR processes and cut resource use; service-oriented architecture and web services to exchange data in real time with time management, benefits administration and external vendors, replacing manual re-keying.

Two smaller items close it out. Internet Explorer's end is a forcing function: Fiori runs in Chrome, Firefox and Microsoft Edge, which also future-proofs the HR front end. And with SAP Floor Plan Manager and Adobe Forms, her team built dynamic forms that adapt to input, plus a custom utility that automatically delegates workflow tasks when the primary department admin is away, so approvals do not stall because one person is on holiday. For the incident management crowd, that small utility is the most relatable idea in the talk: a single point of failure, removed.

## Who should watch

SAP teams planning a move off SAP GUI-era HR transactions, and IT leads who need a checklist of what a Fiori migration should cover. If you already run Fiori in production, you will know most of this.

## Related Conf42 talks

- Lakshmi Gogula's own [SAP HR employee self-service with SAPUI5 and JavaScript](https://www.conf42.com/JavaScript_2024_Lakshmi_Gogula_ess_sap_hr_sapui5) at Conf42 JavaScript 2024.
- Gopikrishna Yeturi on [SAP BW migration to AWS](https://www.conf42.com/Python_2025_Gopikrishna_Yeturi_sap_migration_performance) at Conf42 Python 2025.
- Rajkumar Chindanuru on [modernizing legacy applications](https://www.conf42.com/Golang_2025_Rajkumar_Chindanuru_legacy_modernization_strategies) at Conf42 Golang 2025.

[Watch Lakshmi Gogula's talk](https://www.conf42.com/Incident_Management_2024_Lakshmi_Gogula_22_sap_migrating_legacy)

[Watch the talk on YouTube](https://youtu.be/kPh-7k-D0qY).

## Watch the talk

[Digitalizing SAP HR: Migrating Legacy Systems to a Secure, Fiori-Based, User-Centric Experience](https://www.conf42.com/Incident_Management_2024_Lakshmi_Gogula_22_sap_migrating_legacy) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
