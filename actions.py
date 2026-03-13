import random
import datetime
import requests

WEATHER_API_KEY = "406f75ba048603563ed2e5750ac8de9e"

def action_flip_coin():
    result = random.choice(["HEADS", "TAILS"])
    return f"I flipped a coin... It's {result}! 🪙"

def action_tell_joke():
    try:
        response = requests.get("https://v2.jokeapi.dev/joke/Any?type=single")
        data = response.json()
        if data["type"] == "single":
            return f"{data['joke']} 😄"
        else:
            return f"{data['setup']} ... {data['delivery']} 😄"
    except:
        return "Why don't scientists trust atoms? Because they make up everything! 😄"

def action_get_time():
    now = datetime.datetime.now()
    return f"Current time is {now.strftime('%I:%M %p')} and date is {now.strftime('%B %d, %Y')}."

def action_timer(minutes=1):
    return f"Timer set for {minutes} minutes! I'll remind you when it's done. ⏱️"

def action_distance():
    return "Please share the starting point and destination and I'll calculate the distance for you! 📍"

def action_exchange_rate():
    try:
        response = requests.get("https://open.er-api.com/v6/latest/USD")
        data = response.json()
        inr = data['rates']['INR']
        eur = data['rates']['EUR']
        gbp = data['rates']['GBP']
        return f"Latest exchange rates (base USD) — INR: {inr}, EUR: {eur}, GBP: {gbp} 💱"
    except:
        return "Unable to fetch exchange rates right now. Please try again later!"

def action_greeting():
    greetings = [
        "Hello! How can I help you today? 😊",
        "Hi there! What can I do for you? 👋",
        "Hey! How can I assist you today? 🌟",
    ]
    return random.choice(greetings)

def action_goodbye():
    responses = [
        "Goodbye! Have a great day! 👋",
        "See you later! Take care! 😊",
        "Bye! Feel free to come back anytime! 🌟",
    ]
    return random.choice(responses)

def action_calories():
    return "Please specify the food item and quantity, and I'll look up the calorie count for you! 🥗"

def action_fun_fact():
    try:
        response = requests.get("http://numbersapi.com/random/trivia")
        return f"Fun fact: {response.text} 🤓"
    except:
        return "Did you know? Honey never spoils. Archaeologists found 3000 year old honey in Egyptian tombs! 🍯"

def action_definition(word="word"):
    try:
        response = requests.get(f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}")
        data = response.json()
        definition = data[0]['meanings'][0]['definitions'][0]['definition']
        return f"Definition: {definition} 📖"
    except:
        return "Please specify the word you want to look up and I'll find its definition! 📖"

def action_next_holiday():
    try:
        year = datetime.datetime.now().year
        response = requests.get(f"https://date.nager.at/api/v3/PublicHolidays/{year}/IN")
        data = response.json()
        today = datetime.datetime.now().date()
        for holiday in data:
            holiday_date = datetime.datetime.strptime(holiday['date'], "%Y-%m-%d").date()
            if holiday_date >= today:
                return f"Next holiday in India: {holiday['localName']} on {holiday['date']} 🎉"
        return "No upcoming holidays found for this year!"
    except:
        return "Unable to fetch holiday information right now. Please try again later!"

def action_weather(city="Hyderabad"):
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()
        temp = data['main']['temp']
        description = data['weather'][0]['description']
        humidity = data['main']['humidity']
        return f"Weather in {city}: {description}, Temperature: {temp}°C, Humidity: {humidity}% 🌤️"
    except:
        return "Please specify the city name and I'll fetch the weather for you! 🌤️"

def action_default():
    return "I'm not sure how to help with that. Can you rephrase or provide more details?"

# Intent to action mapping
def execute_action(intent):
    actions = {
        "flip_coin": action_flip_coin,
        "tell_joke": action_tell_joke,
        "date": action_get_time,
        "timer": action_timer,
        "distance": action_distance,
        "exchange_rate": action_exchange_rate,
        "greeting": action_greeting,
        "goodbye": action_goodbye,
        "calories": action_calories,
        "fun_fact": action_fun_fact,
        "definition": action_definition,
        "next_holiday": action_next_holiday,
        "weather": action_weather,
    }

    action = actions.get(intent)
    if action:
        return action()
    return None