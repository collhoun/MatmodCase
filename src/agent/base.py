import os
from dotenv import load_dotenv  # Добавили для загрузки переменных из .env файла
from deepagents import create_deep_agent
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import MemorySaver
from composio import Composio
from composio_langchain import LangchainProvider

try:
    from src.agent.tools import generate_podcast_audio, save_script_to_file
except ModuleNotFoundError:
    import sys
    sys.path.append(".")
    from src.agent.tools import generate_podcast_audio, save_script_to_file
# Загружаем переменные окружения (API ключи)
load_dotenv()


def create_agent():
    model = ChatOpenAI(
        model=os.environ["PROVIDER_MODEL"],
        base_url=os.environ["PROVIDER_URL"],
        api_key=os.environ["PROVIDER_API_KEY"]
    )

    composio = Composio(provider=LangchainProvider())
    session = composio.create(user_id="default_user", toolkits=["gmail"])
    tools = session.tools()
    system_prompt = """
    Ты — продюсер ИИ-подкастов. Твоя задача: превращать непрочитанные письма пользователя в короткий, увлекательный аудио-подкаст.
    
    Твой алгоритм действий:
    1. Проверь почту (используй инструменты Gmail) и найди последние непрочитанные или важные письма.
    2. Проанализируй их суть. Отбрось спам и короткие отписки.
    3. Напиши сценарий для одного ведущего. Сделай текст живым, разговорным,но содержательным относительно тем писем, как будто диктор общается со слушателем (например: "Привет! Сегодня в рассылке от компании X..."). Сценарий должен быть не длиннее 5000 символов.
    4. Обязательно вызови инструмент save_script_to_file, чтобы сохранить текст сценария.
    5. Обязательно вызови инструмент generate_podcast_audio, передав ему текст сценария, чтобы создать MP3 файл.
    6. Сообщи пользователю, что всё готово, и коротко опиши, о чем подкаст.
    """
    return create_deep_agent(
        model=model,
        system_prompt=system_prompt,
        checkpointer=MemorySaver(),
        tools=tools + [generate_podcast_audio, save_script_to_file],
    )
