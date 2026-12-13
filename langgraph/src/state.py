from typing import TypedDict

class State(TypedDict, total=False):
    question: str
    weather_data: str
    answer: str