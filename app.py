import google.generativeai as genai

genai.configure(api_key="YOUR_API_KEY")

model = genai.GenerativeModel("gemini-pro")

def generate_response(prompt):
    response = model.generate_content(prompt)
    return response.text

if __name__ == "__main__":
    user_input = input("Enter prompt: ")
    print(generate_response(user_input))