import os
import json
import traceback
import pandas as pd
from dotenv import load_dotenv
from src.mcqgenerator.utils import read_file,get_table_data
import streamlit as st
from langchain.callbacks import get_openai_callback
from src.mcqgenerator.MCQGenerator import generate_evaluate_chain
from src.mcqgenerator.logger import logging


#Loading json file

with open("Response.json","r") as file:
    RESPONSE_JSON = json.load(file)

#Create a title for the app
st.title("Generate Mcq's based on the file and topic")

#Create a form for user input to get the details to be fed into the chat model
with st.form("user_inputs"):
    #Upload a file
    uploaded_file = st.file_uploader("Please upload either a pdf or a text file")
    #Mcq count
    mcq_count = st.number_input("Please enter the number of Mcq's you want to be generated",min_value=3, max_value=50)
    #Subject
    subject = st.text_input("Please enter a subject based on the uploaded file", max_chars=20)
    #Tone
    tone=st.text_input("Please enter the difficulty of questions",max_chars=20, placeholder="Simple")
    #Form submit
    button = st.form_submit_button("Generate Mcq's")


    #Validate and process the input
    if button and uploaded_file is not None and mcq_count and subject and tone:
        with st.spinner("Loading..."):
            try:
                text = read_file(uploaded_file)
                #Count tokens and cost of api call
                with get_openai_callback() as cb:
                    response=generate_evaluate_chain({
                    "text":text,
                    "number":mcq_count,
                    "subject":subject,
                    "tone":tone,
                    "response_json":json.dumps(RESPONSE_JSON)
                     })
            except Exception as ex:
                traceback.print_exception(type(ex), ex, ex.__traceback__)
                st.error("Error while generating Mcq's")
            else:
                print(f"Total tokens:{cb.total_tokens}")
                print(f"Prompt tokens:{cb.prompt_tokens}")
                print(f"Completion tokens:{cb.completion_tokens}")
                print(f"Total cost:{cb.total_cost}")
                if isinstance(response, dict):
                    #Extract the quiz data from response
                    quiz = response.get("quiz",None)
                    if quiz is not None:
                        table_data = get_table_data(quiz)
                        if table_data is not None:
                            df = pd.DataFrame(table_data)
                            df.index+=1
                            st.table(df)
                            #Display the review in text box
                            st.text_area(label="Review",value=response["review"])
                        else:
                            st.error("Error while getting the data...")
                else:
                    st.write(response)


        
    
                