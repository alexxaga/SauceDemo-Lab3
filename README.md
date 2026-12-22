# Лабораторная работа №3

```powershell
python -m pip install -r requirements.txt
python -m pytest -m smoke -v
python -m pytest -m regression -v
python -m pytest -n 4 -v
python -m pytest -n 4 --reruns 2 --alluredir=allure-results -v
allure generate allure-results --clean -o allure-report
allure open allure-report
```
