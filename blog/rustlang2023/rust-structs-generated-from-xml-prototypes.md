# Describe a Rust struct in XML, get the getters and setters for free

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/rustlang2023/rust-structs-generated-from-xml-prototypes

In short: John Rexes Murro (Amdocs) at Conf42 Rustlang 2023 on rustxmlproto, a protobuf-inspired tool that generates Rust structs, enums and traits from XML

Protocol Buffers taught a generation of engineers to describe data once and generate the code. At Conf42 Rustlang 2023, [John Rexes Murro](https://www.conf42.com/Rustlang_2023_John_Rexes_Murro_code_prototyping_xml), Software Engineer at Amdocs, applies that idea to Rust itself: rustxmlproto, an experimental tool that takes an XML model of a struct, enum or trait and generates the Rust module for it, constructor, getters and setters included.

It's a learning project, and he says so. "I started this project few months after I learned about Rust, and this I've done to explore more about the language itself," John Rexes Murro said at Conf42 Rustlang 2023. He adds that he had come across code generators at previous companies but hadn't seen one written in Rust for generating Rust.

## Why XML, when protobuf exists?

The talk opens with a quick protobuf refresher: a `.proto` definition of a `Person` with a name, an `int32` id and an email, and the builder code that uses it. He notes protobufs are much faster than XML and JSON for serialization. rustxmlproto isn't trying to compete on the wire. It borrows the workflow, not the format: you model the object in XML, a familiar and tool-friendly format, and get Rust source out.

## The XML schema in five elements

The format is small enough to cover in one talk:

- **`<prototype>`** is the required root. Its `name` attribute names the object and the generated module, `class` picks struct, enum or trait, and `visibility` sets the scope.
- **`<includes>`** lists imports, with `<within/>` for modules from your own crate and `<extern/>` for external crates. A `scope` of all imports everything, or `objects` names the items you want.
- **`<members>`** declares fields. The child element's tag is the data type (for example `String` or `u32`), with `name` and `visibility` attributes.
- **`<functions>`** declares extra methods beyond the generated constructor, getters and setters, with `<parameters>` for their arguments.
- **`<procs>`**, named after procedural macros, holds `<derive>` for derive traits, `<serde>` for Serialize and Deserialize implementations, and `<custom>` for any other macro.

Visibility has a small vocabulary that maps onto Rust's: mod (module only, also the default when you leave it out), crate, external and global, plus private.

## What using it looks like

In the demo, a `TestProto.xml` file defines a struct visible inside the crate, imports `Serialize` and `Deserialize` from serde as an external crate, derives `Debug`, `Serialize` and `Deserialize`, and declares three members: a `String` name visible externally, a `String` current address visible in the crate, and an `i32` id with the default visibility.

In `main.rs` you bring in the proto macro and call `import_proto!` with the object name, and the generated type is ready: `TestProto::new(...)` builds an instance, getters read fields, and `set_name`, `set_current_address` and `set_id` change them. The demo checks each step with `assert_eq!`, printing a pass message for each of six test cases and stopping at the first failure.

## Who should watch

Rust learners curious about code generation and macros, and engineers who maintain lots of boilerplate structs and wonder whether to model them outside the code. It's a short walkthrough of an experimental project, not a production library pitch, so treat it as a source of ideas rather than a dependency to adopt.

## Related Conf42 talks

- Michael Birch on [sharing one Rust codebase between a smart contract and an indexer](https://www.conf42.com/Rustlang_2023_Michael_Birch_smart_contracts_indexers_crosscompilation), also at Conf42 Rustlang 2023.
- Tim McNamara on [zero-cost abstractions](https://www.conf42.com/Rustlang_2022_Tim_McNamara_maximum_benefit_zerocost_abstractions) at Conf42 Rustlang 2022.
- Jim Lynch on [learning Rust by building CLI tools](https://www.conf42.com/Rustlang_2023_Jim_Lynch_building_cli_tools), also at Conf42 Rustlang 2023.

[Watch John Rexes Murro's talk](https://www.conf42.com/Rustlang_2023_John_Rexes_Murro_code_prototyping_xml)

[Watch the talk on YouTube](https://youtu.be/lhk4cSHtduU).

## Watch the talk

[Rust Code Prototyping using XML](https://www.conf42.com/Rustlang_2023_John_Rexes_Murro_code_prototyping_xml) at Conf42 Rustlang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
