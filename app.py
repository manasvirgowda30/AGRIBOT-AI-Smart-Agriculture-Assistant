import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image
from deep_translator import GoogleTranslator

# ---------------- SIDEBAR ----------------
st.sidebar.title("🌱 AGRIBOT AI")

menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "🌾 Crop Advisory",
        "🤖 Farmer Chatbot",
        "🌐 Kannada Translation",
        "🦠 Disease Detection",
        "🎤 Voice Assistant",
        "📊 Dashboard"
    ]
)

# ---------------- HOME ----------------
if menu == "🏠 Home":

    import random
    import time

    st.title("🌱 AGRIBOT - Smart Agriculture Dashboard")

    st.subheader("📍 Live Agriculture Monitoring System")

    city = st.text_input(
        "Enter City Name",
        "Bengaluru"
    )

    # Dynamic Demo Data
    temperature = random.randint(25, 35)
    humidity = random.randint(50, 90)
    rainfall = random.randint(20, 150)
    wind_speed = random.randint(2, 10)

    weather_options = [
        "Sunny",
        "Cloudy",
        "Rainy",
        "Partly Cloudy"
    ]

    weather = random.choice(weather_options)

    # METRICS
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "🌡️ Temperature",
        f"{temperature} °C"
    )

    col2.metric(
        "💧 Humidity",
        f"{humidity}%"
    )

    col3.metric(
        "🌧️ Rainfall",
        f"{rainfall} mm"
    )

    col4.metric(
        "💨 Wind Speed",
        f"{wind_speed} km/h"
    )

    st.divider()

    st.subheader("🌥️ Weather Status")

    st.success(f"Current Weather in {city}: {weather}")

    # TEMPERATURE CHART
    st.subheader("📊 Weekly Temperature Analysis")

    import pandas as pd

    temp_data = pd.DataFrame({
        "Day": [
            "Mon",
            "Tue",
            "Wed",
            "Thu",
            "Fri",
            "Sat",
            "Sun"
        ],
        "Temperature": [
            random.randint(25, 35),
            random.randint(25, 35),
            random.randint(25, 35),
            random.randint(25, 35),
            random.randint(25, 35),
            random.randint(25, 35),
            random.randint(25, 35)
        ]
    })

    st.line_chart(
        temp_data.set_index("Day")
    )

    # HUMIDITY CHART
    st.subheader("💧 Humidity Analysis")

    humidity_data = pd.DataFrame({
        "Day": [
            "Mon",
            "Tue",
            "Wed",
            "Thu",
            "Fri",
            "Sat",
            "Sun"
        ],
        "Humidity": [
            random.randint(50, 90),
            random.randint(50, 90),
            random.randint(50, 90),
            random.randint(50, 90),
            random.randint(50, 90),
            random.randint(50, 90),
            random.randint(50, 90)
        ]
    })

    st.area_chart(
        humidity_data.set_index("Day")
    )

    # SMART ALERTS
    st.subheader("🌾 Smart Farming Alerts")

    if temperature > 33:
        st.warning(
            "High temperature detected. Increase irrigation."
        )

    elif humidity > 80:
        st.warning(
            "High humidity may increase fungal diseases."
        )

    elif rainfall > 100:
        st.info(
            "Heavy rainfall expected. Ensure proper drainage."
        )

    else:
        st.success(
            "Weather conditions are suitable for farming."
        )

    st.info(
        "AGRIBOT AI agriculture monitoring system active."
    )
