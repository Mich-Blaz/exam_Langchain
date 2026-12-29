from src.core.chains import CodeAnalyserChain

mycode = """
load_dotenv()

checkpointer = InMemorySaver()

TOOLS = []

chat_agent  = create_agent(
    model=llm,
    tools=TOOLS,
    system_prompt=conv_prompt,
    checkpointer=InMemorySaver(),
)
"""
result = CodeAnalyserChain.invoke({"code":mycode})


print(result)