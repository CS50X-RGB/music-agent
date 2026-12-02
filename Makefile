.PHONY: run backend frontend

run:
	$(MAKE) -j2 backend frontend

backend:
	. ./.venv/bin/activate && uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8080

frontend:
	cd frontend-agent && npm run dev
