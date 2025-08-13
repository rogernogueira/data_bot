from textwrap import dedent
from agno.agent import Agent
from agno.models.ollama import Ollama
from agno.tools.csv_toolkit import CsvTools
from pathlib import Path
from agno.workflow.v2.step import Step
from agno.workflow.v2.steps import Steps
from agno.workflow.v2.workflow import Workflow


alunos_csv = Path('data\\tables\\alunos_com_bolsa.csv')

agent_processe_data = Agent(
    model=Ollama(id="qwen3"),
    role = "Lida com arquivos CSV",
    name="DataAgent",
    description="Analisa dados do arquivo CSV.",
    tools=[CsvTools(csvs=[alunos_csv])],
    instructions=dedent("""
                        Os dados de alunos estão no arquivo CSV 'alunos_com_bolsa.csv'.
                        1. use a ferramenta CsvTools para analisar os dados do arquivo CSV.
                        2. As respostas devem ser curtas e objetivas. 
                        3. Todas as respostas devem estar em Portugues."""),
    markdown=False,
    debug_mode=True,
    show_tool_calls=True,
    
)

agent_reponse_text= Agent(
    model=Ollama(id="gemma3n"),
    role = "Gera resposta para o Telegram",
    name="ResponseAgente",
    instructions=dedent("""
                        1.Não use markdown
                        2. As respostas devem ser curtas, objetivas e atenciosas.
                        3. Todas as respostas devem estar em Portugues.
                        4. Sempre pergunte se o usuário precisa de mais alguma coisa.
                        """),
    markdown=False,
    debug_mode=True,
    show_tool_calls=True,
)

data_process = Step(
    name="Processamento de dados",
    description="Processa os dados extraidos do arquivo CSV",
    agent=agent_processe_data,
)

response_generation = Step(
    name="Geração de resposta",
    description="Gera uma resposta para o Telegram com base nos dados processados",
    agent=agent_reponse_text,
)
sequence_cvs_telegram = Steps(
    name="SequenceCVSTelegram",
    description="Sequência de passos para processar dados de um CSV e gerar uma resposta para o Telegram",
    steps=[data_process, response_generation]
)
workflow_cvs_telegram = Workflow(
    name="WorkflowCVSTelegram",
    description="Workflow para processar dados de um CSV e gerar uma resposta para o Telegram",
    steps=[sequence_cvs_telegram]
)