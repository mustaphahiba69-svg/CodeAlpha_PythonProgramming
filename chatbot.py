def chatbot():
    while True:
      message = input("You: ").lower().strip()

      if message == "hello" :
         print("Chatbot: Hi!")
      elif message == "how are you":
         print("Chatbot: I'm fine, thanks!")
      elif message == "bye":
         print("Chatbot: Goodbye")
         break
      else :
         print("Chatbot: I do not understand.")
chatbot()         
