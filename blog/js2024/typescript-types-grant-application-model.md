# TypeScript changes nothing at runtime, which is exactly the point

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/typescript-types-grant-application-model

In short: Kacper Szewczyk (RST Software Master) at Conf42 JavaScript 2024 on TypeScript developer experience - Omit vs Pick, template literal types, type guards, DeepNullable

Most new languages promise faster code, better memory use or nicer concurrency. TypeScript promises none of that: compile it away and you get the same JavaScript, the same memory, the same app. At Conf42 JavaScript 2024, Kacper Szewczyk, React Native Developer at RST Software Master, argues that this is the whole point. TypeScript exists for developer experience, and he proves it by typing a scientific grant application system with `Omit`, `Pick`, template literal types, type guards and a four-line `DeepNullable`.

## Why did TypeScript happen at all?

He opens with a story from Microsoft in 2008. A team of C# developers is told their new project needs JavaScript in the browser. Their answer: we'll do it, without writing a line of JavaScript. Enter Script#, which translated C# classes into JavaScript functions.

It worked, sort of. Their tests covered C# code that never ran in production; what shipped was whatever the translator produced, so every release needed manual testing of the generated JavaScript, and bugs were safer to patch in the output than in the translator. The team's real complaint about JavaScript turned out to be narrow: they couldn't be sure what a function would accept or return, something the C# compiler checks before anything runs. Add that to JavaScript and they could live with it. TypeScript 0.8 went public in 2012.

"The type itself was created to improve developer experience," Kacper Szewczyk said at Conf42 JavaScript 2024, adding that it was made for the love of developers, or for the hate of JavaScript.

## Base types are dummies; derive from the real one

The demo domain is a grant application: an applicant, an application number, attachments and approval steps (in Europe, at least a formal review and a final review). Applicants come in three shapes: a private person with a social security number, a private person without one who gives a birth date instead, and a company with a name and a tax ID.

Making every field optional loses the rule that at least one of them must be filled. Three explicit types repeat five fields. The classic DRY fix, a `BaseApplicant` intersected into each, bothers him: it's a type that doesn't exist in the business, and unlike an abstract class in C# or Java, nothing stops someone from creating one except not exporting it.

His alternative treats the common case, `PrivateApplicant` with an SSN, as the source of truth:

- `PrivateApplicantWithoutSSN = Omit<PrivateApplicant, 'SSN'> & { birthDate: Date }`: follows the base type automatically, which is what you want for a near-twin.
- `CompanyApplicant = Pick<PrivateApplicant, 'firstName' | 'lastName' | 'email' | 'phoneNumber' | 'address'> & { companyName; taxId }`: an explicit list, so when `firstName` and `lastName` become `fullName`, the compiler stops you here and you decide by hand.

`Omit` where change should flow through, `Pick` where you want control. That's the most reusable idea in the talk.

## Regex in the type system

Application numbers look like `AB123456/2021`. A template literal type, `${ApplicationTypeCodes}${number}/${ApplicationYear}`, with unions for the codes and the years 2020-2024, turns the format into a compile-time validator: write 2025 or drop the digits and the editor flags it. "TypeScript has regex included in their language, and that's beautiful," he said. He then generates the years with a recursive `ComputeRange<N>` type that builds a tuple until its length hits N, and warns it has limits: push the range too high and the compiler errors out.

## Upload versus download shapes

Attachments are different on the way in (a `File` in a multipart request) and out (a `fileUrl`). One payload type plus `Pick` derives the other. Template literals name the keys (`Attachment 0` to `Attachment 4`), `Record` turns the list into an object you can look up by name instead of iterating an array, and `Partial` handles applications that don't need every attachment.

## Guards, readonly and drafts

- **Type guards**: `isObjectWithKey` checks for a non-null object, `isPrivateApplicant` checks for the `SSN` property, and TypeScript narrows the type inside the `if` and in the `else`. Run guards on API responses locally and a renamed backend field shows up as an error in minutes.
- **`Readonly`** for a submitted application, so a reviewer's function can only touch verification date, status and verifier.
- **Drafts**: grant forms take days, so users save half-finished ones. `Nullable<T> = T | null` and a recursive `DeepNullable` make every field in the tree optional in four lines. Swap `null` for `undefined` to avoid writing out all the nulls.

## Who should watch

Developers who use TypeScript daily but stop at interfaces and unions. The grant domain is concrete enough that every utility type earns its place. His two takeaways: use the advanced types the language already ships, and use type guards for safe, fast checks.

## Related Conf42 talks

- Joe Zhou on [end-to-end type safety across the full stack](https://www.conf42.com/JavaScript_2024_Joe_Zhou_76_typesafety_fullstack) at Conf42 JavaScript 2024.
- Aleksandr Guzenko on [architectural debt and Feature-Sliced Design](https://www.conf42.com/JavaScript_2024_Aleksandr_Guzenko_3_architecturaldebt_featuresliceddesign_cleancode) at Conf42 JavaScript 2024.
- Chris Ng on [tackling code quality to zero lint failures](https://www.conf42.com/JavaScript_2023_Chris_Ng_zero_lint_failures_tackling_codequality_challenges) at Conf42 JavaScript 2023.

[Watch Kacper Szewczyk's talk](https://www.conf42.com/JavaScript_2024_Kacper_Szewczyk_31_typescript_developerexperience_improvement)

[Watch the talk on YouTube](https://youtu.be/wSyLmDjMG84).

## Watch the talk

[How typescript improves Developer Experience](https://www.conf42.com/JavaScript_2024_Kacper_Szewczyk_31_typescript_developerexperience_improvement) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
