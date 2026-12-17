import argparse
from time import time
from llm_sdk import Small_LLM_Model
from src import (
    FunctionDef, Prompt, load_json_array, write_results, constraints
)


def parse_args() -> argparse.Namespace:
    """Parse the arguments received through the command line"""
    parser = argparse.ArgumentParser()
    parser.add_argument("-f", "--functions_definition",
                        default="data/input/functions_definition.json")
    parser.add_argument("-i", "--input",
                        default="data/input/function_calling_tests.json")
    parser.add_argument("-o", "--output",
                        default="data/output/function_calling_results.json")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    start_time = time()
    try:
        functions = load_json_array(args.functions_definition, FunctionDef)
        prompts = load_json_array(args.input, Prompt)
    except ValueError as e:
        print(f"An error occured: {e}.\nProgram terminated")
    model = Small_LLM_Model()

    print("Building vocabulary and constraints")
    context = constraints.build_generation_context(model)

    elapsed = int(time() - start_time)
    minutes, seconds = divmod(elapsed, 60)
    print(f"Total time: {minutes} minutes and {seconds} seconds")


if __name__ == "__main__":
    main()
