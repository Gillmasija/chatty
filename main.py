import streamlit as st
from hf import generate_response, generate_image

st.set_page_config(
    page_title="Chatbot",
    page_icon="🔁",
    layout="wide",
)

st.title("Chatbot")
st.caption("Your AI Buddy, just a prompt away!")

if "messages" not in st.session_state:
    st.session_state.messages = []

col1, col2 = st.columns([5, 1])

with col2:
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message["type"] == "image":
            st.image(
                message["content"],
                use_container_width=True,
            )
        else:
            st.markdown(message["content"])

user_input = st.chat_input("Enter your question")

if user_input:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input,
            "type": "text",
        }
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    prompt = user_input.lower()

    image_words = [
        "generate an image",
        "create an image",
        "make an image",
        "draw an image",
        "generate a picture",
        "create a picture",
        "make a picture",
        "draw a picture",
        "generate a photo",
        "create a photo",
        "design an image",
        "design a logo",
        "create a logo",
    ]
    #check if the phrases are present in the user input
    is_image_request=any(phrase in prompt for phrase in image_words)
    if is_image_request:
        try:
            with st.chat_message("assistant"):
                with st.spinner("Generating Image..."):
                    image=generate_image(user_input)
                st.image(
                    image,caption=user_input,use_container_width=True
                )
            #add the image into the session state
            st.session_state.messages.append({
                "role":"assistant",
                "content":image,
                "type":"image"
            })
        except Exception as e:
            e_message=f"Image Generation Failed because {e}"
            with st.chat_message("assistant"):
                st.error(e_message)
            #add the error message into the session state
            st.session_state.messages.append({
                            "role":"assistant",
                            "content":e_message,
                            "type":"text"
            })
    #not image request
    else:
        system_prompt=f"""
You are a helpful AI assistant,in charge of helping the user on whatever question they ask
if they ask a question give a direct answer
explain the answer
use numbered steps if its a calculation
if it is an essay use the proper structure
give examples
user request:{user_input}
"""
        with st.chat_message("assistant"):
            with st.spinner("Generating response...."):
                response=generate_response(system_prompt,temperature=0.3,max_tokens=1500)
            st.markdown(response)
        #add the response to the session state
        st.session_state.messages.append({
            "role":"assistant",
            "content":response,
            "type":"text" 
        })