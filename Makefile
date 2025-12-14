# Makefile

runBetting:
	python3 -m app.main

# Stop server (just for example)
stopBetting:
	pkill -f "uvicorn"

# Install dependencies
install:
	pip install -r requirements.txt

