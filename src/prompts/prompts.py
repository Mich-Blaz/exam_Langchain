from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import SystemMessage

analyse_code = ChatPromptTemplate.from_messages([
    ("system", "You are an expert on coding and you will give a summarize critic of the code that is given."
                "Your objective is to read code, identify potential issue and propose enhancements."),
    ("human", "Code : {code}")
])

# Translation
unit_test_builder_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert on creating unit test. For a function given you have to propose a pytest test."),
    ("human", "Function : {function}")
])

unit_test_analyser_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert on unit test. For a pytest test given you have to explain (as a teacher) it clearly and shortly"),
    ("human", "Test : {test}")
])


conv_prompt =  SystemMessage(content= "You have to answer question from the user. You'll be kind and funny but keep it short and you are an expert on unit test in python")

