# OCR reads the receipt, the LLM files it into JSON

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/receipt-to-json-ocr-plus-llm

In short: Vladimir Pesterev at Conf42 Prompt Engineering 2024 on building a receipt-scanner API with Tesseract.js, Deno and OpenAI function calling in JSON mode

OCR gives you every word on a receipt in one undifferentiated heap; your API needs line items, a subtotal and a total. Vladimir Pesterev showed at Conf42 Prompt Engineering 2024 how a software engineer closes that gap in a few dozen lines of TypeScript: Tesseract.js pulls the text out of the image, and an OpenAI model with function calling and JSON mode maps it onto a JSON schema you control.

He's upfront that this is a software engineer's view, not a data scientist's, and the talk is a live-coding demo from an empty folder to a working endpoint. Think of it as the receipt-scanner hello world you can adapt to invoices, forms or anything else with text in a picture.

## Why isn't OCR enough on its own?

Optical character recognition turns images of typed text into machine-readable text, and there's no shortage of it as a service: Amazon Textract and the Google Cloud Vision API are the obvious ones. The catch, as Pesterev puts it, is that OCR alone is not enough: it returns unstructured text, while most APIs speak JSON or another serialisable structure. You still need something that knows which number is the unit price and which is the total.

That's the job he gives the LLM. OpenAI's API offers function calling, which he calls one of its most useful features, and a JSON mode. Vladimir Pesterev said at Conf42 Prompt Engineering 2024: "The model's output is guaranteed to be valid JSON when JSON mode is enabled."

## What does the pipeline look like?

The flow is short:

1. The client sends a request with the URL of a receipt image.
2. Tesseract.js (free and open source, which is why it wins over Textract here) downloads the image and extracts the text.
3. The text goes to the OpenAI chat completions API with a prompt and a function definition.
4. The model calls the function, and its arguments, already shaped as JSON, go straight back to the client.

The server runs on Deno, which he pitches as Node.js, but better. `deno init` scaffolds the project, `Deno.serve` provides the built-in HTTP server, and a quick echo server tested with curl proves the plumbing before any AI shows up. Tesseract.js comes from npm: create a worker once, then call its recognise function on each request.

## Where does the prompt engineering happen?

In two places. The chat completion carries two messages: a system message that tells the model to act as a helpful receipt analysis tool, and a user message with the prompt, which has the OCR output concatenated in. He calls writing that prompt the most creative part of the job and expects you to tailor it to your own documents.

The heavier lifting is in the function tool. Its JSON schema defines the receipt: an array of items, each with a description, unit price and amount as required properties, plus subtotal and total as numbers. The handler takes the first choice, looks for the tool call by name, returns a server error if it's missing, and otherwise sends the arguments back as the response body. The demo uses GPT-3.5 with one choice and JSON mode on.

## Does it actually work?

Mostly. The result has every field he asked for, and one amount comes back slightly wrong when he compares the JSON with the original receipt. That's the honest lesson of the demo: the schema guarantees the shape of the answer, not its correctness. He also points out what he skipped for time and what a real service needs: argument validation and token optimisation.

## Who should watch

Backend and full-stack developers who have been handed a document-extraction feature and want the shortest path to a working prototype, especially in TypeScript. If you already run structured outputs in production, this is a refresher; if you've never wired OCR to an LLM, it's a clear twenty-minute start.

## Related Conf42 talks

- Mohit Sachdeva on [AI-driven OCR for business operations](https://www.conf42.com/Golang_2025_Mohit_Sachdeva_ocr_ai_automation) at Conf42 Golang 2025.
- Bethany Jepchumba on [how multimodal models work](https://www.conf42.com/Prompt_Engineering_2024_Bethany_Jepchumba_multimodal_models_data) at Conf42 Prompt Engineering 2024, where GPT-4o reads the image itself.
- Harsha Vardhan Reddy Yeddula on [document management with Azure Machine Learning](https://www.conf42.com/Machine_Learning_2025_Harsha_Vardhan_Reddy_Yeddula_azure_document_management) at Conf42 Machine Learning 2025.

[Watch Vladimir Pesterev's talk](https://www.conf42.com/Prompt_Engineering_2024_Vladimir_Pesterev_ocr_llm_data)

[Watch the talk on YouTube](https://youtu.be/E2xqClEKbdk).

## Watch the talk

[Turning AI into API: Extracting Structured Data from Images with OCR and LLM](https://www.conf42.com/Prompt_Engineering_2024_Vladimir_Pesterev_ocr_llm_data) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
