from typing import TypedDict, List
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    values: List[int]
    name: str
    result: str
    
def process_values(state: AgentState) -> AgentState:
    state['result'] = f"Hey {state['name']}! Your sum is {sum(state['values'])}"
    return state

graph = StateGraph(AgentState)

graph.add_node('processor', process_values)

graph.set_entry_point('processor')
graph.set_finish_point('processor')

app = graph.compile()

result = app.invoke({'name': 'Kenny', 'values': [1, 2, 3, 4]})

print("RESULT MULTIPLE INPUTS: ", result['result'])