# Скрипт для анализа CSV-файлов с данными о разработчиках. Генерирует отчеты по производительности.
## Установка зависимостей
pip install -r requirements.txt

## Запуск
python main.py --files data.csv --report performance

## Примеры использования
python main.py --files employees1.csv employees2.csv --report performance

## Вывод
```text
    position               performance
--  -------------------  -------------
 1  Backend Developer             4.83
 2  DevOps Engineer                4.8
 3  Data Engineer                  4.7
 4  Fullstack Developer            4.7
 5  Frontend Developer            4.65
 6  Data Scientist                4.65
 7  Mobile Developer               4.6
 8  QA Engineer                    4.5
```
## Добавление нового отчета
1. Создайте новый класс отчета, унаследованный от Report.
2. Зарегистрируйте в ReportFactory