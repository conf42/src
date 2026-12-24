# Three API layers to connect hospital systems without replacing them

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/mulesoft-api-led-connectivity-in-healthcare

In short: Venugopal Reddy Depa at Conf42 Cloud Native 2025 explains MuleSoft's system, process and experience APIs as a way to join fragmented healthcare systems.

Hospitals rarely get to throw away the systems they have, so the integration layer has to do the work. At Conf42 Cloud Native 2025, Venugopal Reddy Depa, senior application and integration developer at CRH Americas Materials, walked through MuleSoft's API-led connectivity model, with its system, process and experience layers, as a way to connect EHRs, labs, pharmacies and patient portals while leaving the legacy platforms in place.

Honest scope first: this is a talk about one vendor's integration approach, MuleSoft, applied to healthcare. It is heavy on outcome figures and light on implementation detail.

## The problem: data in eighteen places

Venugopal frames healthcare's integration pain in three parts. Data fragmentation, with a single hospital coordinating patient records across many EHR systems, so doctors rarely see the full picture. Legacy infrastructure, much of it 10 to 15 years old, never designed for real-time data. And regulatory compliance, where privacy and security rules delay projects and breaches are expensive.

The consequence he keeps returning to is clinical: test results delayed by disconnected systems, repeated tests, and decisions made without the full history.

## Three layers, three jobs

The core of the talk is the three-layer architecture:

- **System APIs** sit on top of the legacy platforms and expose their data in a standard form, so records from different hospitals, labs and pharmacies arrive in one shape. This is where you avoid a rip-and-replace.
- **Process APIs** orchestrate clinical workflows: lab results, prescriptions and treatment plans updated across systems, plus automated insurance claims, scheduling and prescription renewals.
- **Experience APIs** serve the data to people, with provider interfaces and patient portals for records, medications and appointments.

The useful idea is separation. Legacy quirks stay behind system APIs, business logic lives in process APIs, and front ends change without touching either. That holds for any integration platform, not just MuleSoft.

## From integration to personalised care

The middle of the talk links integration to personalised medicine: real-time patient data, AI-assisted imaging and genetic analysis, and clinical decision support that matches treatments and flags adverse drug reactions. The argument is that none of those models help if the lab, imaging and genetic data can't reach the same screen.

## The case study and its numbers

The case study is an unnamed large US healthcare network of 920 facilities serving 13.8 million patients a year. By the talk's account, deploying a new system across the network went from about 210 days to 58 days after moving to MuleSoft, with return on investment reached within 18 months. The talk and its abstract carry many more percentages on accuracy, savings and security. The network isn't named and the figures aren't sourced in the talk, so read them as the vendor-side case being made rather than independent benchmarks.

On security, the talk lists end-to-end encryption, data governance, role-based access control, monitoring of security events and automated HIPAA compliance checks.

## Who should watch

Integration engineers in healthcare evaluating MuleSoft or the API-led pattern, and architects who need language for a layered integration proposal. If you want FHIR resource mappings or Mule flows, this talk stays at the architecture level.

## Related Conf42 talks

- Gunjan Desai Rajendrakumar's [Platform Engineering for Healthcare Interoperability](https://www.conf42.com/Platform_Engineering_2025_Gunjan_Desai_Rajendrakumar_interoperability_exchange_fhir) covers FHIR-based data exchange.
- Geetha Sharanya Bolla's [Reimagining Healthcare Access with Data Integration and Microservices at Scale](https://www.conf42.com/Kube_Native_2025_Geetha_Sharanya_Bolla_healthcare_integration_scalable) takes the microservices route.
- Rakesh Kumar Yadav's [JavaScript AI Integration: Transforming Healthcare Operations](https://www.conf42.com/JavaScript_2025_Rakesh_Kumar_Yadav_integration_transforming_healthcare) looks at the application layer.

[Watch Venugopal Reddy Depa's talk](https://www.conf42.com/Cloud_Native_2025_Venugopal_Reddy_Depa_api_healthcare_interoperability)

[Watch the talk on YouTube](https://youtu.be/dM2uAnvnAoI).

## Watch the talk

[API-Led Healthcare Transformation: Enhancing Interoperability, Diagnostics & Personalized Medicine with MuleSoft](https://www.conf42.com/Cloud_Native_2025_Venugopal_Reddy_Depa_api_healthcare_interoperability) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
