from pydantic import BaseModel


class FunctionParam(BaseModel):
    """One named argument of a function, with its expected JSON type."""
    type: str

    def __str__(self) -> str:
        return self.type


class FunctionDef(BaseModel):
    """One function the model is allowed to call."""
    name: str
    description: str
    parameters: dict[str, FunctionParam]

    def __str__(self) -> str:
        out = f"{self.name}("
        out += ', '.join([f"{p}:{t}" for p, t in self.parameters.items()])
        out += f"): {self.description}"
        return out


class Prompt(BaseModel):
    """One natural-language request to turn into a function call."""
    prompt: str

    def __str__(self) -> str:
        return self.prompt


class OutputResult(BaseModel):
    """One output entry: the chosen function and its typed arguments."""
    prompt: str
    name: str
    parameters: dict[str, bool | int | float | str]

    def __str__(self) -> str:
        out = f'{self.prompt} - {self.name} ('
        out += ', '.join([f"{p}:{t}" for p, t in self.parameters.items()])
        out += ')'
        return out
