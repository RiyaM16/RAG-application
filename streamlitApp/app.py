from langchain_community.llms import Ollama
import datetime
import streamlit as st

st.title("Chatbot using Llama3")
llm = Ollama(model="llama3")
print("Model initialized")
a = datetime.datetime.now()
prompt = st.text_area("Enter your prompt:")
if st.button("Generate"):
    if prompt:
        with st.spinner("Generating response....."):
            # st.write(llm.invoke(prompt, stop=['<|eot_id|>']))
            st.write_stream(llm.stream(prompt, stop=['<|eot_id|>']))
b = datetime.datetime.now()
print('Time taken to respond - ' + str((b-a).total_seconds()))