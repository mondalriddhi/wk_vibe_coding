Start-Process powershell -ArgumentList "-NoExit -Command `".\venv\Scripts\Activate.ps1; uvicorn app.main:app --reload`""
Start-Process powershell -ArgumentList "-NoExit -Command `".\venv\Scripts\Activate.ps1; streamlit run dashboard\app.py`""
