import asyncio
import inspect

from ollama import chat

from ollama import ChatResponse
from pydantic import BaseModel

model = 'mistral'

class CalculationResult(BaseModel):
    result: str

def log(str:str):
    print(f"[LOG] {str}")

def add_two_numbers(a: int, b: int) -> int:
    """
    Add two numbers

  Args:
      a (int): The first number
      b (int): The second number

  Returns:
      int: The sum of the two numbers
    """        

    return a + b

add_two_numbers_tool = {
    'type': 'function',
    'function': {
        'name': 'add_two_numbers',
        'description': 'Add two numbers',
        'parameters': {
            'type': 'object',
            'properties': {
                'a': {'type': 'integer', 'description': 'The first number'},
                'b': {'type': 'integer', 'description': 'The second number'}
            },
            'required': ['a', 'b']
        },
    },
},