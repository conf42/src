# vee-validate v4 turns a Vue form into one place to declare fields

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/vee-validate-v4-forms-without-friction

In short: Abdelrahman Awad (Octopods) at Conf42 JavaScript 2021 on vee-validate v4, from search-and-replace adoption to schemas, the composition API and devtools

Forms break in boring ways: someone adds a field, forgets to bind it, forgets to send it, and the API quietly receives less than the user typed. At [Conf42 JavaScript 2021](https://www.conf42.com/js2021), Abdelrahman Awad, Senior Frontend Engineer at Octopods, who created vee-validate and has maintained it since 2016, showed how version 4 of the library attacks that friction, and why it's built composition API first.

It's the author explaining the design of his own library, which at the time pulled around 1.4 million downloads a month and 8.6k GitHub stars. You get both the what and the why.

## What makes forms hard?

Awad names five pain points. Value tracking: native HTML forms track values for free, but JavaScript forms need two-way bindings kept in sync, and checkboxes, radio buttons and file inputs each have quirks. Validation and error messages: sync or async pipelines, global string rules or explicit functions, and messages that are hard to normalise once localisation enters (not every language lets you write a field-neutral sentence). UI and UX: "Users hate filling out forms," Abdelrahman Awad said at Conf42 JavaScript 2021, and as he adds, developers usually do too. Organisation: an admin dashboard with dozens of CRUD forms, each in create and edit modes. And debugging: most libraries give you nothing when a form refuses to submit.

The goals follow from that: reduce friction on those points, handle the common 80% of UI, UX and developer experience needs, offer a progressive API in the spirit of Vue itself (drop it in from a CDN, or build a full single-page app), and design composition first.

## Declare a field once and you're done

A typical form has three sections: the markup that binds state, the state declaration, and the code that collects values before submission. vee-validate v4 collapses them. Swap the native form element for the `Form` component and inputs for `Field`, give each field a name, and the library creates the model, binds the input and retrieves the value on submit. Names double as paths in the model tree, so object and array syntax produce nested values, such as an array of links. Adding a field means adding one element.

## Three ways to express validation

Awad came to the front end via backend work, and the library supports the validation styles each ecosystem prefers:

- **JavaScript functions**, the baseline: return true for valid, or a string as the error message. That also opens the door to libraries such as validator.js.
- **Laravel-style string rules**: define the rules from the companion rules package once at your app's entry point, then write required and email as a compact piped string. Useful in apps with many forms.
- **Schema validators** such as Yup and Zod, per field or, better, one object schema for the entire form. That removes the back and forth between script and template, and lets you express conditions like a field being required when another value is above five.

## Progressive enhancement, inferred from your intent

The neat part is the plain server-rendered form, posting to a register endpoint on Laravel, Rails or plain PHP with full page reloads. Replace the elements with `Form`, `Field` and `ErrorMessage` components, add a schema, and if there's no submit handler the library validates on submit, shows errors when invalid, and otherwise lets the native full-page submission go ahead as if there were no JavaScript at all. Add a handler and it calls it only when the form is valid, always preventing the native submit.

For UX there are meta flags (valid, submitting, touched, dirty, validated) to disable buttons or show spinners, and an invalid-submission hook he uses in three lines to scroll a long form to the first broken field. The library ships no form generator, but he shows an eight-line one driven by a schema object, and points to FormVueLate for generators with first-party integration.

## Why composition first?

The components API is itself built on the composition API, so the two mix freely. `useField` gives a custom input its value and error message; `useForm` takes a validation schema and returns a `handleSubmit` that validates before running your callback. The before and after is the payoff: a verbose form of `Field` and `ErrorMessage` pairs becomes three one-line custom inputs for name, email and password. He's explicit that this is the point: use it to build your own components, and reach for other libraries if you only want to validate plain JavaScript values.

Finally, a Vue devtools plugin adds a vee-validate inspector that shows forms and fields as nodes, red when invalid and green when valid, with values, errors and meta flags, plus buttons to clear or force-validate. His demo finds a mismatched confirm-password in seconds.

## Who should watch

Vue developers building anything bigger than a login form, especially admin dashboards and multi-step flows. Developers on other frameworks will still recognise the problem breakdown.

Related Conf42 talks:

- Alush Evyatar on [form validations with Vest](https://www.conf42.com/JavaScript_2020_Alush_Evyatar_form_validations_vest) at Conf42 JavaScript 2020.
- Austin Gil on [super-powered HTML forms](https://www.conf42.com/JavaScript_2021_Austin_Gil_Super_Powered_HTML_Forms), also at Conf42 JavaScript 2021.
- Joshua Arvin Lat on [state management in React, Angular and Vue.js](https://www.conf42.com/JavaScript_2021_Joshua_Arvin_Lat_State_Management_React__Angular_Vuejs), also at Conf42 JavaScript 2021.

[Watch Abdelrahman Awad's talk](https://www.conf42.com/JavaScript_2021_Abdelrahman_Awad_Vuejs_form_validation_veevalidate_v4)

[Watch the talk on YouTube](https://youtu.be/55TzYYKhEjM).

## Watch the talk

[Vue.js form validation with vee-validate v4](https://www.conf42.com/JavaScript_2021_Abdelrahman_Awad_Vuejs_form_validation_veevalidate_v4) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
