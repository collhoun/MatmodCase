.PHONY: setup run clean

# Проверка на существование виртуального окружения
VENV_DIR = .venv
VENV_ACTIVATE = $(VENV_DIR)/Scripts/activate

# Создание виртуального окружения и установка зависимостей
setup:
	@if [ ! -d "$(VENV_DIR)" ]; then \
		echo "Creating virtual environment..."; \
		python -m venv $(VENV_DIR); \
	else \
		echo "Virtual environment already exists."; \
	fi
	@echo "Activating virtual environment and installing dependencies..."
	@source $(VENV_ACTIVATE) && uv pip install -e .

# Запуск агента в CLI
run: setup
	@echo "Starting the agent..."
	@source $(VENV_ACTIVATE) && python -m src.agent.main

# Очистка виртуального окружения
clean:
	@if [ -d "$(VENV_DIR)" ]; then \
		echo "Removing virtual environment..."; \
		rm -rf $(VENV_DIR); \
	else \
		echo "Virtual environment does not exist."; \
	fi