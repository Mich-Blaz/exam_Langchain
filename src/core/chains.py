import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from src.core.llm import llm
from src.core.schemas import (CodeAnalysisResult,
                            GeneratedTestResult,
                            TestExplanationResult)
from src.prompts.prompts import (conv_prompt,
                                unit_test_analyser_prompt,
                                unit_test_builder_prompt,
                                analyse_code)

load_dotenv()

checkpointer = InMemorySaver()

TOOLS = []

chat_agent  = create_agent(
    model=llm,
    tools=TOOLS,
    system_prompt=conv_prompt,
    checkpointer=InMemorySaver(),
)


CodeAnalyserChain = analyse_code | llm.with_structured_output(CodeAnalysisResult, method="json_schema")
TestBuilderChain = unit_test_builder_prompt | llm.with_structured_output(GeneratedTestResult, method="json_schema")
TestAnalyserChain = unit_test_analyser_prompt | llm.with_structured_output(TestExplanationResult, method="json_schema")
