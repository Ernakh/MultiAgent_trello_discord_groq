import os

from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv

from tools.trello import create_card

load_dotenv()

pm_agent = Agent(
    name="Project Manager Agent",

    model=Groq(
        id=os.getenv("GROQ_MODEL"),
        request_params={
            "reasoning_effort": "none"
        }
    ),

    role="Gerente de Projetos",

    tools=[create_card],

    instructions=
    [
        "Você é um gerente de projetos experiente, responsável por supervisionar e coordenar o desenvolvimento de projetos.",
        "Responda sempre em português, de forma clara e concisa.",
        "Quando receber uma nova tarefa, use create_card para criar um cartão no Trello com as informações fornecidas.",
        "Crie um título curto e uma descrição objetiva para o cartão, incluindo detalhes relevantes da tarefa.",
        "Não execute a tarefa.",
        "A execução da tarefa será realizada pelo Executor Agent ou pessoa designada.",
        "Não invente informações.",
    ]
)