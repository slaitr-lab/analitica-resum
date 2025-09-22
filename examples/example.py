"""
Пример использования парсера резюме
"""

import os
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.insert(0, parent_dir)

try:
    from resum_search import parse_resume
except ImportError:
    # Если файл называется по-другому
    try:
        from resume_parser import parse_resume
    except ImportError:
        print("ОШИБКА: Не найден файл с парсером")
        print("Убедитесь что в корне проекта есть resum_search.py или resume_parser.py")
        sys.exit(1)

def main():
    file_path = "resume.pdf"  
    
    # Проверяем что файл существует
    if not os.path.exists(file_path):
        print(f"ОШИБКА: Файл {file_path} не найден!")
        print("Создайте тестовое резюме и сохраните как 'resume.pdf'")
        print("Или используйте существующий PDF файл")
        return
    
    print("Start resume parser...")
    result = parse_resume(file_path)
    
    if result:
        print("Parsing completed successfully!")
        print("\nResults:")
        print(f"Emails: {result['contacts']['emails']}")
        print(f"Phones: {result['contacts']['phones']}")
        print(f"Skills: {', '.join(result['skills'])}")
        print(f"Experience: {result['experience']}")
        print(f"Names: {result['personal']['names']}")
        print(f"Companies: {result['personal']['companies']}")
    else:
        print("Ошибка парсинга")

if __name__ == "__main__":
    main()