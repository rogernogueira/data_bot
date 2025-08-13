from textwrap import dedent
from agno.agent import Agent

from agno.tools.googlecalendar import GoogleCalendarTools
from agno.models.ollama import Ollama
from agno.models.deepseek import DeepSeek
import datetime
import os
from tzlocal import get_localzone_name
from dotenv import load_dotenv
load_dotenv()


 
agent_calender = Agent(
                        name="Fia - Fapto",
                        model=DeepSeek("deepseek-chat"),
                        markdown=True, 
                        debug_mode = True,
                        add_history_to_messages=True,
                        tools=[
                             GoogleCalendarTools(
                                credentials_path="credentials/credentials.json",
                                token_path="credentials/token.json",
                                #oauth_port=8080,
                                #allow_update=True
                              )
                        ],

                        add_datetime_to_instructions=True,
                        description=dedent(
                            f"""
                           Você é um assistente virtual do Rogério que usar as ferramentas do MCP para responder agendar eventos no google caleder e enviar email.
                           hoje é {datetime.datetime.now()} e timezone do usuário é {get_localzone_name()}.

                            """
                        ),
                            )

if __name__ == "__main__":
    agent_calender.run("agende ministrar aula amanhã as 12 da manhã")