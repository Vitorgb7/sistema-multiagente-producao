from agents.planejador import gerar_plano
from agents.coordenador import coordenador_tarefas
from agents.executor import executar_tarefa

def main(meta: str):
    print("Meta recebida: {meta}\n")
    
    plano = gerar_plano(meta)
    print("Plano gerado pelo planejador:\n", plano, "\n")
    
    tarefas = coordenador_tarefas(plano)
    print("Tarefas coordenadas:\n", tarefas, "\n")
    
    for i, tarefa in enumerate(tarefas, start=1):
        resultado = executar_tarefa(tarefa)
        print(f"executor: {i}, {resultado}\n")
        
if __name__ == "__main__":
    meta_usuario = input("Digite a meta de produção: ")
    main(meta_usuario)