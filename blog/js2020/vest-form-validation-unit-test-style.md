# Write form validation like unit tests, and keep it out of your components

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/js2020/vest-form-validation-unit-test-style

In short: Alush Evyatar (Facebook) at Conf42 JavaScript 2020 on Vest, which borrows Mocha and Jest syntax to keep form validation in its own testable suite

Form validation usually starts as three `if` statements in a change handler and ends as the part of the feature nobody dares refactor. At Conf42 JavaScript 2020, [Alush Evyatar](https://www.conf42.com/JavaScript_2020_Alush_Evyatar_form_validations_vest), Front End Developer at Facebook in Tel Aviv, presented Vest, his open-source library that writes validation the way you write unit tests: a suite of `test` calls with `enforce` assertions, living in its own file, with a narrow point of contact with your UI code.

First, the disclaimer he leads with: "Vest is not a Facebook project and it is not affiliate with Facebook," Alush Evyatar said at Conf42 JavaScript 2020.

## Why another validation library?

He asks the question himself, and answers it with the usual failure mode. Validation code ends up inside change handlers, components and feature logic, so as the form grows it becomes part of the spaghetti. It's hard to read, hard to test, hard to maintain, and a refactor of the feature usually means scrapping the validation and starting over. Vest's pitch is structure: borrow the syntax of Mocha or Jest, describe each field's rules as tests, and keep them separate from the feature.

## What does a Vest suite look like?

The demo is a React sign-up form, though he stresses it could be Angular, Vue or no framework. A new `validate.js` file exports `vest.create('user_form', ...)`, a suite that receives the form data. Inside, each `test` takes the field name and the message to show on failure, and the body uses `enforce` (Vest's version of `expect`), for example enforcing that the username is not empty, or longer than or equal to three characters.

Wiring it up takes very little. The change handler calls the suite with the next state; the component reads `res.getErrors('username')` and passes the messages to the input. A `classNames` helper maps valid, invalid and warning states to CSS classes, so fields go green or red without extra logic. From there he adds rules for password length, a password confirmation that has to match (and only runs once there is a password), and a terms-of-service checkbox enforced as truthy.

## The features that make it pleasant

- **Validate only what the user touched.** Without it, typing a username lights up every field in red. `vest.only(currentField)` runs just the tests for the field being edited.
- **Warnings that don't fail the form.** A test marked with `vest.warn()` lands in a separate basket: his example nudges users to add a number to a weak password, shown in orange, without blocking submission.
- **Async tests.** A test can return a promise; a rejection fails it. His mock server call rejects if the username is taken. The result's `done` callback fires once all async tests finish, which he uses to hide a loading spinner.
- **Skip the server when you already know.** `vest.draft()` exposes the intermediate result, so the async check runs only when the username has no other errors yet.
- **Memoise.** `test.memo` with a dependency array (the username) reuses an earlier result, so retyping a name you already checked doesn't hit the server again.

## How much code did it take?

"It took us about, I think, five lines of logic to add vest to our features," he said, plus a few lines to display the results. The rest is the suite itself, which you could change, test or move without touching the UI. That separation is the point: change the feature, or even the UI framework, and the validation code stays where it is.

He says he has used Vest in multiple production apps and was looking for contributors and feature ideas from the community.

## Who should watch

Front-end developers with a form that has outgrown inline validation, and anyone who likes the idea of validation rules readable as a spec. It's a live-coding talk, so it shows exactly how much glue the library needs. If your forms are a login box and nothing else, a few `if` statements are still fine.

## Related Conf42 talks

- Abdelrahman Awad on [Vue.js form validation with VeeValidate v4](https://www.conf42.com/JavaScript_2021_Abdelrahman_Awad_Vuejs_form_validation_veevalidate_v4).
- Austin Gil on [super-powered HTML forms](https://www.conf42.com/JavaScript_2021_Austin_Gil_Super_Powered_HTML_Forms).
- Andrew Knight on [visually testing components](https://www.conf42.com/JavaScript_2022_Andrew_Knight_visually_testing_components).

[Watch Alush Evyatar's talk](https://www.conf42.com/JavaScript_2020_Alush_Evyatar_form_validations_vest)

[Watch the talk on YouTube](https://youtu.be/mL9ocOBg2y4).

## Watch the talk

[It can't be this easy. Form validations with Vest](https://www.conf42.com/JavaScript_2020_Alush_Evyatar_form_validations_vest) at Conf42 JavaScript 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
