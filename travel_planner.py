import os
from crewai import Agent, Task, Crew

# Check API key
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY environment variable is not set.")

# Ask user for city
city = input("Enter a city: ")

# Create Agent
travel_planner = Agent(
    role="Travel Planner",
    goal=f"Recommend the best places to visit in {city}.",
    backstory=(
        "You are an experienced travel planner who helps first-time visitors "
        "discover the most interesting attractions in new cities. "
        "You focus on famous landmarks, cultural sites, and memorable experiences "
        "that travelers should not miss."
    ),
    verbose=True
)

# Create Task
travel_task = Task(
    description=(
        f"Suggest exactly 3 places to visit in {city}. "
        "Choose popular attractions suitable for tourists."
    ),
    expected_output=(
        "A numbered list of exactly 3 places to visit in the city. "
        "Each place should include a one-sentence explanation of why it is worth visiting."
    ),
    agent=travel_planner
)

# Create Crew
crew = Crew(
    agents=[travel_planner],
    tasks=[travel_task],
    verbose=True
)

# Execute
result = crew.kickoff()

# Display result
print("\nTravel Recommendations:\n")
print(result)