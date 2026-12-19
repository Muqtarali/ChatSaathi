from langgraph.graph import StateGraph,START, END
from typing import TypedDict, Literal, Annotated
from langchain_groq.chat_models import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage,BaseMessage
import operator
from dotenv import load_dotenv
from langgraph.checkpoint.memory import InMemorySaver, MemorySaver
from langgraph.graph.message import add_messages

load_dotenv()

model = ChatGroq(
    model='openai/gpt-oss-20b',
    temperature=0.2,
)

from langgraph.graph.message import add_messages

class ChatState(TypedDict):

    messages: Annotated[list[BaseMessage], add_messages]

def chat_node(state: ChatState) -> ChatState:
    response = model.invoke(state["messages"])
    return {"messages": [response]}

checkpointer = InMemorySaver()
graph = StateGraph(ChatState)

# add nodes
graph.add_node('chat_node', chat_node)

graph.add_edge(START, 'chat_node')
graph.add_edge('chat_node', END)

chatbot = graph.compile()

chatbot = graph.compile(checkpointer=checkpointer)
