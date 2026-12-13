def main() -> None:
    pass

# Router
def router(state):
    question = state["question"]

    if "llover" in question.lower():
        return "weather"

    return "respond"

# Nodo weather
def weather_node(state):
    state["weather_data"] = (
        "Se esperan lluvias débiles y 12°C"
    )
    return state

# Nodo response
def response_node(state):

    if state.get("weather_data"):
        state["answer"] = (
            f"Información meteorológica: "
            f"{state['weather_data']}"
        )
    else:
        state["answer"] = (
            "No necesito consultar el tiempo."
        )

    return state

from langgraph.graph import StateGraph, END
from state import State

graph = StateGraph(State)
graph.add_node("weather", weather_node)
graph.add_node("response", response_node)

graph.set_conditional_entry_point(
    router,
    {
        "weather": "weather",
        "respond": "response"
    }
)

graph.add_edge("weather", "response")
graph.add_edge("response", END)

app = graph.compile()

result = app.invoke(
    {
        "question":
        "¿Va a llover mañana en Madrid?"
    }
)

print(result["answer"])

if __name__ == "__main__":
    main()
