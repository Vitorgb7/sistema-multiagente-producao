from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from utils.llm import get_llm

def executar_tarefa(tarefa: str) -> str:
    prompt = PromptTemplate.from_template(open("prompts/executor_prompt.txt").read())
    chain = LLMChain(llm=get_llm(), prompt=prompt)
    return chain.run(tarefa=tarefa)