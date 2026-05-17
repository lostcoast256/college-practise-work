## Требования для запуска
`
Python, pip
`

## Подготовить окружение

```
python -m venv myenv 
myenv\Scripts\activate (Windows)
    source myenv/bin/activate (Linux)
pip install -r requirements.txt
```

## Запустить сайт

```
flask --app main run
```
Сайт будет запущен на `127.0.0.1:5000`
