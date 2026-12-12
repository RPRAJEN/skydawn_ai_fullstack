
# Step 1: Import required libraries

from openai import OpenAI, RateLimitError, APIConnectionError
from dotenv import load_dotenv


# Step 2: Load environment variables
# load_dotenv()
load_dotenv()

# Step 3: Create AI client
client = OpenAI()

# Step 4: Define the AI instructions
instructions = """
You are SkyDawn Logistics AI Assistant.

You help users with:
1. Delivery management
2. Logistics operations
3. Delivery delays
4. Transportation
5. Parcel delivery

Explain everything in simple language.
"""

# Step 5: Get a question from the user
question = input("Ask SkyDawn AI: ")

# Step 6: Send the question to the AI model
try:
    response = client.responses.create(
        model="gpt-5.5",
        instructions=instructions,
        input=question
    )

    # Step 7: Display the AI response
    print("\nSkyDawn AI Response:")
    print("response.output_text")
except RateLimitError:

    print("\nAPI credits are exhausted.")
    print("Please check your OpenAI API billing.")

except APIConnectionError:

    print("\nUnable to connect to the AI service.")
    print("Please check your internet connection.")

except Exception as error:

    print("\nSomething went wrong:")
    print(error)