def interactive_chatbot():
    # Mapping unique keyword phrases to specific system replies
    CONVERSATION_MAP = {
        "hello": "Greetings! How can I assist you with your tasks today?",
        "hi": "Hello there! Hope you are having a productive day.",
        "how are you": "As an AI, I don't have feelings, but I am running optimally! How are you?",
        "what is your name": "I am AlphaBot, your automated terminal assistant.",
        "help": "You can talk to me by saying 'hello', asking 'how are you', or typing 'bye' to exit."
    }

    print("🤖 Chatbot: System Initialized. Type your message below (type 'bye' or 'exit' to quit).")
    
    while True:
        # Capture input and normalize formatting
        raw_input = input("\nYou: ").strip().lower()
        
        # Break condition
        if raw_input in ["bye", "goodbye", "exit", "quit"]:
            print("🤖 Chatbot: Goodbye! Have a wonderful day ahead.")
            break
            
        # Match user text against our conversational triggers
        found_reply = False
        for trigger_phrase, dynamic_reply in CONVERSATION_MAP.items():
            if trigger_phrase in raw_input:
                print(f"🤖 Chatbot: {dynamic_reply}")
                found_reply = True
                break
                
        # Fallback clause for unrecognized inputs
        if not found_reply:
            print("🤖 Chatbot: I'm not sure I understand that phrase completely. Could you try rephrasing?")

if __name__ == "__main__":
    interactive_chatbot()