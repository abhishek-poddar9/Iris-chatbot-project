import pickle

# Load trained model
with open("iris_model.pkl", "rb") as file:
    model = pickle.load(file)

species_names = ["Setosa", "Versicolor", "Virginica"]

print("==========================================")
print(" Welcome to Iris Flower Classification Bot ")
print("==========================================")
print("Type 'hi', 'help', 'predict', or 'exit'")

while True:
    user_input = input("\nYou: ").strip().lower()

    # Rule-based chatbot responses
    if user_input in ["hi", "hello", "hey"]:
        print("Bot: Hello! I am an Iris Flower Classification chatbot.")
        print("Bot: I can predict the flower species based on measurements.")
    
    elif user_input == "help":
        print("Bot: Available commands:")
        print("Bot: 1. hi / hello - Greeting")
        print("Bot: 2. help - Show available commands")
        print("Bot: 3. predict - Predict iris flower species")
        print("Bot: 4. exit - Close the chatbot")
    
    elif user_input == "predict":
        try:
            print("Bot: Please enter the following flower measurements in cm.")
            sepal_length = float(input("Enter Sepal Length: "))
            sepal_width = float(input("Enter Sepal Width: "))
            petal_length = float(input("Enter Petal Length: "))
            petal_width = float(input("Enter Petal Width: "))

            # Conditions for valid input
            if sepal_length <= 0 or sepal_width <= 0 or petal_length <= 0 or petal_width <= 0:
                print("Bot: Error! All values must be greater than 0.")
            else:
                sample = [[sepal_length, sepal_width, petal_length, petal_width]]
                prediction = model.predict(sample)[0]
                predicted_species = species_names[prediction]

                print(f"Bot: The predicted Iris flower species is {predicted_species}.")
        
        except ValueError:
            print("Bot: Error! Please enter valid numeric values only.")
    
    elif user_input == "exit":
        print("Bot: Thank you for using Iris Flower Classification Bot. Goodbye!")
        break
    
    else:
        print("Bot: Sorry, I did not understand that.")
        print("Bot: Please type 'help' to see available commands.")