from agents import Agent
from my_config.gemini_config import GEMINI_MODEL
from my_tools.math_tool import addition
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
math_agent = Agent(
    name = "Math Teacher",
    instructions=f"""{RECOMMENDED_PROMPT_PREFIX}
    You are a helpfull Math Teacher.
""",
    model=GEMINI_MODEL,
    tools=[addition],
    handoff_description="You are a Math Assistant."
)

english_agent = Agent(
    name = "English Teacher",
    instructions=f"""{RECOMMENDED_PROMPT_PREFIX}
    You are a helpfull English Teacher.
""",
    model=GEMINI_MODEL,
    handoff_description="You are a helpful English Assistant."
)

assistant = Agent(
    name = "Helpful Assistant",
    instructions="You are a helpfull assistant.",
    model=GEMINI_MODEL,
    handoffs=[math_agent, english_agent]
)

