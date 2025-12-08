from typing import Dict, TypedDict
from langgraph.graph import StateGraph

# Agent state
class AgentState(TypedDict):
    message: str

# Node
def greeting_node(state: AgentState) -> AgentState:
    """Simple node that adds a gretting message to the state"""
    state['message'] = 'Hey ' + state['message'] + ' have a good day, you are the best.'
    return state


# Initialization
graph = StateGraph(AgentState)

#setting node
graph.add_node('greeter', greeting_node)

# Entry and Finish point
graph.set_entry_point('greeter')
graph.set_finish_point('greeter')

# Compile the graph
app = graph.compile()

result = app.invoke({'message': 'Kenny'})

print('RESULT: ', result['message'])




