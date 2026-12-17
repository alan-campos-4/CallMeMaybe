*This project has been created as part of the 42 curriculum by alvespin.*

# Call Me Maybe



## Table of Contents

1. [Description](#description)
2. [Intructions](#instructions)
3. [Resources](#resources)





---
## Description

This project involves the basics of natural language processing, translating natural language requests into precise function calls with typed arguments. The objective is to, given a prompt, extract the right function name and the correct arguments with proper types needed to answer the request.

For example, given the prompt ``"What is the sum of 40 and 2?"``, the function call wil be:

```json
[
  {
    "prompt": "What is the sum of 40 and 2?",
    "name": "fn_add_numbers",
    "parameters": {"a": 40.0, "b": 2.0}
  }
]
```

It runs a small local model (Qwen3-0.6B) through the `llm_sdk` module.
Asked politely for JSON, the model returns something parseable maybe **33%** of the time.
This tool returns valid, schema-correct JSON **100% of the time**, because validity never depends on the model behaving.
It is enforced while the text is being generated.
That technique is called **constrained decoding**.




Interaction with the Model
• get_logits_from_input_ids(input_ids: List[int]) -> List[float]
    Takes a list of token IDs and returns the logits produced by the LLM model.
• get_path_to_vocab_file() -> str
    Returns the path to the vocabulary file containing the correspondence
    between token IDs and tokens.
• encode(text: str) -> Tensor
    Encodes a text string into a tensor of token IDs using the model’s
    tokenizer.
• decode(token_ids: List[int]) -> str (optional)
    Optionally decodes a list of token IDs back into a text string.

The Generation Pipeline
1. Prompt.
2. Tokenization.
3. Input IDs.
4. LLM Processing.
5. Logits.
6. Token Selection.




---
## Instructions

```bash
uv run python -m src --f data/input/functions_definition.json --i data/input/function_calling_tests.json --o data/output/function_calls.json
```
Or just
```bash
make run
```



---
## Resources

#### Documentation

- [Constrained Decoding - Interactive](#https://mbrenndoerfer.com/writing/constrained-decoding-structured-llm-output)

#### Projects

- [CallMeMaybe](#https://github.com/sucamchi/CallMeMaybe)

#### AI

The AI chatbot Claude was used to help understand concepts and handle unwanted results.



## TODO

• Algorithm explanation: Describe your constrained decoding approach in detail
• Design decisions: Explain key choices in your implementation
• Performance analysis: Discuss accuracy, speed, and reliability of your solution
• Challenges faced: Document difficulties encountered and how you solved them
• Testing strategy: Describe how you validated your implementation
• Example usage: Provide clear examples of running your program
