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