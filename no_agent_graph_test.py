from typing import Literal

from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END
from typing_extensions import TypedDict

load_dotenv()
START_COUNT = 1
TARGET_COUNT = 11

class State(TypedDict):
    count: int
    doAdd: bool


def judge(state: dict):
    return {
        "count": state["count"],
        "doAdd": state["count"] < TARGET_COUNT
    }


def modify(state: dict):
    count = state["count"]
    print(count)
    if state["doAdd"]:
        print("DO ADD 3")
        count += 3
    else:
        print("DO MIN 1")
        count -= 1

    return {
        "count": count
    }


def should_continue(state: State) -> Literal["tool_node", END]:
    if state["count"] == TARGET_COUNT:
        return END
    return "modify"


def main():
    # Build workflow
    agent_builder = StateGraph(State)

    # Add nodes
    agent_builder.add_node("judge", judge)
    agent_builder.add_node("modify", modify)

    # Add edges to connect nodes
    agent_builder.add_edge(START, "judge")
    agent_builder.add_conditional_edges(
        "judge",
        should_continue,
        ["modify", END]
    )
    agent_builder.add_edge("modify", "judge")

    # Compile the agent
    agent = agent_builder.compile()

    # Show the agent
    from IPython.display import Image, display
    display(Image(agent.get_graph(xray=True).draw_mermaid_png()))

    # Invoke
    agent.invoke({"count": START_COUNT})


if __name__ == "__main__":
    main()
