import asyncio
import os

from dotenv import load_dotenv
from pydantic import BaseModel, Field

from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_openrouter import ChatOpenRouter
from langgraph.checkpoint.memory import InMemorySaver


load_dotenv(override=True)

OPENROUTER_KEY = os.getenv("OPENROUTER_KEY")


TOPICS = {
    "langgraph state": (
        "State is the shared data structure that flows through nodes "
        "in a LangGraph workflow."
    ),
    "node": (
        "A Node is a function or runnable that reads State "
        "and returns a State update."
    ),
    "conditional edge": (
        "A Conditional Edge chooses the next Node "
        "based on the current State."
    ),
}


@tool
def lookup_topic(topic: str) -> str:
    """Look up a topic in the course knowledge base."""

    normalized_topic = topic.strip().lower()

    return TOPICS.get(
        normalized_topic,
        f"The topic '{topic}' was not found in the knowledge base.",
    )


class EvaluatorOutput(BaseModel):
    feedback: str = Field(
        description="Specific feedback about the assistant's answer."
    )
    success_criteria_met: bool = Field(
        description="Whether the success criteria have been met."
    )


llm = ChatOpenRouter(
    model="qwen/qwen4-35b-a3b:floor",
    api_key=OPENROUTER_KEY,
)


worker = create_agent(
    model=llm,
    system_prompt=(
        "You are a helpful course assistant. "
        "Use the available tools to answer the user's question. "
        "Make sure your answer satisfies the user's success criteria."
    ),
    tools=[lookup_topic],
    checkpointer=InMemorySaver(),
)


evaluator = llm.with_structured_output(EvaluatorOutput)


async def evaluate(
    task: str,
    success_criteria: str,
    assistant_reply: str,
    tools_used: list[str],
) -> EvaluatorOutput:
    evaluation_prompt = f"""
You are an evaluator for an AI assistant.

User task:
{task}

Success criteria:
{success_criteria}

Tools used:
{", ".join(tools_used) or "No tools used"}

Assistant reply:
{assistant_reply}

Check whether the assistant reply satisfies every success criterion.
Give concise, specific feedback.
"""

    return await evaluator.ainvoke(evaluation_prompt)


async def run_task() -> None:
    task = "Explain LangGraph State in simple terms using the course knowledge base."

    success_criteria = (
        "The answer must explain that State is shared data "
        "and that it flows through nodes."
    )

    config = {
        "configurable": {
            "thread_id": "evaluator-demo",
        }
    }

    next_message = task

    for attempt in range(1, 3):
        result = await worker.ainvoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": next_message,
                    }
                ]
            },
            config=config,
        )

        assistant_reply = result["messages"][-1].content

        tools_used = [
            tool_call["name"]
            for message in result["messages"]
            for tool_call in (getattr(message, "tool_calls", None) or [])
        ]

        verdict = await evaluate(
            task=task,
            success_criteria=success_criteria,
            assistant_reply=assistant_reply,
            tools_used=tools_used,
        )

        print(f"\nAttempt: {attempt}")
        print(f"Assistant: {assistant_reply}")
        print(f"Evaluator feedback: {verdict.feedback}")
        print(f"Criteria met: {verdict.success_criteria_met}")

        if verdict.success_criteria_met:
            break

        next_message = (
            "Your previous answer did not satisfy the success criteria.\n\n"
            f"Evaluator feedback: {verdict.feedback}\n\n"
            "Try the task again and improve the answer."
        )


if __name__ == "__main__":
    asyncio.run(run_task())