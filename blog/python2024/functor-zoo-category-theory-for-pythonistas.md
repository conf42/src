# Functors in Python, explained with dots, arrows and no maths degree

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/python2024/functor-zoo-category-theory-for-pythonistas

In short: Chaur Wu at Conf42 Python 2024 on functors in Python, from fmap over lists to profunctor pipelines, using the funclift package and simple diagrams.

Category theory has a reputation for scaring off working programmers. At Conf42 Python 2024, Chaur Wu, a software developer based in the San Francisco Bay Area, gave a guided tour of the functor family (covariant, contravariant, applicative, bifunctors and profunctors) for Python programmers with no category theory background, using an open-source package called funclift and a lot of very simple diagrams.

He says upfront that he trades mathematical rigour for ease of understanding. The result is the gentlest route to `fmap` and its relatives you're likely to find in Python, and a dense one: eight concepts in under half an hour.

## Start with dots and arrows

The motivating example is two functions: `get_price` takes an item and returns an int, `is_pricy` takes an int and returns a bool. Chaur Wu said at Conf42 Python 2024: "To visualize the code, we can draw types as dots and functions as arrows." Composing the two functions into `is_item_pricy` is just following two arrows in a row. Dots, arrows and rules for composing arrows: that is a category, and this one, with Python types as dots and Python functions as arrows, he calls the category of types.

## A functor lifts a function into a box

Mapping `is_even` over a list is usually a comprehension. With funclift's `CList` you call `fmap(is_even)` instead, which lifts a function from int to bool into a function from a list of ints to a list of bools. Anything that maps dots to dots and arrows to arrows this way, with the right properties, is a functor. Two practical boxes follow:

- **IO** wraps a side effect, such as reading a number from the console, into a value. You can `fmap` `is_even` over a number that hasn't been read yet, and nothing happens until you call `unsafe_run`. Side effects get pushed to the boundary of the program and the core stays referentially transparent.
- **Option** fixes partial functions. `ten_mod_by` blows up on zero; returning `None` instead makes it total but forces if/else wherever you compose it. Returning `Nothing` or `Some` keeps it total and composable, since `fmap` skips the missing case for you.

Functors compose too. A list of options needs `Compose` to reach the numbers inside, and once you see that functors can be chained like arrows, you get the category whose dots are categories and whose arrows are functors.

## Contravariant and applicative functors

A covariant functor keeps the arrow's direction; a contravariant one flips it. His example is `Predicate`: `cmap(str_to_int)` turns a predicate on ints into a predicate on strings, so you can ask whether the string six is even.

Applicative functors need one more idea, a closed category, where function types are themselves dots. Skipping the formal route via lax closed functors, the practical payoff is `ap`: take a curried `sum`, `fmap` it over `Some(20)` to get an option holding a function, then `ap` it to `Some(30)` and get `Some(50)`. Multi-argument functions now work inside the box.

## Bifunctors and profunctors: where pipelines appear

A bifunctor maps over two type arguments at once. funclift's `Either` holds a `Left` or a `Right`; `bimap(negate, add1)` on `Right(5)` gives `Right(6)` and leaves the other side alone.

A profunctor is contravariant in its first argument and covariant in its second, which is easiest to picture as a box that takes an A and outputs a C. `dimap(f, g)` adds a function on the way in and another on the way out. He mentions `Forget`, `Star` and `Costar`, then builds a `Star` around `ten_mod_by`: three gives `Some(1)`, zero gives `Nothing`. Then `dimap(str_to_int, is_even)` turns it into something that takes a string and returns an option of bool. "As you can see, the code example we have starts to look like some sort of data pipelines that can be chained and compose in flexible ways," he said, which is the honest sales pitch for the whole zoo.

## Who should watch

Python developers who keep running into Haskell or Scala vocabulary and want the intuition without the textbook, and anyone who has used `Optional` and wondered what else sits in that family. You'll want the slides open next to the video: the code examples are short, but each one builds on the last.

## Related Conf42 talks

- Dmitrii Ivashchenko on [what's new in Python 3.12](https://www.conf42.com/Python_2024_Dmitrii_Ivashchenko_latest_features_python_312), including the new generics syntax.
- Salman Saeed Khan on [probabilistic programming in Python](https://www.conf42.com/Python_2024_Salman_Saeed_Khan_probabilistic_programming).
- Dan D'Avella on [writing Python codemods](https://www.conf42.com/Python_2024_Dan_DAvella_writing_python_codemods_fun_profit).

[Watch Chaur Wu's talk](https://www.conf42.com/Python_2024_Chaur_Wu_functor_zoo)

[Watch the talk on YouTube](https://youtu.be/3rT-tkETzkM).

## Watch the talk

[Functor Zoo](https://www.conf42.com/Python_2024_Chaur_Wu_functor_zoo) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
