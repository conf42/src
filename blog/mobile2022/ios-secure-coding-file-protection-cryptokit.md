# iOS gives you the Secure Enclave; the rest of the app is on you

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/mobile2022/ios-secure-coding-file-protection-cryptokit

In short: Julio Cesar Fernandez Munoz (Apple Coding Academy) at Conf42 Mobile 2022 on how iOS security works and what developers must add with CryptoKit

The iPhone's hardware security is excellent, and it still does not protect the JSON file your app writes to disk. At Conf42 Mobile 2022, Julio Cesar Fernandez Munoz, Swift Developer Evangelist and podcaster at Apple Coding Academy, walked from the history of iOS security to the code a developer has to write: file protection classes, hashing and encryption with CryptoKit, and the easy leaks through app snapshots and backups.

Roughly half background, half Swift code you can lift into a project.

## How did iPhone security get here?

He starts with Darwin, the BSD-based kernel under every Apple OS, then goes back to the first iPhone, which was far less secure than the phones of 2022. No third-party apps (the official answer was web apps), but code signing from day one: only code signed by Apple would run. A crypto coprocessor held two AES keys burned into the chip, a global GID key and a per-device UID key. Everything else was weak by modern standards: the passcode sat in the keychain unhashed, so clearing that record opened the phone to anyone; the keychain was an SQLite database where only password items were encrypted, all with one key; and the file system was not encrypted at all.

The modern picture rests on the Secure Enclave, introduced with the A7: a black box that encrypts and decrypts on request, holds Touch ID and Face ID data, and never lets keys leave the chip, with a unique key per file. On top sit entitlements controlling access to things like iCloud, ASLR, and execute-never memory pages so injected code cannot run.

## What does App Transport Security force on you?

All networking goes through URLSession, so Alamofire and AFNetworking are wrappers around it. ATS has required modern TLS, strong certificate keys and forward-secret key agreement since the end of 2016, with narrow exceptions such as localhost while debugging.

## Which file protection class should you use?

This is the most practical section. There are four classes:

- **None**: no encryption beyond the file system being mounted.
- **Complete until first user authentication**: the default. Encrypted until the first passcode entry after boot, then readable even while the phone is locked, which is what music, podcasts, Bluetooth and location need.
- **Complete unless open**: encrypted when locked, except files already open, which are encrypted once the process closes them. Good for background uploads and downloads.
- **Complete**: encrypted and unreadable whenever the device is locked. His choice for most data.

In code, that is a write with the atomic option (write to a temporary file, then move it into place) plus complete file protection.

## What should you never store in plain files?

Anything sensitive. JSON, plists, Core Data and SQLite are all readable by anyone who gets at the files. Audit what the app stores before writing it, keep some data only on the server or in memory, use the system containers (keychain, HealthKit) where they exist, and encrypt local databases. Realm takes an encryption key; with Core Data you build a transparent encryption layer yourself. Even enum raw values in a sensitive data set should not be readable strings.

## How do you hash and encrypt with CryptoKit?

Three building blocks, all in a few lines:

- **Random bytes** from `SecRandomCopyBytes` into a byte array, turned into `Data`: cryptographically secure random numbers to use as keys.
- **Password hashing** with HMAC-SHA256 and a symmetric key, stored as Base64, and validated by recomputing the authentication code, never by decrypting.
- **Encryption** with AES-GCM (or ChaCha20, the other algorithm he recommends), which gives confidentiality and integrity together and parallelises well. Seal the data with a key and authenticating data, store the combined sealed box, and open it later with the same pair. RC4 and 3DES are out.

## What about screenshots and backups?

When an app goes to the background, iOS snapshots its last screen for the app switcher. In SwiftUI, the `privacySensitive` modifier blurs a view in that state; in UIKit, observe the will-resign-active notification, cover the screen with a blank view controller, and dismiss it on did-become-active. And mark key files as excluded from backup through their URL resource values, because an unencrypted iTunes backup is the easy way into an app's files.

## Is any of this enough?

No device is ever 100% secure, he says, and patching fast is the only defence against zero-days. His closing advice is to wrap these practices in your own Swift package and reuse it, keep third-party libraries updated, or skip them and go native. Julio Cesar Fernandez Munoz said at Conf42 Mobile 2022: "we don't know who is behind a third party library and we are relying on their good faith and good security practice blindly."

## Who should watch?

iOS developers who store anything sensitive on the device and have never chosen a file protection class on purpose. Security engineers will know the theory; the CryptoKit and snapshot code is the reason to watch.

## Related Conf42 talks

- Sheshananda Reddy Kandula on [mobile security automation](https://www.conf42.com/DevOps_2025_Sheshananda_Reddy_Kandula_mobile_security_automation) at Conf42 DevOps 2025.
- Rizel Scarlett on [JSON web tokens and mobile security](https://www.conf42.com/JavaScript_2024_Rizel_Scarlett_56_jsonwebtokens_mobile_security) at Conf42 JavaScript 2024.
- Pawel Lopusinski on [obscure Swift](https://www.conf42.com/Mobile_2022_Pawel_Lopusinski_obscure_swift), also at Conf42 Mobile 2022.

[Watch Julio Cesar Fernandez Munoz's talk](https://www.conf42.com/Mobile_2022_Julio_Cesar_Fernandez_Munoz_secure_coding)

[Watch the talk on YouTube](https://youtu.be/9TMor_Yqypw).

## Watch the talk

[Secure coding in iOS](https://www.conf42.com/Mobile_2022_Julio_Cesar_Fernandez_Munoz_secure_coding) at Conf42 Mobile 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
