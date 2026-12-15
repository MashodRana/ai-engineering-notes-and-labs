import os
from dotenv import load_dotenv

load_dotenv(override=True)
OPENROUTER_KEY = os.getenv("OPENROUTER_KEY")


from langchain.agents import create_agent
from langchain_openrouter import ChatOpenRouter


llm = ChatOpenRouter(
    model="qwen/qwen4-35b-a3b:floor",
    api_key=OPENROUTER_KEY
)

simple_agent = create_agent(
    model=llm,
    system_prompt="You are a helpful assistant who explains technical concepts clearly and concisely.",
)

messages = {
    "messages":[
        {"role": "user", "content": "Explain the Model Context Protocol in two sentences for a Python developer."}
    ]
}

resp = simple_agent.invoke(messages)

print(resp["messages"][-1].content)