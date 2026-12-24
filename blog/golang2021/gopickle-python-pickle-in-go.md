# Python's pickle is a tiny virtual machine, so he wrote one in Go

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/gopickle-python-pickle-in-go

In short: Marco Nicola (EXOP) at Conf42 Golang 2021 on GoPickle, a pure Go unpickler that loads Python pickle data and PyTorch models without Python

Python's pickle format is not really a data format. It is a program for a small stack-based virtual machine. At [Conf42 Golang 2021](https://www.conf42.com/Golang_2021_Marco_Nicola_deserializing_python_objects_with_GoPickle), Marco Nicola, a software developer at EXOP with more than 20 years of experience and a focus on NLP, showed how that insight let him write [GoPickle](https://github.com/nlpodyssey/gopickle), a pure Go library that reads pickled Python data, custom classes included, and loads PyTorch models without running Python at all.

## Why do Python projects pickle instead of using JSON?

A plain dict of strings, numbers and a mixed list goes to JSON with no fuss. Define a small Greeter class with a name and a greet method, and json.dumps gives you an error. Real code makes it worse: classes from third-party libraries that can't export themselves, one object referenced twice that should still be one object after a round trip, and a list that contains itself. Pickle handles all of that, which is why NumPy, PyTorch and pandas use it behind their save and load functions.

## A pickle file is a program

Instead of mapping objects onto a format and parsing it back, pickle.dump writes a sequence of instructions, each a one-byte opcode with optional operands. pickle.load hands that program to an unpickling machine with a stack and a side area called the memo; when the program ends, the stack holds one object, the result. Python's pickletools module will print an annotated listing if you want to see the opcodes in your own files.

The machine is deliberately dumb. "In no way you can perform any sort of looping or testing. There are no conditionals, there are no arithmetic instructions, and no function calls," Marco Nicola said at Conf42 Golang 2021. The program runs once, start to finish. There are six protocol versions, 0 to 5, each adding instructions and each backward compatible with the ones before.

That simplicity is what made a Go port realistic. The whole pickle.py in CPython 3.9, serialisation and deserialisation together, is under 2,000 lines.

## The wish list behind GoPickle

The trigger was spaGO, a machine learning library for Go he works on, which needed to load pretrained PyTorch models, and PyTorch serialisation leans heavily on pickle. Rather than a Python script that converts files to something Go-friendly, he wrote down a wish list: support every pickle protocol, handle basic types out of the box, be easy to extend with custom types, never run Python, and have minimal dependencies with no unsafe or cgo. Nothing existing fit, so he wrote it, as a port of the Unpickler class from CPython's reference implementation. It only deserialises for now.

## How do custom Python classes map to Go?

Basic types map directly: booleans, ints, floats, strings, and None to nil. Dicts, lists and tuples get structs from the gopickle/types package; a Python dict becomes a types.Dict of key-value entries. He admits some of those types are unpolished and unoptimised, since the goal was a working machine first.

Unknown classes fall back to generic object and class types, which is sometimes enough. The Greeter class is not, and the load fails with a panic saying BUILD requires a PyDictSettable instance. The fix mirrors what Python does:

- A Greeter struct with a Name field implements PyDictSet, emulating assignment into an object's __dict__. When the key is _name, it stores the value as a string.
- A GreeterClass empty struct implements PyNew, emulating __new__, and returns a fresh Greeter.
- On an Unpickler built with pickle.NewUnpickler, a FindClass callback maps module __main__ and name Greeter to GreeterClass.

Run Load, assert the result to a Greeter pointer, add a Greet method, and Go prints the same greeting Python did. Other callbacks cover persistent IDs, pickle extensions and specific instructions, but he says most real cases need about as much customisation as this.

## The PyTorch payoff

Once the unpickler worked, loading PyTorch models took little code, so it ships inside GoPickle as a pytorch subpackage with a pytorch.Load function covering a subset of models. spaGO uses it to download compatible pretrained models from Hugging Face, convert them to its own format, and run text classification, question answering, translation and named entity recognition from Go. His to-do list is honest: more tests, better docs and error messages, more Python and PyTorch classes, and performance work.

## Who should watch

Go developers who inherit pickle files from a data science team, anyone serving PyTorch models from Go, and people who enjoy finding out that a familiar format is secretly a bytecode interpreter.

## Related Conf42 talks

- Pratim Bhosale on [speech-to-text transcription with Whisper in Go](https://www.conf42.com/Golang_2023_Pratim_Bhosale_speechtotext_transcriptions_whisper) at Conf42 Golang 2023.
- Alexandre Evangelista de Souza on [LangChain in Go](https://www.conf42.com/Golang_2024_Alexandre_Evangelista_de_Souza_langchain) at Conf42 Golang 2024.
- Jesus Espino on [dissecting slices, maps and channels](https://www.conf42.com/Golang_2022_Jesus_Espino_dissecting_slices_maps_channels) at Conf42 Golang 2022.

[Watch the talk on YouTube](https://youtu.be/dm8cyB2k32g).

## Watch the talk

[Deserializing Python objects in Go with GoPickle](https://www.conf42.com/Golang_2021_Marco_Nicola_deserializing_python_objects_with_GoPickle) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
