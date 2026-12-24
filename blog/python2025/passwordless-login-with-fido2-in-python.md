# Passwordless login with FIDO2 and WebAuthn in a Flask app

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/passwordless-login-with-fido2-in-python

In short: Sairam Durgaraju of Evernorth Health Services at Conf42 Python 2025 on building FIDO2 and WebAuthn passwordless authentication with Python.

The safest password is the one your server never stores. At Conf42 Python 2025, [Sairam Durgaraju](https://www.conf42.com/Python_2025_Sairam_Durgaraju_fido2_webauthn), Architecture Senior Advisor at Evernorth Health Services, explained how FIDO2 and WebAuthn replace passwords with public-key cryptography and showed the shape of a Python backend that registers devices and authenticates users with them.

It is a compact introduction, about the length of a coffee break: the protocol first, then a Flask implementation, then testing, troubleshooting and best practices. A good first talk on the topic if you have been meaning to add passkey-style login and want the moving parts named.

## What FIDO2 actually is

FIDO2, short for Fast Identity Online 2, is an open standard from the FIDO Alliance. Durgaraju splits it into two pieces. WebAuthn is the browser API that lets a site request passwordless authentication. CTAP, the Client to Authenticator Protocol, defines how external authenticators such as security keys talk to the browser. Together they let a phone, laptop or hardware key prove who you are without a shared secret crossing the wire.

## Register once, sign challenges forever

The flow has two halves. During registration, the user's authenticator (a security key, a phone, a laptop with biometrics) generates a key pair. The public key goes to the server; the private key never leaves the device. During authentication, the server sends a challenge, the device signs it with the private key after a fingerprint, face or PIN check, and the server verifies the signature with the stored public key. Match, and the user is in.

The security win follows directly: there is nothing reusable to phish or leak from the database. A stolen public key is about as useful to an attacker as a stolen padlock.

## The Python side

The prerequisites he lists are modest: Python 3.7 or later, Flask or FastAPI for the backend, and the `fido2` library. The code he walks through imports Flask and the FIDO2 server classes, including the relying-party entity, then exposes a registration endpoint that captures the user's device information and public key and an authentication endpoint that verifies the signed challenge. He notes the same pattern works with the managed WebAuthn and FIDO2 offerings of the major cloud providers.

Testing is pleasantly low-tech: run the Flask server, hit the register and authenticate endpoints with curl or Postman, then try a real YubiKey or Titan key in Chrome, Edge, Firefox or Safari. WebAuthn also works with Windows Hello, Mac and Android biometrics, and with USB, NFC and Bluetooth keys. For debugging he points to webauthn.io, which shows the requests and responses.

## When it breaks, and how to run it well

His troubleshooting list covers the usual suspects. Security key not detected: check the device supports CTAP. Invalid credentials: the key may not have registered properly, so retry registration. Browser problems: confirm WebAuthn is enabled.

Best practices round it off: validate authenticators through attestation and the FIDO Metadata Service, log authentication failures, and ship those logs to your SIEM with alerts on unusual patterns. He also suggests combining WebAuthn with OTP as an extra factor for higher-risk flows. He ties the motivation to compliance as well, citing NIST, GDPR and HIPAA as pressures pushing organisations toward stronger authentication.

## Who should watch

Python web developers and security engineers planning a passwordless rollout who want the protocol and the server responsibilities explained in plain terms. Identity specialists who already run WebAuthn in production will not find new material.

## Related Conf42 talks

- [Identity Federation: Enhancing Digital Security and Efficiency Through Single Sign-On in DevSecOps](https://www.conf42.com/DevSecOps_2024_Mahesh_Vankayala_identity_federation_security) by Mahesh Vankayala at Conf42 DevSecOps 2024.
- [Go-Powered Identity Orchestration: Building High-Performance Security Microservices for Multi-Cloud Environments](https://www.conf42.com/Golang_2025_Aditi_Mallesh_identity_security_microservices) by Aditi Mallesh at Conf42 Golang 2025.
- [Securing Real Time Mobile Analytics: Identity Binding and Low Latency Authorization](https://www.conf42.com/DevSecOps_2026_Ashwin_Kumar_mobile_authorization_identity) by Ashwin Kumar at Conf42 DevSecOps 2026.

[Watch Sairam Durgaraju's talk](https://www.conf42.com/Python_2025_Sairam_Durgaraju_fido2_webauthn) or the [YouTube recording](https://youtu.be/hxmFNUuu8qg).

## Watch the talk

[Python for Passwordless Authentication: Implementing FIDO2 and WebAuthn for a Secure Future](https://www.conf42.com/Python_2025_Sairam_Durgaraju_fido2_webauthn) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
