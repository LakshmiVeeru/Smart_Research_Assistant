import os
from dotenv import load_dotenv
from google import genai
import logging
import yaml
import asyncio
from google.genai import types


load_dotenv()
log_level = os.getenv("LogLevel")
logging.basicConfig(filename="log.text",level=log_level,filemode="w")

api_key=os.getenv("API_KEY")

def gemini_Call(user_question,chunks):
    

    client = genai.Client(api_key=api_key)



    # Load YAML file
    file_path = os.getenv("systemprompt_file")
    with open(file_path, "r") as file:
        prompts = yaml.safe_load(file)


    system_prompt = prompts['expert_prompt']['system_prompt']

    #chunks processing into list to pass to llm

    user_message = f"{user_question}\n\nDocument Context:\n" + "\n".join(f"{i+1}. {chunk}" for i, chunk in enumerate(chunks))


    system_content = types.Content(
        role='model',
        parts=[types.Part(text=system_prompt)]
    )
    user_content = types.Content(
        role='user',
        parts=[types.Part(text=user_message)]
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[system_content,user_content]
    )
    

    print(response.text)
    result = response.text
    return result


# gemini_Call("hello how are you",["asd"])