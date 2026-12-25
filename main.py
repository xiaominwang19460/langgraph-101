from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class WorkflowState(TypedDict):
    message: str
    result: str


def step1(state: WorkflowState):
    print("Step 1: Processing input")
    return {"result": state["message"].upper()}


def step2(state: WorkflowState):
    print("Step 2: Formatting output")
    return {"result": f"AI Workflow: {state['result']}"}


builder = StateGraph(WorkflowState)

builder.add_node("process", step1)
builder.add_node("format", step2)

builder.add_edge(START, "process")
builder.add_edge("process", "format")
builder.add_edge("format", END)

graph = builder.compile()

result = graph.invoke({
    "message": "Hello LangGraph",
    "result": ""
})

print(result["result"])