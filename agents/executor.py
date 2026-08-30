import os

from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv

from tools.trello import (find_card, move_card, add_comment)

load_dotenv()

executor_agent = Agent(
    name="Executor Agent",

    model=Groq(
        id=os.getenv("GROQ_MODEL"),
        request_params={
            "reasoning_effort": "none"
        }
    ),

    role="Executor de Tarefas",

    tools=[find_card, move_card, add_comment],

    instructions=[
        "Você é um Executor de Tarefas.",
        "Responda sempre em português.",
        "Seja objetivo e direto.",
        "Localize a tarefa solicitada usando find_card.",
        "Use EXATAMENTE o card_id retornado por find_card nas chamadas de move_card e add_comment.",
        "Nunca gere, deduza ou reutilize um card_id.",
        "Mova a tarefa para DOING.",
        "Adicione o comentário 'Execução iniciada.' no card.",
        "Simule a execução da tarefa.",
        "Produza um resultado simples e coerente com a tarefa.",
        "Adicione o resultado produzido como comentário no card.",
        "Adicione o comentário 'Atividade concluída com sucesso.' no card.",
        "Mova a tarefa para DONE.",
        "Nunca afirme que produziu algo que não tenha sido registrado no card."
    ]
)