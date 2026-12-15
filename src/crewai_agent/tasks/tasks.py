
from crewai import Task
from src.crewai_agent.agents import researcher_agent

topic = "Generative AI and Agentic AI"

research_task = Task(
    description=(
        f"Conduct detailed research on the topic: {topic}.\n"
        "Investigate the fundamentals, working principles, "
        "real-world applications, advantages, limitations, "
        "and recent developments.\n"
        "Use reliable sources and organize the findings "
        "into clear sections."
    ),

    expected_output=(
        f"A detailed research report about {topic}, including:\n"
        "1. Introduction and definition\n"
        "2. Core concepts and architecture\n"
        "3. How it works\n"
        "4. Real-world applications\n"
        "5. Advantages and limitations\n"
        "6. Conclusion and references"
    ),

    agent=researcher_agent,

    async_execution=False,

    output_file="output.md"
)
