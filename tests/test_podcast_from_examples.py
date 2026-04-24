import os
import asyncio
from langchain_core.tools import tool
from dotenv import load_dotenv
try:
    from src.agent.tools import generate_podcast_audio, save_script_to_file
except ModuleNotFoundError:
    import sys
    sys.path.append(".")
    from src.agent.tools import generate_podcast_audio, save_script_to_file


load_dotenv()


@tool
# mock
def read_example_emails() -> str:
    """
    Читает примеры писем из локальной папки email_examples.
    Возвращает содержимое писем в виде строки для анализа.
    """
    email_dir = "email_examples"
    if not os.path.exists(email_dir):
        return "Папка с примерами писем не найдена. Создайте папку email_examples и добавьте .txt файлы с письмами."

    emails = []
    for filename in sorted(os.listdir(email_dir)):
        if filename.endswith(".txt"):
            filepath = os.path.join(email_dir, filename)
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    content = f.read()
                    emails.append(f"Письмо {filename}:\n{content}\n---\n")
            except Exception as e:
                emails.append(f"Ошибка чтения {filename}: {e}\n---\n")

    if not emails:
        return "Примеры писем не найдены. Добавьте .txt файлы в email_examples."

    return "\n".join(emails)


def create_test_agent():

    import os
    from deepagents import create_deep_agent
    from langchain_openai import ChatOpenAI
    from langgraph.checkpoint.memory import MemorySaver

    model = ChatOpenAI(
        model=os.environ["PROVIDER_MODEL"],
        base_url=os.environ["PROVIDER_URL"],
        api_key=os.environ["PROVIDER_API_KEY"]
    )

    system_prompt = """
    Ты — продюсер ИИ-подкастов. Твоя задача: превращать предоставленные письма в короткий, увлекательный аудио-подкаст.

    Твой алгоритм действий:
    1. Проанализируй предоставленные письма. Отбрось спам и короткие отписки.
    2. Напиши сценарий для одного ведущего. Сделай текст живым, разговорным,но содержательным относительно тем писем, как будто диктор общается со слушателем (например: "Привет! Сегодня в рассылке от компании X..."). Сценарий должен быть не длиннее 5000 символов.
    3. Обязательно вызови инструмент save_script_to_file, чтобы сохранить текст сценария.
    4. Обязательно вызови инструмент generate_podcast_audio, передав ему текст сценария, чтобы создать MP3 файл.
    5. Сообщи пользователю, что всё готово, и коротко опиши, о чем подкаст.
    """

    return create_deep_agent(
        model=model,
        system_prompt=system_prompt,
        checkpointer=MemorySaver(),
        tools=[read_example_emails, generate_podcast_audio, save_script_to_file],
    )


async def test_generate_podcast():
    agent = create_test_agent()

    config = {"configurable": {"thread_id": "test_session_1"}}

    print("Запуск теста: генерация подкаста из примеров писем...")
    print("-" * 50)

    state = {"messages": [
        ("user", "Прочитай примеры писем из локальной папки и создай увлекательный подкаст на их основе.")]}

    response = agent.invoke(state, config)
    ai_message = response["messages"][-1].content

    print(f"\nАгент: {ai_message}")

    podcast_file = "./sounds/podcast.mp3"
    if os.path.exists(podcast_file):
        print(f"\nПодкаст успешно создан: {podcast_file}")
    else:
        print("\nФайл подкаста не найден.")

if __name__ == "__main__":
    asyncio.run(test_generate_podcast())
