.PHONY: setup test docker-test spec-check

setup:
	python -m pip install --upgrade pip
	python -m pip install pytest

test:
	pytest -q

docker-test:
	docker build -t chimera:local .
	docker run --rm chimera:local

spec-check:
	@echo "No spec-checker configured. See specs/technical.md"
setup:
	docker build -t chimera .

test:
	docker run chimera

spec-check:
	@echo "Checking spec alignment..."
	@if [ ! -d "specs" ]; then echo "Specs missing!"; exit 1; fi
