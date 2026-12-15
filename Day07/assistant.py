from openai import OpenAI
from dotenv import load_dotenv
import os
from planner import choose_tool
from tools import(
    get_current_time,
    generate_password,
    roll_dice
)

# Step3. Connect the planner

# Load configuration
load_dotenv()

# Create AI Client
client = OpenAI(base_url=os.getenv("BASE_URL"),api_key=os.getenv("API_KEY"))

print("="*40)
print("   AI Assistant:")
print("*"*40)

while True:
    user_input = input("\n You: ")
    if user_input.lower() == "quit":
        print("\nAI: bye! ")
        break
    #Step4. Execute the tool
    tool = choose_tool(user_input)

    if tool == "get_current_time":
        result = get_current_time()
    elif tool == "roll_dice":
        result = roll_dice()
    elif tool == "generate_password":
        result = generate_password()
    else:
        result = None

    #Step5. prepare prompts to send user query, tool result to LLM model.
    prompt = f"""
    The user asked:
    {user_input}
    The tool returned:
    {result}

    Answer the user naturally. 
    Don't add anything else from your side in the answer. 
    if tool is none then, answer it from LLM model.
    """

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("\nAI:",response.choices[0].message.content)