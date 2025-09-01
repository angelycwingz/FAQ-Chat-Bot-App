import re

FAQS = {
    "hours": "We are open 9am–5pm, Monday to Friday.",
    "contact": "You can reach us at contact@example.com or call 555-1234.",
    "locat": "Our office is at 123 Main Street, Springfield.",
    "hello": "Hello! How can I assist you today?",
    "hi": "Hi there! Ask me anything from our FAQ.",
}

def match_intent(user_message):
    message = user_message.lower()

    for pattern, response in FAQS.items():
        if re.search(re.escape(pattern), message):
            return response
        
    return "Sorry, I don't know the answer to that. Try asking about our hours, location, or contact info."

print(match_intent("how can I contact you"))

