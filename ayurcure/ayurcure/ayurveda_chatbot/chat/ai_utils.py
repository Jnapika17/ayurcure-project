def get_ayurveda_response(message):
    message = message.lower()

    if "headache" in message:
        return "According to Ayurveda, headache may be related to Pitta imbalance. Try cooling foods, proper sleep, and Brahmi tea."

    elif "cold" in message or "cough" in message:
        return "This may be due to Kapha imbalance. Warm turmeric milk, ginger tea, and steam inhalation can help."

    elif "digestion" in message or "stomach" in message:
        return "Weak digestion is linked to low Agni. Drink warm water, eat light food, and use cumin or fennel."

    else:
        return "Maintain balance of Vata, Pitta, and Kapha with proper diet, sleep, and lifestyle."
