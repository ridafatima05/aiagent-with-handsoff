from agents import Runner, set_tracing_disabled
from my_agents.math_agent import math_agent

set_tracing_disabled(True)

result = Runner.run_sync(
    starting_agent=math_agent,
    input="2+2?",
)

print(result.final_output)