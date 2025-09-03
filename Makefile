env_path:
	poetry env info --path

env:
	poetry shell

run:
	uvicorn vectorial_database_api.main:app --reload