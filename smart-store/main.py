from agents import Agent, Runner, function_tool
from app import config
# Simple knowledge base
products = {
    "headache": ("Pain Relief Tablet", "This helps reduce pain and provide relief for headaches."),
    "fever": ("Paracetamol", "Effective for lowering body temperature and reducing discomfort."),
    "cough": ("Cough Syrup", "Soothes the throat and reduces coughing."),
    "cold": ("Decongestant", "Helps relieve stuffy nose and common cold symptoms."),
    "stomach ache": ("Antacid", "Relieves indigestion and stomach discomfort."),
}

@function_tool
def suggest_product(user_input: str) -> str:
    user_input = user_input.lower()
    for keyword, (product, reason) in products.items():
        if keyword in user_input:
            return f"I suggest: {product}. Why? {reason}"
    return "Sorry, I couldn’t find a suitable product for your need."


agent = Agent(
    name="Smart Store Agent",
    instructions="You are a helpful store assistant that suggests products based on user needs.",
    tools=[suggest_product]
)

if __name__ == "__main__":
    print("🤖 Welcome to Smart Store Agent! (type 'exit' to quit)")
    while True:
        user_need = input("Tell me your need: ")
        if user_need.lower() == "exit":
            print("Goodbye! Stay healthy!")
            break

        result = Runner.run_sync(
            agent,
            user_need,
            run_config=config
        )
        print(result.final_output)
