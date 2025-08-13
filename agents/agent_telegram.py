from textwrap import dedent
from agno.agent import Agent
from agno.models.ollama import Ollama
from agno.tools.csv_toolkit import CsvTools
from pathlib import Path

alunos_csv = Path('data\\tables\\alunos_com_bolsa.csv')

agent_telegram = Agent(
    model=Ollama(id="qwen3"),
    name="DataAgent",
    description="Você é um assistente que interage com os usuários do Telegram. analisa dados do arquivo CSV.",
    tools=[CsvTools(csvs=[alunos_csv])],
    instructions=dedent("""
                        Os dados de alunos estão no arquivo CSV 'alunos_com_bolsa.csv'.
                        1. use a ferramenta CsvTools para analisar os dados do arquivo CSV.
                        2. As respostas devem ser curtas e objetivas, pois são mensagens do telegram. 
                        3. Todas as respostas devem estar em Portugues."""),
    markdown=False,
    debug_mode=True,
    show_tool_calls=True,
    
)