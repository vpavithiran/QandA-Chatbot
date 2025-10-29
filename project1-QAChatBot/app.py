from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama
import streamlit as st
import os 
from dotenv import load_dotenv
load_dotenv()

## langsmit Tracking
os.environ['LANGCHAIN_API_KEY'] = os.getenv('LANGCHAIN_API_KEY')
os.environ['LANGCHAIN_TRACKING_V2'] = "true"
os.environ['LANGCHAIN_PROJECT'] = "Project 1: Q and A Chatbot with Ollama"


## prompt Template
prompt = ChatPromptTemplate.from_messages(
    {
        ("system", "You are a helpful assistant. Please response to the user queries"),
        ('user', "Question:{question}")
    }
)

def generate_response(question, llm, temperature, max_tokens):
    llm = Ollama(model=llm)
    output_parser = StrOutputParser()
    chain=prompt|llm|output_parser
    answer = chain.invoke({'question': question})
    return answer

## title of the app
st.title("Enhance Q&A Chatbot with OpenAI")

## sidebar for settings
st.sidebar.title("Settings")
api_key = st.sidebar.text_input("Enter you Open AI API key:", type="password")

## drop down to select various open ai models
llm = st.sidebar.selectbox("Select an Open AI Model",["gemma3", "llama3.2:1b"]) 

## Adjust responcse parameter
temperature = st.sidebar.slider("Temperature", min_value=0.0, max_value=1.0, value = 0.7)
max_tokens = st.sidebar.slider("Max Tokens", min_value = 50, max_value=300, value=150)

# main interface for user input
st.write("Go ahead and ask any qustion")
user_input = st.text_input("You:")

if user_input:
    response = generate_response(user_input, llm, temperature, max_tokens)
    st.write(response)
else:
    st.write("Please provide the query")