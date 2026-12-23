lint:
	python3 -m black exchangelib tests scripts
	python3 -m isort exchangelib tests scripts
	python3 -m flake8 exchangelib tests scripts
