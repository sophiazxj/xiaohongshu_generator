import os
from prompt_templates import system_template_text,user_template_text
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from xiaohongshu_model import Xiaohongshu

def generate_xiaohongshu(theme, user_api_key):
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_template_text),
        ("user", user_template_text)
    ])
    model = ChatOpenAI(model="deepseek-flash",
        api_key=user_api_key,
        base_url="https://api.deepseek.com")
    output_parser = PydanticOutputParser(pydantic_object=Xiaohongshu)
    chain = prompt | model | output_parser
    result = chain.invoke({
        "parser_instructions": output_parser.get_format_instructions(),
        "theme": theme
    })
    return result

# print(generate_xiaohongshu("大模型", os.environ.get("DEEPSEEK_API_KEY")))
