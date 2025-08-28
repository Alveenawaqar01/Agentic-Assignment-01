import asyncio
from agents import Agent, Runner, function_tool
from app import config

# --- Tools ---
@function_tool
def get_capital(country: str) -> str:
    capitals = {
        "pakistan": "Islamabad",
        "india": "New Delhi",
        "usa": "Washington, D.C.",
        "france": "Paris",
        "japan": "Tokyo"
    }
    return capitals.get(country.lower(), "Unknown capital")

@function_tool
def get_language(country: str) -> str:
    languages = {
        "pakistan": "Urdu",
        "india": "Hindi",
        "usa": "English",
        "france": "French",
        "japan": "Japanese"
    }
    return languages.get(country.lower(), "Unknown language")

@function_tool
def get_population(country: str) -> str:
    populations = {
        "pakistan": "240 million",
        "india": "1.4 billion",
        "usa": "331 million",
        "france": "67 million",
        "japan": "125 million"
    }
    return populations.get(country.lower(), "Unknown population")

# --- Orchestrator Agent ---
country_info_agent = Agent(
    name="Country Info Orchestrator",
    instructions="You provide capital, language, and population of a given country.",
    tools=[get_capital, get_language, get_population]
)

# --- Runner ---
async def main():
    country = input("Enter a country name: ")

    capital_result = await Runner.run(
        starting_agent=country_info_agent,
        input=f"capital of {country}",
        run_config=config
    )
    language_result = await Runner.run(
        starting_agent=country_info_agent,
        input=f"language of {country}",
        run_config=config
    )
    population_result = await Runner.run(
        starting_agent=country_info_agent,
        input=f"population of {country}",
        run_config=config
    )

    print("--- Country Information ---")
    print(f"Capital: {capital_result.final_output}")
    print(f"Language: {language_result.final_output}")
    print(f"Population: {population_result.final_output}")

if __name__ == "__main__":
    asyncio.run(main())
