print("Medical Info Assistant")
print("Type 'exit' to quit\n")

#System Restriction
print("This chatbot is only for basic medical information.")
print("It is NOT a doctor and cannot give professional advice.\n")

def get_response(user_input):
    user_input = user_input.lower()

    #Disclaimer
    disclaimer = "\nDisclaimer: I am not a doctor. This is only general information. Please consult a healthcare professional for serious issues."

    #Symptoms handling
    if "headache" in user_input:
        return "You may be experiencing a headache. Try resting, drinking water, and avoiding stress." + disclaimer

    elif "fever" in user_input:
        return "Fever may be due to infection. Stay hydrated, take rest, and monitor your temperature." + disclaimer

    elif "cough" in user_input:
        return "A cough may be due to a cold or irritation. Drink warm fluids and avoid cold items." + disclaimer

    elif "stomach" in user_input or "pain" in user_input:
        return "Stomach pain can have different causes. Eat light food and stay hydrated." + disclaimer

    #Sentiment Detection 
    elif "stress" in user_input or "anxiety" in user_input:
        return "You might be feeling stressed. Try deep breathing, relaxation, or talking to someone you trust." + disclaimer

    elif "sad" in user_input or "depressed" in user_input:
        return "You seem emotionally low. Consider talking to a friend, taking rest, or engaging in relaxing activities." + disclaimer

    #General health
    elif "health" in user_input or "diet" in user_input:
        return "Maintain a balanced diet, exercise regularly, and drink plenty of water." + disclaimer

    #Unknown input
    else:
        return "Sorry, I can only provide basic medical information. Please consult a doctor for accurate advice." + disclaimer


#Continuous Loop
while True:
    user = input("You: ")

    if user.lower() == "exit":
        print("Bot: Stay healthy!")
        break

    response = get_response(user)
    print("Bot:", response)
