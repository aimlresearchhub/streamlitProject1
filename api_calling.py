from google import genai

from dotenv import load_dotenv
import os,io
from gtts import gTTS

load_dotenv()


api_key=os.getenv("GEMINI_API_KEY")

client=genai.Client(api_key=api_key)


def note_generator(images):
    prompt ="""Summarize the picture in note format in language Bangla at  max 200 words
                make sure to add necessary markdown to differentiate different sections"""
    response=client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images,prompt]
    )
    return response.text




def audio_transcription(text):
    speech=gTTS(text,lang='en',slow=False)
    audio_buffer=io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer






def quize_generator(image,difficulty):
    prompt =f"""Generate 10 quizzes based on the {difficulty}. 
    Make sure to add markdown to differentiate the options.Add correct answer too,after the quiz """
    response=client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[image,prompt]
    )
    return response.text







# from google import genai

# from dotenv import load_dotenv
# import os

# load_dotenv()

# api_key=os.getenv("GEMINI_API_KEY")

# client=genai.Client(api_key=api_key)


# def note_generator(images):
#     client.models.generate_content(
#         model="gem"

#     )