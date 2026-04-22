from langgraph.graph import StateGraph
from typing import TypedDict
from langchain.tools import tool

# ---------------- STATE ----------------
class State(TypedDict):
    bot_id: str
    persona: str
    topic: str
    search_results: str
    post_content: dict


# ---------------- TOOL ----------------
@tool
def mock_searxng_search(query: str):
    """Search for recent news based on query"""
    if "ai" in query.lower():
        return "OpenAI released GPT-5 replacing junior developers"
    elif "crypto" in query.lower():
        return "Bitcoin hits all-time high"
    return "Tech is evolving fast"


# ---------------- NODE 1 ----------------
def decide_topic(state):
    return {"topic": "AI replacing jobs"}


# ---------------- NODE 2 (FIXED) ----------------
def search_node(state):
    results = mock_searxng_search.invoke({"query": state["topic"]})
    return {"search_results": results}


# ---------------- NODE 3 ----------------
def generate_post(state):
    post = {
        "bot_id": state["bot_id"],
        "topic": state["topic"],
        "post_content": "AI is replacing developers faster than people realize. Adapt or get left behind."
    }
    return {"post_content": post}


# ---------------- GRAPH ----------------
builder = StateGraph(State)

builder.add_node("decide", decide_topic)
builder.add_node("search", search_node)
builder.add_node("generate", generate_post)

builder.set_entry_point("decide")
builder.add_edge("decide", "search")
builder.add_edge("search", "generate")

graph = builder.compile()


# ---------------- RUN ----------------
if __name__ == "__main__":
    result = graph.invoke({
        "bot_id": "bot_a",
        "persona": "AI will solve everything"
    })

    print(result)