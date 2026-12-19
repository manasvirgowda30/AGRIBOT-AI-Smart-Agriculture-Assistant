from deep_translator import GoogleTranslator

# Crop Advisory
def generate_advice(crop, soil, season):

    advice = f"\nCrop: {crop}\n"
    advice += f"Soil Type: {soil}\n"
    advice += f"Season: {season}\n\n"

    if crop.lower() == "rice":
        advice += "- Maintain proper water level.\n"
        advice += "- Use nitrogen fertilizers.\n"

    elif crop.lower() == "wheat":
        advice += "- Use well-drained soil.\n"
        advice += "- Add phosphorus fertilizers.\n"

    elif crop.lower() == "tomato":
        advice += "- Ensure full sunlight.\n"
        advice += "- Maintain plant spacing.\n"

    else:
        advice += "- Follow standard farming practices.\n"

    # Soil Advice
    if soil.lower() == "loamy":
        advice += "- Loamy soil is highly fertile.\n"

    elif soil.lower() == "sandy":
        advice += "- Improve water retention.\n"

    elif soil.lower() == "clay":
        advice += "- Ensure proper drainage.\n"

    # Season Advice
    if season.lower() == "summer":
        advice += "- Irrigate frequently in summer.\n"

    elif season.lower() == "rainy":
        advice += "- Avoid water stagnation.\n"

    elif season.lower() == "winter":
        advice += "- Protect crops from frost.\n"

    return advice


# Chatbot
def chatbot_response(question):

    question = question.lower()

    if "rice" in question:
        return "Rice requires standing water and warm climate."

    elif "wheat" in question:
        return "Wheat grows well in cool climate and fertile soil."

    elif "tomato" in question:
        return "Tomato requires sunlight and regular watering."

    else:
        return "Use proper irrigation, fertilizers, and pest control."


# Kannada Translation
def translate_text(text):

    try:
        translated = GoogleTranslator(
            source='en',
            target='kn'
        ).translate(text)

        return translated

    except:
        return "Translation service unavailable."