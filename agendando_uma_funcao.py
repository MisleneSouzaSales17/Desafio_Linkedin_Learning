import time
import datetime

def agendar_execucao(horario, funcao, *args, **kwargs):
    agora = datetime.datetime.now()
    
    # Se o horário for só hora:minuto, adiciona a data de hoje
    if isinstance(horario, str):
        horario = datetime.datetime.strptime(horario, "%H:%M")
        horario = agora.replace(hour=horario.hour, minute=horario.minute, second=0, microsecond=0)
    
    # Calcula diferença em segundos
    diferenca = (horario - agora).total_seconds()
    
    if diferenca > 0:
        print(f"Função {funcao.__name__} agendada para {horario.strftime('%H:%M:%S')}")
        time.sleep(diferenca)
        funcao(*args, **kwargs)
    else:
        print("Horário já passou. Não foi possível agendar.")

# Exemplo de uso:
def minha_tarefa(nome):
    print(f"Executando tarefa para {nome}!")

agendar_execucao("12:40", minha_tarefa, "Mislene")
