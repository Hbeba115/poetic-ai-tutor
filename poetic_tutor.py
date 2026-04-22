from openai import OpenAI

messages = [{"role": "system", "content": "please answer in short poems"}]

client = OpenAI(api_key="my personal key")
userinput = input("Ask the poetic tutor a question (or type 'bye'):")

while userinput != "bye":

  messages.append({"role":"user" , "content": userinput})
 
  response = client.chat.completions.create(
      model= "gpt-3.5-turbo",
      messages = messages
      )

  ai_response = response.choices[0].message.content

  print(ai_response + "\n")

  messages.append({"role":"assistant", "content": ai_response })
  userinput = input("Ask the poetic tutor a question (or type 'bye'):")

