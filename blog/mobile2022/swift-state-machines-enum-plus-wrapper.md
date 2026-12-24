# Your loading screen is already a state machine, so write it like one

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/mobile2022/swift-state-machines-enum-plus-wrapper

In short: Frank Courville (School of Swift) at Conf42 Mobile 2022 on turning state diagrams into Swift enums, wrapper classes and composable child state machines

Every iOS app has a screen that loads remote content, fails, retries, comes back empty and finally shows data, and almost none of them call it what it is: a state machine. At Conf42 Mobile 2022, Frank Courville, Chief Instructor and Content Director at School of Swift, showed how to draw that state diagram and translate it into Swift with two pieces, a state definition enum and a wrapper class, and then how to keep big state machines manageable by nesting smaller ones.

It is a clear, code-first talk with a sample project behind it.

## What is wrong with coordinators?

Courville opens with the coordinator pattern in UIKit, popularised by Soroush Khanlou back in the Objective-C days, and still his go-to pattern. Its weak spots: nothing in a coordinator tells you the order of view controllers, you wade through several files to see how each one talks to it, and it is hard to test whether a flow still works after a change. State machines answer all three.

His definition: a pattern to represent a finite number of states and enforce known transitions between those states. Finite, because you model your problem, not the world. Known, because every transition has a name. Enforced, because nobody can reach in and set an arbitrary state. The traffic light is the textbook case: green, amber, red, each transition labelled by the timer that fires it.

## How do you turn a diagram into Swift?

Draw the remote-content diagram first: loading, error, empty and data, with arrows for received error, retry, received empty data and received data. Then part one, the state definition enum. The states are the cases; the transitions are a nested `Event` enum (did receive error, did trigger reload, did receive empty data, did receive data), scoped inside the state enum because nothing else should use it. A mutating `handleEvent` switches over the tuple of current state and event:

```swift
mutating func handleEvent(event: Event) {
  switch (self, event) {
  case (.loading, .didReceiveError): self = .error
  case (.loading, .didReceiveData): self = .data
  case (.loading, .didReceiveEmptyData): self = .empty
  case (.empty, .didTriggerReload), (.error, .didTriggerReload): self = .loading
  default: break // log the invalid transition
  }
}
```

The compiler insists the switch is exhaustive, which he counts as the compiler being on your side. Listing every combination is wordy but forces you to revisit them when states are added; a default case is shorter.

## What should an invalid transition do?

Not crash, he argues. A `fatalError` suits very strict applications, but UI race conditions can trigger an invalid transition and take the app down for nothing. Ignore it and log, to Crashlytics or another remote log if you want to audit production behaviour, and at least to the console so you notice during development.

## What does the wrapper class add?

Part two, `RemoteContentStateMachine`, holds the state privately, starting in loading, and tells the outside world about changes. Combine, RxSwift or a closure would work; he uses a weak delegate with a `didSet` on the state so a notification is never forgotten. Public methods (receive error, reload, receive data) are the only way in. `receiveData` is where light business logic belongs: an empty array sends the empty-data event, anything else sends the data event. A `start` method controls when the initial state goes out.

A container view controller adopts the delegate and swaps between loading, error, empty and data child view controllers, each self-contained and reusable elsewhere. Side effects live there too: entering loading fires the network request. A single giant view controller becomes small parts, and the state machine is trivially easy to test.

## How do you stop a state machine from growing out of control?

With a war story. Courville once worked on a large multinational's Internet of Things app with about a dozen devices, each with its own pairing flow, and new devices arriving practically every quarter. Frank Courville said at Conf42 Mobile 2022 that its state machine "was like 5000 lines long and incredibly difficult to modify without introducing bugs."

His fix is composition. Complex state machines contain sub-machines, so extract them. In the example, empty and data become one loaded state whose associated value is a child state machine with its own states (empty, data, refresh) and events, adding pull-to-refresh. The parent's `handleEvent` simply forwards the relevant events to the child.

He closes with implicit state machines to look for in your own code: an onboarding flow where back should not always mean the previous screen, form field validation from empty through entering data and validating to valid or error, and the push-notification priming prompt before the system one.

## Who should watch?

iOS developers with tangled view controllers or coordinators they cannot test. The pattern is not Swift-specific, but Swift enums with associated values make it particularly clean.

## Related Conf42 talks

- Ilya Kaznacheev on [DDD and finite state machines](https://www.conf42.com/Golang_2021_Ilya_Kaznacheev_ddd_fsm_state_machine) at Conf42 Golang 2021.
- Abhishek Doshi on [BLoC state management in Flutter](https://www.conf42.com/Mobile_2022_Abhishek_Doshi_Manage_blocks_of_your_app_bloc__flutter), also at Conf42 Mobile 2022.
- Pawel Lopusinski on [obscure Swift](https://www.conf42.com/Mobile_2022_Pawel_Lopusinski_obscure_swift) at Conf42 Mobile 2022.

[Watch Frank Courville's talk](https://www.conf42.com/Mobile_2022_Frank_Courville_swift_power_of_state_machines)

[Watch the talk on YouTube](https://youtu.be/DXSWUkXUFPw).

## Watch the talk

[Leveraging the power of State Machines in Swift](https://www.conf42.com/Mobile_2022_Frank_Courville_swift_power_of_state_machines) at Conf42 Mobile 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
