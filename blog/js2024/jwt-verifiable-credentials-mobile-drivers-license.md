# Your mobile driver's license is a JWT with a better lawyer

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/jwt-verifiable-credentials-mobile-drivers-license

In short: Rizel Scarlett (TBD, Block) at Conf42 JavaScript 2024 on how verifiable credentials, signed as JSON Web Tokens, power mobile driver's licenses

The token in your app's `Authorization: Bearer` header and the driver's license in a phone wallet are closer relatives than they look. At Conf42 JavaScript 2024, Rizel Scarlett, Staff Developer Advocate at TBD (a Block company), explained verifiable credentials, the W3C standard behind mobile driver's licenses, and showed that many of them are simply signed JSON Web Tokens, then built one live with TBD's Web5 credentials SDK.

The framing device is buying wine online and forgetting your ID while the delivery driver waits. Her boss, Angie Jones, actually did the grown-up version: she bought alcohol online by showing a mobile driver's license on her phone, and the technology behind that license is a verifiable credential.

## What is a JWT, and can you tamper with it?

A quick refresher first. Rizel Scarlett said at Conf42 JavaScript 2024 that "JWT or JSON Web Token is a secure way to share information between two parties online." Three dot-separated parts: a header (token type and algorithm), a payload (the data), and a signature that verifies the data wasn't changed on the way.

Then the quiz: tamper proof or tamper evident? She pastes an EdDSA-signed token into JWT.io, Auth0's decoder, and starts editing the payload to rename "Alice Smith". The decoded data turns into garbage characters. You can change a JWT; you just can't do it without it telling on you. Tamper evident, which is exactly the property an ID needs.

## Verifiable credentials are digital paper

The W3C, the standards body Sir Tim Berners-Lee helped form, has working groups on digital identity, and one of their outputs is verifiable credentials: digital proofs of specific facts about people, organisations or entities. Think digital versions of an ID, a degree, a driver's license or a health insurance card, stored in the same phone wallet as your boarding pass. In her words, "many of them are just cryptographically signed JSON web tokens"; others use CBOR, depending on the issuer and purpose.

The flow has three roles. The issuer is a trusted organisation (the DMV, a passport office, a university) that creates and signs the credential. The holder is who it's about. The verifier is whoever asks for proof. In the bar example, the DMV issues a credential saying you're over 21, signs it into a JWT, you store it on your phone, and the bartender scans it while programmatic checks run: expired? trusted issuer? over 21? The bartender might only see a check mark.

## Why not just show the plastic card?

Selective disclosure. Her illustration is Joe from Netflix's You working as a bouncer and memorising your home address. The bar doesn't need your address or even your full name. "They just need to know that we are truly over the age of 21." A verifiable credential can reveal only the fields the verifier asks for; her example passport credential shares name, date of birth and gender, and withholds the rest.

There is a durability argument too. If your university shuts down after a natural disaster, a signed diploma credential on your phone still proves you graduated, with nobody left to phone.

## Where else is this showing up?

Beyond booze: pharmacies trading stock with each other and proving the medicine, the pharmacist and the pharmacy are legitimate; the Content Authenticity Initiative (Adobe, Nikon, Sony, Microsoft and others) attaching provenance to images in an age of AI-generated content; a native tribe establishing identity for businesses in special economic zones; and the European Digital Identity Wallet, which aims to let every resident, citizen and business store documents on their phone by 2026. The challenges she names are standardisation and interoperability, and educating the public on why any of this is better.

## The live build

The demo creates a decentralised identifier, calls `VerifiableCredential.create` with a type, issuer, subject, expiry and data (a self-signed workshop attendee credential for Conf42 JavaScript 2024), signs it with the DID to get a JWT, decodes it on JWT.io to prove the data is really in there, and presents it. Her closing point: "None of this is something new." The pieces are JWTs and public-key signatures you already use; the experience is what's new.

## Who should watch

Web developers who know JWTs from auth and want the identity-wallet side of the story, and anyone curious what actually happens when a phone gets scanned at a counter. It is an introduction with a short demo, not a tour of DID methods or the cryptography underneath.

## Related Conf42 talks

- Mohammad Shahbaz Alam on [securing Go APIs with decentralised identity tokens](https://www.conf42.com/Golang_2021_Mohammad_Shahbaz_Alam_API_authorization) at Conf42 Golang 2021.
- Gabriel Liechtman Manor on [building authorization with Node.js](https://www.conf42.com/JavaScript_2023_Gabriel_Liechtman_Manor_building_auth_nodejs) at Conf42 JavaScript 2023.
- Sairam Durgaraju on [FIDO2 and WebAuthn for passwordless authentication](https://www.conf42.com/Python_2025_Sairam_Durgaraju_fido2_webauthn).

[Watch Rizel Scarlett's talk](https://www.conf42.com/JavaScript_2024_Rizel_Scarlett_56_jsonwebtokens_mobile_security)

[Watch the talk on YouTube](https://youtu.be/4lfxK00yAjQ).

## Watch the talk

[No Wallet, No Problem: How JSON Web Tokens Define the Future of Mobile Driver's License](https://www.conf42.com/JavaScript_2024_Rizel_Scarlett_56_jsonwebtokens_mobile_security) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
