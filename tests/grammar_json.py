from dataclasses import dataclass
from typing import Any


@dataclass
class JSONSchema:
    """Simplified JSON schema representation."""

    type: str
    properties: dict[str, "JSONSchema"] = None
    required: list[str] = None
    items: "JSONSchema" = None
    enum: list[Any] = None


def schema_to_valid_prefixes(schema: JSONSchema, current: str) -> set[str]:
    """
    Determine valid next characters given schema and current output.

    This is a simplified demonstration. Production implementations
    use finite state machines compiled from the schema.
    """
    current = current.strip()

    if schema.type == "object":
        if not current:
            return {"{"}
        if current == "{":
            if schema.required:
                return {'"'}  # Must start a key
            return {'"', "}"}  # Key or empty object
        # ... more cases for object parsing

    elif schema.type == "string":
        if not current:
            return {'"'}
        if current.startswith('"') and not current.endswith('"'):
            # Inside string - allow any character (simplified)
            return set(
                'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 "'
            )
        if (
            current.startswith('"')
            and current.endswith('"')
            and len(current) > 1
        ):
            return set()  # Complete

    elif schema.type == "number":
        if not current:
            return set("-0123456789")
        if all(c in "-0123456789." for c in current):
            return set("0123456789.")

    elif schema.type == "boolean":
        for val in ["true", "false"]:
            if val.startswith(current):
                if len(current) < len(val):
                    return {val[len(current)]}
                return set()

    return set()


if __name__ == "__main__":
	js = JSONSchema(type='string')
	values = [
		"{",
		"{\"",
		"{\"name",
		"{\"name",
		"{\"name\":",
	]
	for v in values:
		print(schema_to_valid_prefixes(js, v))
