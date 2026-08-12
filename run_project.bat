@echo off
python -m pip install -r requirements.txt
python scripts\prepare_data.py
cd feature_repo
feast apply
cd ..
python scripts\run_project.py
pause
