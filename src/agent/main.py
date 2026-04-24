try:
    from agent.base import create_agent
except ModuleNotFoundError:
    import sys
    sys.path.append(".")
    from agent.base import create_agent


def main():
    agent = create_agent()

    config = {"configurable": {"thread_id": "console_session_1"}}

    print("Агент запущен! (Для выхода введите 'exit', 'quit' или 'выход')")
    print("-" * 50)

    while True:
        try:

            user_input = input("\n>>> ")

            if user_input.lower() in ("exit", "quit", "выход"):
                print("Завершение работы...")
                break

            if not user_input.strip():
                continue

            state = {"messages": [("user", user_input)]}

            # Вызываем агента
            response = agent.invoke(state, config)
            print("Агент думает (это может занять около минуты)...")

            ai_message = response["messages"][-1].content
            print(f"\n Агент: {ai_message}")

        except KeyboardInterrupt:
            print("\nЗавершение работы...")
            break
        except Exception as e:
            print(f"\n Произошла ошибка: {e}")


if __name__ == "__main__":
    main()
