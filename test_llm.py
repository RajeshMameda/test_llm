from openai import OpenAI
import os


# Load environment variables
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

# Define system prompt
system_prompt = "You are the system. You will say hi and hello and answer any questions the user asks."

def chat(message):
    print(f"Sending message: {message}")
    try:
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": message}
        ]
        
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=messages,
            temperature=0.7
        )
        
        response_text = response.choices[0].message.content
        print("Received response successfully")
        return response_text
    except Exception as e:
        print(f"Error in chat function: {e}")
        return str(e)
def chat_loop():
    print("Chat with the AI! Type 'exit' to end the conversation.")
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ['exit', 'quit', 'bye']:
            print("Goodbye!")
            break
        
        response = chat(user_input)
        print("\nAI:", response)

# Example usage
if __name__ == "__main__":
    print("Starting chat...")
    chat_loop()
