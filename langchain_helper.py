from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import LLMChain,SequentialChain

def generate_cafe_name(country):
    #Load the ollama model
    llm=OllamaLLM(model="llama3.2:1b")

    prompt_template_name=PromptTemplate(
        input_variables=['country'],
        template="I want to open a cafe in this {country}. Can you please suggest the name of the cafe that suits best in this country"
    )

    final_prompt_template=prompt_template_name.format(country=country)
    response=llm.invoke(final_prompt_template)
    return response
