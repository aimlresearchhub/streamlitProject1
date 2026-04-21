import streamlit as st
from api_calling import note_generator,audio_transcription,quize_generator

from PIL import Image
st.title(" Note Summary and Quiz Genaration ")

st.markdown("Upload upto 3 images to generate Note summary and Quizzes")

st.divider()

with st.sidebar:
    st.header("Controls")
    images=st.file_uploader(

        "Upload the photos of you note ",
        type=['jpg','jpeg','png'],
        accept_multiple_files=True
    )

    pil_images=[]
    for img in images :
        pil_img=Image.open(img)
        pil_images.append(pil_img)




    if images:
        if len(images)>3:
            st.error("Upload at max 3 images")

        else:
            col=st.columns(len(images))
            st.subheader("Uploaded images")
            for i,img in enumerate(images):
                with col[i]:
                    st.image(img)


    selectOption=st.selectbox(
        "Enter th difficult of your quiz ",
        ("Easy","Medium","Hard"),
        index=None
    )


    pressed= st.button("Click the button to initiate AI ",type="primary")

if pressed:
    if not images:
        st.error("You must upload 1 image")
    if not selectOption:
        st.error("You must select a difficulty ")


    if images and selectOption:

        with st.container(border=True):
            st.subheader("Your note")
            with st.spinner("AI is Writing Notes For You "):
                generator_note=note_generator(pil_images)
                st.markdown(generator_note)

        with st.container(border=True):
            st.subheader("Audio Transcritions")
            with st.spinner("AI is Created Audio For You "):
                generator_notes=generator_note.replace("#","")
                generator_notes=generator_note.replace("*","")
                generator_notes=generator_note.replace("_","")
                generator_notes=generator_note.replace("`","")
                audio_transcription=audio_transcription(generator_note)
                st.audio(audio_transcription)

        with st.container(border=True):
            st.subheader(f"Quiz {selectOption} Difficulty ")
            with st.spinner("AI is Created Quizes For You "):
                quizzes=quize_generator(pil_images,selectOption)
                st.markdown(quizzes)



# audio generate 