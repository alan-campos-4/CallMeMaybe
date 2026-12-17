import argparse
from time import time
from pydantic import BaseModel
from llm_sdk import Small_LLM_Model
from src import (
	FunctionDef, Prompt, load_json_array, write_results,
	build_generation_context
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
	parser.add_argument("-v", "--verbose", action='store_true')
	return parser.parse_args()


def display(list_: list[BaseModel]) -> None:
	for e in list_:
		print(" - ",e)
	print()


def main() -> None:
	args = parse_args()
	start_time = time()
	try:
		functions = load_json_array(args.functions_definition, FunctionDef)
		if args.verbose:
			display(functions)
		prompts = load_json_array(args.input, Prompt)
		if args.verbose:
			display(prompts)
	except ValueError as e:
		print(f"An error occured: {e}.\nProgram terminated")

	model = Small_LLM_Model()
	#model.encode(prompts[0])
	print("Building vocabulary and constraints")
	context = build_generation_context(model)

	"""
	print("Generating one function call per prompt")
	results = []
	#for index, record in enumerate(prompts, start=1):
	index = 1
	record = prompts[0]
	print(f"({index}/{len(prompts)}) {record.prompt!r}")
	#result = generator.generate_result(context, functions, record.prompt)
	#print(f"{result.name}({result.parameters})")
	#results.append(result)

	write_results(args.output, results)
	print(f"Done. Results saved to {args.output}")
	"""
	elapsed = int(time() - start_time)
	minutes, seconds = divmod(elapsed, 60)
	print(f"Total time: {minutes} minutes and {seconds} seconds")


if __name__ == "__main__":
	main()
