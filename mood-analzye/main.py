from agents import Agent, Runner, function_tool
from app import config
import asyncio

# --- Tools ---
@function_tool
def analyze_mood(user_input: str) -> str:
    user_input = user_input.lower()
    if any(word in user_input for word in ["sad", "unhappy", "depressed"]):
        return "sad"
    elif any(word in user_input for word in ["stressed", "tense", "anxious"]):
        return "stressed"
    elif any(word in user_input for word in ["happy", "joyful", "excited"]):
        return "happy"
    else:
        return "neutral"

@function_tool
def suggest_activity(mood: str) -> str:
    if mood == "sad":
        return "I suggest taking a walk outside or talking to a close friend."
    elif mood == "stressed":
        return "Try some deep breathing exercises or short meditation."
    else:
        return "You seem fine! Keep doing what makes you feel good."

# --- Agents ---
mood_agent = Agent(
    name="Mood Analyzer Agent",
    instructions="You analyze the user's mood from their message.",
    tools=[analyze_mood]
)

activity_agent = Agent(
    name="Activity Suggestion Agent",
    instructions="You suggest activities if the user feels sad or stressed.",
    tools=[suggest_activity]
)

# --- Runner ---
async def main():
    user_message = input("How are you feeling today? ")

    # Step 1: Analyze mood
    mood_result = await Runner.run(
        starting_agent=mood_agent,
        input=user_message,
        run_config=config
    )
    mood = mood_result.final_output
    print(f"Detected mood: {mood}")

    # Step 2: If mood is sad/stressed, handoff to activity agent
    if mood in ["sad", "stressed"]:
        activity_result = await Runner.run(
            starting_agent=activity_agent,
            input=mood,
            run_config=config
        )
        print(activity_result.final_output)
    else:
        print("No activity suggestion needed.")

if __name__ == "__main__":
    asyncio.run(main())
