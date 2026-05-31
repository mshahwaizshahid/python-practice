from typing import List, Union, Tuple, Dict

x: int = 5
y: str = "Shahwaiz"  # type defined to access all string methods

def sum(a: int, b: int) -> int:
    return a + b

print(sum(2, 5))

numbers: List[int] = [1, 2, 3, 4, 5]
person: Tuple[str, int] = ("Shahwaiz", 49)
scores: Dict[str, int] = {"Shahwaiz": 88}
identifier: Union[int, str] = "AI123"

print(person)
print(numbers)
print(scores)
print(identifier)
