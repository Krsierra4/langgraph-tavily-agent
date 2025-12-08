from typing import Dict, TypedDict
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    message: str
    
def compliment_node(state: AgentState) -> AgentState:
    state['message'] = f"{state['message']}, you're doing an amazing job learning LangGraph."
    return state

graph = StateGraph(AgentState)

graph.add_node('compliment', compliment_node)

graph.set_entry_point('compliment')
graph.set_finish_point('compliment')

app = graph.compile()

result = app.invoke({'message': 'Kenny'})

print("RESULT EXERCISE: ", result['message'])