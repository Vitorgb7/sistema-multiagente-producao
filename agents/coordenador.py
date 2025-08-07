from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from utils.llm import get_llm

def coordenador_tarefas(plano: str) -> str:
    prompt = PromptTemplate.from_template(open("prompts/coordenador_prompt.txt").read())
    chain = LLMChain(llm=get_llm(), prompt=prompt)
    resposta = chain.run(plano=plano)
    return [t.strip() for t in resposta.split("\n") if t.strip()]