import datetime
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

# First-time downloads (run once)
nltk.download('punkt')
nltk.download('stopwords')

# -------------------- USER GREETING --------------------

name = input("Swagat h, enter your name: ")
presentHour = datetime.datetime.now().hour

if 5 <= presentHour < 12:
    print("Good morning,", name)
elif 12 <= presentHour < 17:
    print("Good afternoon,", name)
elif 17 <= presentHour < 21:
    print("Good evening,", name)
else:
    print("Good night,", name)

print("\nNamaste! Welcome to NLP ChatBot 🤖")
print("Type 'bye' to exit\n")

# -------------------- NLP SETUP --------------------

stop_words = set(stopwords.words('english'))

def preprocess(text):
    tokens = word_tokenize(text.lower())
    filtered = [word for word in tokens if word.isalnum() and word not in stop_words]
    return filtered

# -------------------- RESPONSES --------------------

responses = {
    "greeting": "Hello! Kaise ho? 😊",
    "how_are_you": "Main bilkul badhiya hu 😄",
    "identity": "Main tumhara NLP based chatbot hu 🤖",
    "motivation": "Consistency hi success ka secret hai 🚀",
    "study": "Roz thoda padho, bada result milega 📚",
    "bye": "Goodbye! Have a great day 👋"
}

# -------------------- RESPONSE LOGIC --------------------

def getResponse(userInput):
    words = preprocess(userInput)

    if any(word in words for word in ["hello", "hi", "hey"]):
        return responses["greeting"]

    elif "how" in words and "you" in words:
        return responses["how_are_you"]

    elif any(word in words for word in ["who", "name"]):
        return responses["identity"]

    elif any(word in words for word in ["motivate", "motivation"]):
        return responses["motivation"]

    elif any(word in words for word in ["study", "exam", "read"]):
        return responses["study"]

    elif "bye" in words:
        return responses["bye"]

    return "Samajh nahi aaya 😅 (I am still learning...)"

# -------------------- CHAT LOOP --------------------

while True:
    userInput = input("You: ")

    reply = getResponse(userInput)
    print("Bot:", reply)

    if "bye" in userInput.lower():
        break