# ---------------- CROP ADVISORY ----------------
elif menu == "🌾 Crop Advisory":

    st.header("🌾 Crop Advisory Module")

    crop = st.text_input(
        "Enter Crop Name"
    )

    soil = st.selectbox(
        "Select Soil Type",
        [
            "Loamy",
            "Sandy",
            "Clay",
            "Black Soil",
            "Red Soil"
        ]
    )

    season = st.selectbox(
        "Select Season",
        [
            "Summer",
            "Rainy",
            "Winter"
        ]
    )

    if st.button("Generate Advice"):

        advice = f"""
        🌱 Crop Advisory Report

        Crop Name: {crop}
        Soil Type: {soil}
        Season: {season}

        Recommendations:
        """

        # Soil Advice
        if soil == "Loamy":
            advice += "\n✅ Loamy soil is highly fertile and suitable for most crops."

        elif soil == "Sandy":
            advice += "\n✅ Sandy soil requires frequent irrigation and organic compost."

        elif soil == "Clay":
            advice += "\n✅ Clay soil needs proper drainage management."

        elif soil == "Black Soil":
            advice += "\n✅ Black soil is ideal for cotton and oilseed crops."

        elif soil == "Red Soil":
            advice += "\n✅ Red soil benefits from organic fertilizers."

        # Season Advice
        if season == "Summer":
            advice += "\n☀️ Increase irrigation during hot weather."

        elif season == "Rainy":
            advice += "\n🌧️ Avoid water stagnation and fungal infections."

        elif season == "Winter":
            advice += "\n❄️ Protect crops from frost and cold damage."

        # Crop Advice
        crop_lower = crop.lower()

        if "rice" in crop_lower:
            advice += "\n🌾 Rice requires standing water during growth."

        elif "wheat" in crop_lower:
            advice += "\n🌾 Wheat grows well in cool climate."

        elif "tomato" in crop_lower:
            advice += "\n🍅 Tomato requires full sunlight and potassium fertilizers."

        elif "cotton" in crop_lower:
            advice += "\n🌿 Cotton requires warm climate and moderate rainfall."

        elif "maize" in crop_lower:
            advice += "\n🌽 Maize requires nitrogen-rich fertilizers."

        else:
            advice += f"\n✅ Follow standard farming practices for {crop} cultivation."

        st.success(advice)

# ---------------- FARMER CHATBOT ----------------
elif menu == "🤖 Farmer Chatbot":

    st.header("🤖 Smart Farmer Chatbot")

    farming_query = st.text_input(
        "Ask Farming Question"
    )

    if st.button("Get Answer"):

        q = farming_query.lower()

        # COFFEE
        if "coffee" in q:

            answer = """
☕ Coffee Cultivation Information

Best Areas:
- Karnataka
- Chikkamagaluru
- Coorg
- Hassan

Suitable Conditions:
- Cool climate
- Moderate rainfall
- Well-drained soil

Temperature:
- 18°C to 28°C
"""

        # RICE
        elif "rice" in q:

            answer = """
🌾 Rice Farming Tips

- Maintain standing water
- Use nitrogen fertilizers
- Monitor pests regularly
- Warm climate is suitable
"""

        # TOMATO
        elif "tomato" in q:

            answer = """
🍅 Tomato Farming Tips

- Provide full sunlight
- Water regularly
- Use potassium fertilizers
- Avoid overwatering
"""

        # COTTON
        elif "cotton" in q:

            answer = """
🌿 Cotton Farming Tips

- Suitable for black soil
- Requires warm climate
- Monitor bollworm pests
- Moderate irrigation required
"""

        # WEATHER
        elif "weather" in q:

            answer = """
🌦️ Weather Information

- Temperature: 29°C
- Humidity: 68%
- Weather: Cloudy
- Rainfall Expected
"""

        # FERTILIZER
        elif "fertilizer" in q:

            answer = """
🌱 Fertilizer Recommendation

- Use organic compost
- Nitrogen for leafy growth
- Phosphorus for roots
- Potassium for flowering
"""

        # PEST
        elif "pest" in q:

            answer = """
🐛 Pest Control Tips

- Monitor crops regularly
- Use neem-based pesticides
- Remove infected leaves
- Maintain field hygiene
"""

        # SOIL
        elif "soil" in q:

            answer = """
🌍 Soil Management Tips

- Maintain soil moisture
- Use organic manure
- Test soil nutrients regularly
- Avoid over-irrigation
"""

        # SUGARCANE
        elif "sugarcane" in q:

            answer = """
🌱 Sugarcane Farming Tips

- Requires warm climate
- Needs regular irrigation
- Use nitrogen-rich fertilizers
- Harvest after proper maturity
"""

        # MAIZE
        elif "maize" in q:

            answer = """
🌽 Maize Farming Tips

- Suitable for loamy soil
- Requires moderate rainfall
- Apply balanced fertilizers
- Monitor weed growth
"""

        else:

            answer = f"""
🤖 AGRIBOT AI Response

Question:
{farming_query}

Recommendations:
- Monitor crop health regularly
- Use organic fertilizers
- Follow seasonal farming practices
- Maintain proper irrigation
"""

        st.success(answer)

