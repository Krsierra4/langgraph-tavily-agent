from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class AgentState(TypedDict):
    number1: int
    number2: int
    operation: str
    finalNumber: int
    
def adder(state: AgentState) -> AgentState:
    """this node sum both numbers"""
    state['finalNumber'] = state['number1'] + state['number2']
    return state

def substractor(state: AgentState) -> AgentState:
    """this node rest both numbers"""
    state['finalNumber'] = state['number1'] - state['number2']
    return state

def decide_next_node(state: AgentState) -> AgentState:
    """decides the next node"""
    if state['operation'] == '+':
        return 'addition_operation'
    elif state['operation'] == '-':
        return 'subtration_operation'

graph = StateGraph(AgentState)
graph.add_node('add_node', adder)
graph.add_node('substract_node', substractor)
graph.add_node('router_node', lambda state:state)

graph.add_edge(START, 'router_node')

graph.add_conditional_edges(
    'router_node',
    decide_next_node,
    {
      'addition_operation': 'add_node',
      'subtration_operation': 'substract_node'
    }
)

graph.add_edge('add_node', END)
graph.add_edge('substract_node', END)

app = graph.compile()

initial_state = AgentState(number1 = 10, number2 = 5, operation = '-')
result = app.invoke(initial_state)

print(result['finalNumber'])