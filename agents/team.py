import os

from agno.agent import Agent
from agno.models.groq import Groq
from agno.team import Team
from dotenv import load_dotenv

from agents.pm import pm_agent
from agents.executor import executor_agent

load_dotenv()

# project_team = Agent(
project_team = Team(
    name="Project Team",

    model=Groq(
        id=os.getenv("GROQ_MODEL"),
        request_params={
            "reasoning_effort": "none"
        },
        #members=[pm_agent, executor_agent],

    ),

    members=[pm_agent, executor_agent],
    #team=[pm_agent, executor_agent],
    #agents=[pm_agent, executor_agent],
    #tools=[pm_agent, executor_agent],

    instructions=[
        "Você coordena um time de projeto.",
        "Responda sempre em português.",
        "Seja objetivo e direto.",
        "Quando uma nova tarefa for solicitada, delegue primeiro ao PM Agent.",
        "O PM Agent deve criar a tarefa no Trello.",
        "Depois que o PM concluir, delegue a tarefa ao Executor Agent.",
        "O Executor Agent deve executar a tarefa e registrar o resultado no Trello.",
        "Ao final, informe apenas que a tarefa foi concluída e que o resultado está disponível no Trello."
    ]
)