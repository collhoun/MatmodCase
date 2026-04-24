import asyncio
import edge_tts
import os
from langchain_core.tools import tool


@tool
def generate_podcast_audio(script_text: str) -> str:
    """
    Используй этот инструмент, чтобы превратить текст сценария в аудиофайл (подкаст).
    Обязательно передай полный текст сценария.
    """
    os.makedirs("sounds", exist_ok=True)
    filename = "sounds/podcast.mp3"

    # возможно стоит заменить на женский/ добавить выбор голоса/ сделать диалог
    voice = "ru-RU-DmitryNeural"

    async def _generate_audio():
        communicate = edge_tts.Communicate(script_text, voice)
        await communicate.save(filename)

    try:
        asyncio.run(_generate_audio())
        return f"УСПЕХ: Аудиофайл сгенерирован и сохранен как {filename}"
    except Exception as e:
        return f"ОШИБКА при генерации аудио: {e}"


@tool
def save_script_to_file(script_text: str) -> str:
    """
    Используй этот инструмент, чтобы сохранить готовый сценарий подкаста в текстовый файл.
    Передай в функцию полный текст сценария.
    """
    os.makedirs("podcasts", exist_ok=True)
    filename = "podcasts/podcast_script.txt"
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(script_text)
        return f"Сценарий успешно сохранен в файл {filename}"
    except Exception as e:
        return f"Ошибка при сохранении файла: {e}"
