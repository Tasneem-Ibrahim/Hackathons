1. delete .venv

2. make .venv

3. uv run pip install playwright / uv run playwright install --with-deps

4. uv run python -m playwright install chromium

5. uv run python backend/watchers/whatsapp_watcher.py --setup

6. uv run python backend/watchers/whatsapp_watcher.py --once

7. uv run python backend/watchers/linkedin_watcher.py --setup

8. uv run python backend/watchers/linkedin_watcher.py --once

9. uv run python backend/actions/linkedin_poster.py --once

if any case:
[notice] A new release of pip is available: 25.3 -> 26.0.1  
[notice] To update, run: python.exe -m pip install --upgrade pip
