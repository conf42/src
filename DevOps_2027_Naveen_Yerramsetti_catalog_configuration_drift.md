# One Catalog, Every Channel: Ending Configuration Drift in Connected-Vehicle Commerce

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Naveen Yerramsetti](https://www.conf42.com/speaker_Naveen_Yerramsetti) (Senior Product Manager @ General Motors), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Naveen_Yerramsetti_catalog_configuration_drift

## Abstract

Every enterprise that sells through more than one channel meets the same operational problem: each channel keeps its own copy of product definitions, prices, and eligibility logic, and the copies drift apart. In connected-vehicle commerce the symptoms are easy to see. A feature is purchasable on the website but not in the vehicle, a price differs between an advisor screen and the mobile application, or a service is offered to a car whose hardware cannot support it. These are configuration drift and release coordination failures, and DevOps teams will recognize them immediately.

This session presents a decision-ready enterprise sales catalog: a single governed model from which every channel derives consistent answers about what can be sold, to whom, and at what price. Based on work at a global automaker serving advisor, eCommerce, in-vehicle, and mobile channels, it shows how to separate what a product is from how it is offered, using specifications, offerings, prices, and bundles in line with the TM Forum product catalog standard. Compatibility, eligibility, availability, dependency, and exclusion rules are held as governed data and evaluated by a shared decision service, instead of being rebuilt as code in every channel.

Attendees will see how common browse, validation, and configuration services let channels differ in presentation but not in logic, and how each offering can be governed, versioned, and launched once to every channel on the same date. The result is less duplicated logic, fewer inconsistencies in production, and a release process that business, engineering, and operations teams can all follow. Attendees will leave with a practical model for treating commercial configuration as a managed platform asset, and with an understanding of why a clean catalog is also the foundation for next-best-action personalization, since models can only recommend what the catalog says is valid to offer.

## How to cite this talk

Naveen Yerramsetti, "One Catalog, Every Channel: Ending Configuration Drift in Connected-Vehicle Commerce", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Naveen_Yerramsetti_catalog_configuration_drift