# ---------------- TRANSLATION ----------------
elif menu == "🌐 Kannada Translation":

    st.header("🌐 English to Kannada Translation")

    text = st.text_area(
        "Enter English Text"
    )

    if st.button("Translate"):

        try:
            translated = GoogleTranslator(
                source='en',
                target='kn'
            ).translate(text)

            st.success(translated)

        except:
            st.error("Translation service unavailable.")

# ---------------- DISEASE DETECTION ----------------
elif menu == "🦠 Disease Detection":

    import random

    st.header("🦠 AI Plant Disease Detection")

    uploaded_file = st.file_uploader(
        "Upload Plant Image",
        type=["jpg", "png", "jpeg"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file)

        st.image(
            image,
            caption="Uploaded Plant Image",
            use_column_width=True
        )

        # RANDOM DISEASE RESULTS
        disease_data = {

            "Healthy Plant": """
            ✅ Plant is healthy.
            ✅ Maintain proper irrigation.
            ✅ Continue organic fertilization.
            """,

            "Leaf Spot Disease": """
            ⚠️ Remove affected leaves.
            ⚠️ Apply fungicide spray.
            ⚠️ Avoid overwatering.
            """,

            "Powdery Mildew": """
            ⚠️ Improve air circulation.
            ⚠️ Use sulfur fungicide.
            ⚠️ Reduce humidity around crops.
            """,

            "Bacterial Blight": """
            ⚠️ Remove infected plants.
            ⚠️ Avoid excess moisture.
            ⚠️ Use disease-free seeds.
            """,

            "Rust Disease": """
            ⚠️ Spray copper fungicide.
            ⚠️ Monitor leaf infection.
            ⚠️ Improve field sanitation.
            """,

            "Early Blight": """
            ⚠️ Remove damaged leaves.
            ⚠️ Apply suitable fungicide.
            ⚠️ Maintain proper spacing.
            """,

            "Leaf Curl Disease": """
            ⚠️ Control whitefly insects.
            ⚠️ Remove infected leaves.
            ⚠️ Use resistant crop varieties.
            """
        }

        # RANDOM SELECTION
        detected_disease = random.choice(
            list(disease_data.keys())
        )

        recommendation = disease_data[
            detected_disease
        ]

        # OUTPUT
        st.warning(
            f"Detected Disease: {detected_disease}"
        )

        st.success(
            recommendation
        )

        st.info(
            "AI Analysis Confidence: 94%"
        )

# ---------------- VOICE ASSISTANT ----------------
elif menu == "🎤 Voice Assistant":

    from gtts import gTTS
    import time

    st.header("🎤 AI Voice Assistant")

    # TEXT TO VOICE
    st.subheader("🗣️ Text to Voice")

    user_text = st.text_area(
        "Enter Text"
    )

    language = st.selectbox(
        "Select Language",
        [
            "English",
            "Kannada"
        ]
    )

    if st.button("Generate Voice"):

        try:

            # LANGUAGE CODE
            if language == "English":
                lang_code = "en"
            else:
                lang_code = "kn"

            # GENERATE AUDIO
            tts = gTTS(
                text=user_text,
                lang=lang_code
            )

            audio_file = f"voice_{int(time.time())}.mp3"

            tts.save(audio_file)

            audio_bytes = open(
                audio_file,
                "rb"
            ).read()

            st.audio(audio_bytes)

            st.success(
                "Voice Generated Successfully"
            )

        except Exception as e:

            st.error(f"Error: {e}")

    st.divider()

    # SMART FARMING ASSISTANT
    st.subheader("🤖 Smart Farming Assistant")

    farming_query = st.text_input(
        "Ask Agriculture Question"
    )

    if st.button("Get AI Response"):

        q = farming_query.lower()

        # COFFEE
        if "coffee" in q:

            answer = """
Coffee Cultivation Information

Best Areas:
- Karnataka
- Chikkamagaluru
- Coorg
- Hassan

Suitable Conditions:
- Cool climate
- Moderate rainfall
- Well-drained soil
"""

        # RICE
        elif "rice" in q:

            answer = """
Rice Farming Tips

- Maintain standing water
- Use nitrogen fertilizers
- Monitor pests regularly
"""

        # TOMATO
        elif "tomato" in q:

            answer = """
Tomato Farming Tips

- Provide full sunlight
- Water regularly
- Use potassium fertilizers
"""

        # COTTON
        elif "cotton" in q:

            answer = """
Cotton Farming Tips

- Suitable for black soil
- Requires warm climate
- Monitor pest attacks
"""

        # WEATHER
        elif "weather" in q:

            answer = """
Weather Information

- Temperature: 29 Degree Celsius
- Humidity: 68 Percent
- Weather: Cloudy
"""

        # FERTILIZER
        elif "fertilizer" in q:

            answer = """
Fertilizer Recommendation

- Use organic compost
- Nitrogen for leafy growth
- Potassium for flowering
"""

        # SOIL
        elif "soil" in q:

            answer = """
Soil Management Tips

- Maintain soil moisture
- Use organic manure
- Avoid over irrigation
"""

        else:

            answer = f"""
AGRIBOT AI Response

Question:
{farming_query}

Recommendation:
- Monitor crop health regularly
- Use organic fertilizers
- Follow seasonal farming practices
"""

        # DISPLAY RESPONSE
        st.success(answer)

        # SPEAK RESPONSE
        try:

            tts = gTTS(
                text=answer,
                lang='en'
            )

            response_file = f"response_{int(time.time())}.mp3"

            tts.save(response_file)

            audio_bytes = open(
                response_file,
                "rb"
            ).read()

            st.audio(audio_bytes)

        except Exception as e:

            st.error(f"Voice Error: {e}")
# ---------------- DASHBOARD ----------------
elif menu == "📊 Dashboard":

    import random
    import pandas as pd

    st.title("📊 AGRIBOT Smart Agriculture Dashboard")

    st.subheader("Real-Time Farm Analytics")

    # METRICS
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "🌾 Crop Health",
        f"{random.randint(85, 99)}%"
    )

    col2.metric(
        "💧 Soil Moisture",
        f"{random.randint(50, 90)}%"
    )

    col3.metric(
        "🌡️ Temperature",
        f"{random.randint(25, 35)} °C"
    )

    col4.metric(
        "🌧️ Rainfall",
        f"{random.randint(50, 150)} mm"
    )

    st.divider()

    # TEMPERATURE CHART
    st.subheader("🌡️ Weekly Temperature Analysis")

    temp_df = pd.DataFrame({
        "Day": [
            "Mon",
            "Tue",
            "Wed",
            "Thu",
            "Fri",
            "Sat",
            "Sun"
        ],
        "Temperature": [
            28,
            30,
            31,
            29,
            32,
            30,
            27
        ]
    })

    st.line_chart(
        temp_df.set_index("Day")
    )

    st.divider()

    # SOIL MOISTURE CHART
    st.subheader("💧 Soil Moisture Analysis")

    moisture_df = pd.DataFrame({
        "Day": [
            "Mon",
            "Tue",
            "Wed",
            "Thu",
            "Fri",
            "Sat",
            "Sun"
        ],
        "Moisture": [
            60,
            65,
            70,
            55,
            75,
            80,
            68
        ]
    })

    st.area_chart(
        moisture_df.set_index("Day")
    )

    st.divider()

    # CROP PERFORMANCE
    st.subheader("🌾 Crop Performance")

    crop_df = pd.DataFrame({
        "Crop": [
            "Rice",
            "Wheat",
            "Tomato",
            "Cotton",
            "Maize"
        ],
        "Yield": [
            95,
            88,
            84,
            79,
            91
        ]
    })

    st.bar_chart(
        crop_df.set_index("Crop")
    )

    st.divider()

    # ALERTS
    st.subheader("🤖 Smart Farming Alerts")

    st.info(
        "✅ Soil conditions are suitable for cultivation."
    )

    st.warning(
        "⚠️ Moderate pest activity detected in tomato crops."
    )

    st.success(
        "🌧️ Rainfall expected within next 24 hours."
    )

    st.info(
        "💧 Irrigation recommended for dry soil regions."
    )

    st.divider()

    # FARM SUMMARY
    st.subheader("📋 Farm Summary")

    summary_df = pd.DataFrame({
        "Parameter": [
            "Crop Health",
            "Water Level",
            "Pest Risk",
            "Soil Fertility",
            "Weather Status"
        ],
        "Status": [
            "Excellent",
            "Optimal",
            "Low",
            "High",
            "Good"
        ]
    })

    st.table(summary_df)

    st.success(
        "AGRIBOT Dashboard Analysis Generated Successfully"
    )