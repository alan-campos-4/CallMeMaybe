from pydantic import BaseModel, ConfigDict
from typing import Any, Callable
import numpy as np
import json
from .constraints import is_number_token, is_string_token


class GenerationContext(BaseModel):
	"""The model plus everything precomputed from it, built once per run.
	ConfigDict lets numpy arrays be fields: Pydantic has no validator
	for them and refuses them otherwise."""
	model_config = ConfigDict(arbitrary_types_allowed=True)
	model: Any
	vocabulary: dict[int, str]
	number_mask: np.ndarray
	string_mask: np.ndarray

	def encode(self, text: str) -> list[int]:
		"""Encode text to a plain list of token ids."""
		return [int(token_id) for token_id in self.model.encode(text)[0]]

	def get_logits(self, token_ids: list[int]) -> np.ndarray:
		"""One score per possible next token, given the ids so far."""
		return np.array(self.model.get_logits_from_input_ids(token_ids))

	def decode(self, token_id: int) -> str:
		"""What a token id says. Every id asked about comes out of a mask,
		and masks only hold ids from the vocabulary, so it is always there.
		"""
		return self.vocabulary[token_id]


def build_vocabulary(model: Any) -> dict[int, str]:
	"""Decode the model's vocab.json into a {id: text} dictionary."""
	with open(model.get_path_to_vocab_file(), encoding="utf-8") as file:
		vocab = json.load(file)
	# The file is a {text: id} dictionary, so the ids are its values. Its
	# keys are byte-substituted placeholders, not text a token really
	# says, which is why the text comes back from decode() instead.
	return {int(token_id): str(model.decode([int(token_id)]))
			for token_id in vocab.values()}


def build_char_class_mask(
		vocabulary: dict[int, str], vocab_size: int,
		is_allowed: Callable[[str], bool]) -> np.ndarray:
	"""Precompute which token ids decode to a given char class."""
	mask = np.zeros(vocab_size, dtype=bool)
	for token_id, text in vocabulary.items():
		if 0 <= token_id < vocab_size and text and is_allowed(text):
			mask[token_id] = True
	return mask


def build_generation_context(model: Any) -> GenerationContext:
	"""Load the vocabulary and precompute the masks, once per run."""
	vocabulary = build_vocabulary(model)
	i = 0
	"""for text, id_ in vocabulary.items():
		i += 1
		if i > 2000:
			print(f"{text}, {id_}")
		if i > 2100:
			break"""
	# The mask has to line up with a logits row, and the model's output
	# layer can be wider than the vocab file, so ask the model itself.
	
	probe_ids = [int(token_id) for token_id in model.encode(" ")[0]]
	vocab_size = len(model.get_logits_from_input_ids(probe_ids))
	return GenerationContext(
		model=model, vocabulary=vocabulary,
		number_mask=build_char_class_mask(vocabulary, vocab_size,
										  is_number_token),
		string_mask=build_char_class_mask(vocabulary, vocab_size,
										  is_string_token))
