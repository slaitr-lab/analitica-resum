import re
import spacy
from docx import Document
import PyPDF2
import os

nlp = spacy.load("ru_core_news_sm")

# Конфигурация
CONFIG = {
    'email_regex': r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+',
    'phone_regex': r'((?:\+7|8)[\s\-]?\(?\d{3}\)?[\s\-]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2})',
    'skills': [
        # Программирование
        'python', 'sql', 'git', 'github', 'ооп', 'object-oriented programming',
        'django', 'docker', 'linux', 'bash', 'postgresql', 'mysql', 'mongodb',
        'json', 'api', 'rest', 'graphql', 'html', 'css', 'javascript',
        
        # Data Science/Analytics
        'excel', 'tableau', 'power bi', 'машинное обучение', 'machine learning',
        'статистика', 'анализ данных', 'data analysis', 'pandas', 'numpy', 
        'scikit-learn', 'tensorflow', 'pytorch', 'визуализация', 'visualization',
        'dashboard', 'etl', 'базы данных', 'databases', 'big data', 'hadoop', 'spark',
        
        # Soft Skills
        'аналитическое мышление', 'analytical thinking', 'работа в команде', 'teamwork',
        'стремление к обучению', 'learning ability', 'решение задач', 'problem solving',
        
        # Языки
        'русский', 'английский', 'english', 'russian'
    ],
    'ignore_words': {'SQL', 'PYTHON', 'СТАЖЕРА', 'РАЗРАБОТЧИК'}
}

def extract_text(file_path):
    """Универсальный экстрактор текста"""
    if file_path.endswith('.pdf'):
        with open(file_path, 'rb') as f:
            return ''.join([page.extract_text() for page in PyPDF2.PdfReader(f).pages])
    elif file_path.endswith('.docx'):
        return '\n'.join([p.text for p in Document(file_path).paragraphs])
    else:
        raise ValueError("Поддерживаются только PDF и DOCX")

def extract_experience(text):
    """Извлечение опыта работы"""
    patterns = [
        r'Опыт работы:\s*(\d+)\s*лет',
        r'Опыт работы\s*[в]?\s*(\d+)\s*лет',
        r'(\d+)\s*лет\s*опыт',
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return f"{match.group(1)} years"  # возвращаем на английском
    
    return 'Not specified'

def parse_resume(file_path):
    """Основная функция парсинга"""
    if not os.path.exists(file_path):
        print(f"❌ Файл не найден: {file_path}")
        return None
    
    text = extract_text(file_path).lower()  # сразу в нижний регистр для поиска
    
    # Контакты
    emails = re.findall(CONFIG['email_regex'], text)
    phones = re.findall(CONFIG['phone_regex'], text)
    phones = [phone.replace('\xa0', ' ').strip() for phone in phones]
    
    # Навыки 
    skills = [s for s in CONFIG['skills'] if s in text]
    
    # Имена и компании (оригинальный текст для spaCy)
    doc = nlp(extract_text(file_path))  # используем оригинальный текст
    names = [ent.text for ent in doc.ents if ent.label_ == "PER" and ent.text.upper() not in CONFIG['ignore_words']]
    companies = [ent.text for ent in doc.ents if ent.label_ == "ORG" and ent.text.upper() not in CONFIG['ignore_words']]
    
    return {
        'contacts': {'emails': emails, 'phones': phones},
        'skills': skills,
        'experience': extract_experience(text),
        'personal': {'names': names[:2], 'companies': companies[:3]}
    }

