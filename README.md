*This project has been created as part of the 42 curriculum by alvespin.*

# Call Me Maybe



## Table of Contents

1. [Description](#description)
2. [Intructions](#instructions)
3. [Resources](#resources)





---
## Description

This project involves the basics of natural language processing, translating natural language requests into precise function calls with typed arguments. The objective is to, given a prompt, extract the right function name and the correct arguments with proper types needed to answer the request.


For example, given the prompt ``"What is the sum of 2 and 3?"``, the function call wil be:

```json
[
  {
    "prompt": "What is the sum of 2 and 3?",
    "name": "fn_add_numbers",
    "parameters": {"a": 2.0, "b": 3.0}
  }
]
```

It runs a small local model (Qwen3-0.6B) through the `llm_sdk` module.
Asked politely for JSON, the model returns something parseable maybe **33%** of the time.
This tool returns valid, schema-correct JSON **100% of the time**, because validity never depends on the model behaving.
It is enforced while the text is being generated.
That technique is called **constrained decoding**.





---
## Instructions

```bash
uv run python -m src --functions_definition data/input/functions_definition.json --input data/input/function_calling_tests.json --output data/output/function_calls.json
```





---
## Resources

#### Documentation

- [Guiding LLMs The Right Way: Fast, Non-Invasive Constrained Generation](#https://arxiv.org/html/2403.06988v1)
- [Controlling your LLM: Deep dive into Constrained Generation](https://medium.com/@docherty/controlling-your-llm-deep-dive-into-constrained-generation-1e561c736a20)



#### Projects

- [CallMeMaybe](#https://github.com/sucamchi/CallMeMaybe)
