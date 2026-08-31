#!/usr/bin/env python3
# fix-images.py - Скрипт для центрирования изображений в Markdown файлах

import re
import os

files = [
    "Directions-Management.md",
    "Doctors-Management.md",
    "Products-Management.md",
    "Kinescope-Guide.md",
    "Kontur-Talk-Guide.md"
]

# Шаблон для поиска Markdown-изображений
pattern = r'!\[([^\]]*)\]\(([^)]+)\)'

# Замена: центрирование без растягивания
replacement = r'<p align="center">\n  <img src="\2" alt="\1" style="max-width: 100%; height: auto;" />\n</p>'

def process_file(file_path):
    """Обрабатывает один файл"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Проверяем, есть ли изображения для замены
        if re.search(pattern, content):
            new_content = re.sub(pattern, replacement, content)
            
            # Сохраняем измененный файл (без бэкапа)
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            
            # Считаем количество замен
            count = len(re.findall(pattern, content))
            print(f"✅ {file_path}: заменено {count} изображений")
        else:
            print(f"ℹ️  {file_path}: нет изображений для замены")
            
    except FileNotFoundError:
        print(f"⚠️  Файл не найден: {file_path}")
    except Exception as e:
        print(f"❌ Ошибка при обработке {file_path}: {e}")

def main():
    print("🚀 Начинаем обработку файлов...")
    print("📝 Будут обработаны:", ', '.join(files))
    print("🖼️  Изображения будут по центру (max-width: 100%, height: auto)")
    print()
    
    for file in files:
        process_file(file)
    
    print()
    print("🎉 Готово! Все изображения теперь по центру без растягивания.")

if __name__ == "__main__":
    main()