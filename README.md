# Resume Parser (Парсер резюме)

Парсер резюме для извлечения контактной информации, навыков и опыта из PDF и DOCX файлов.

## Функциональность

- 📧 Извлечение email-адресов
- 📱 Извлечение телефонных номеров (российский формат)
- 💼 Поиск навыков из расширенного списка
- 📅 Определение опыта работы
- 👤 Извлечение имен и компаний

## Установка

1. Клонируйте репозиторий:
```bash
git clone https://github.com/yourusername/analitica-resum.git
cd analitica-resum
```
2. Установите зависимости:

```bash
pip install -r requirements.txt
```
3. Установите модель для spaCy:

```bash
python -m spacy download ru_core_news_sm
```


## Использование
```python
from resum_search import parse_resume

result = parse_resume("path/to/your/resume.pdf")
print(result)
```
## Пример вывода
```python
{
    'contacts': {
        'emails': ['example@mail.ru'],
        'phones': ['+79161234567']
    },
    'skills': ['python', 'sql', 'docker'],
    'experience': '3 года',
    'personal': {
        'names': ['Иванов Иван'],
        'companies': ['Яндекс', 'Сбер']
    }
}
```

## Структура проекта
```text
analitica-resum/
├── resum_search.py          # основной модуль
├── requirements.txt         # зависимости
├── README.md               # документация
└── examples/               # примеры использования
    ├── example.py          # готовый пример
    └── *.pdf               # тестовые резюме
```

## Поддерживаемые форматы
- PDF (.pdf)
- DOCX (.docx)

