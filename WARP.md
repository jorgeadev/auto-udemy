# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

Repository overview
- Monorepo with three apps:
  - backend: Flask API (JSON-only) with CORS enabled for /api/*.
  - frontend: React + TypeScript app scaffolded for Vite (index.html, src/main.tsx) with Tailwind; ESLint (flat config).
  - console: Python Tkinter desktop GUI with a simple scraper and rotating file logger (writes to console/logs).

Common commands
- Backend (Flask)
  - Create venv (Windows PowerShell)
    - python -m venv .venv
    - .\.venv\Scripts\Activate.ps1
  - Install deps
    - cd backend; pip install -r requirements.txt
  - Configure env
    - copy backend/.env.example to backend/.env and set SECRET_KEY, PORT, FLASK_DEBUG
  - Run API server (default http://localhost:5000)
    - cd backend; python app.py
  - Quick health check
    - Invoke-WebRequest http://localhost:5000/api/health | Select-Object -ExpandProperty StatusCode

- Frontend (React + Vite)
  - Install deps (pnpm)
    - cd frontend; pnpm install
  - Dev server
    - Note: package.json scripts currently reference Next.js, while the project uses Vite (index.html, vite.config.ts). Until scripts are corrected, start Vite directly:
    - pnpm dlx vite
  - Lint (ESLint flat config)
    - cd frontend; pnpm run lint
    - This expects the following dev deps to exist: eslint, @eslint/js, globals, eslint-plugin-react-hooks, eslint-plugin-react-refresh, @typescript-eslint/parser, @typescript-eslint/eslint-plugin. Install them if missing.
  - Build and preview (Vite)
    - pnpm dlx vite build
    - pnpm dlx vite preview

- Console GUI (Tkinter)
  - Create venv and (optionally) install
    - cd console; python -m venv .venv; .\.venv\Scripts\Activate.ps1
    - pip install -r requirements.txt (tkinter is part of the standard library on most Python installs; if pip errors on tkinter, skip this step)
  - Run GUI (namespace package layout)
    - cd console; python -m src.main
  - Logs
    - Written to console/logs as rotating files (timestamped).

Architecture and flow
- Backend (backend/app.py)
  - Flask app exposes: /
    - GET / -> { message, status }
    - GET /api/health -> health probe
    - GET/POST /api/example -> sample endpoints
  - CORS: CORS(app, resources={"/api/*": {"origins": "*"}})
  - Configuration via environment: SECRET_KEY, FLASK_DEBUG, PORT; an .env.example is provided.

- Frontend (frontend/)
  - Vite-based SPA: index.html bootstraps src/main.tsx -> src/App.tsx.
  - Aliases: @ -> ./src (vite.config.ts).
  - ESLint flat config (eslint.config.js) with JS, TS, React Hooks, React Refresh rules.
  - Note on scripts: package.json uses the next dev / build / start, but the codebase is Vite-oriented. Adjust scripts to Vite (dev/build/preview) or use pnpm dlx vite commands above.

- Console (console/src)
  - main.py constructs AutoUdemyGUI (Tkinter) and runs mainloop.
  - scraper.py defines CouponamiScraper using requests with session headers from config.
  - config.py centralizes settings with environment overrides (prefix AUTO_UDEMY_*), e.g.:
    - AUTO_UDEMY_BROWSER_TIMEOUT, AUTO_UDEMY_HEADLESS
    - AUTO_UDEMY_REQUEST_DELAY, AUTO_UDEMY_MAX_RETRIES
    - AUTO_UDEMY_AUTO_ENROLL
    - AUTO_UDEMY_LOG_LEVEL
  - logger.py provides a thread-safe singleton logger with rotating files and colored console output.

Testing and linting status
- No test suites or configs are present in the backend or console.
- Frontend includes an ESLint setup; no unit/e2e test tooling is configured.

Running both web apps together (two terminals)
- Terminal 1: Backend
  - cd backend; python app.py
- Terminal 2: Frontend
  - cd frontend; pnpm install; pnpm dlx vite

Notes for future maintenance
- Frontend scripts in package.json appear misaligned with the actual Vite setup. Prefer aligning scripts to Vite (dev/build/preview) so pnpm run dev works out of the box.
- Console uses namespace packages (no __init__.py); run it with python -m src.main from the console directory so relative imports (from .scraper, etc.) resolve.
