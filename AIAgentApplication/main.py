from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain.tools import tool
#from langchain.agents import create_react_agent
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

load_dotenv()

@tool
def calculator(a:float,b:float)->str:
    """A simple calculator that adds two numbers."""
    print("Tool has been called")
    return f"The sum of {a} and {b} is {a + b}."

def main():
    model=ChatOpenAI(temperature=0.9)
    tools=[calculator]
    agent_executor=create_react_agent(model,tools)

    print("Welcome to the ReAct Agent! Type 'exit' to quit.")
    print("You can ask me anything, and I'll do my best to assist you.")
    while True:
        user_input = input("\nYou: ").strip()
        if user_input == 'quit':
            break
        
        print("\nAssistant: ", end="")
        for chunk in agent_executor.stream(
            {"messages": [HumanMessage(content=user_input)]}
        ):
            if "agent" in chunk and "messages" in chunk["agent"]:
                for message in chunk["agent"]["messages"]:
                        print(message.content, end="")

        print()

if __name__ == "__main__":
    main()