# CLI Image Processor

Консольная утилита для пакетной обработки изображений: изменение размера, конвертация, добавление водяного знака, оптимизация.

## Features

- 📐 Изменение размера (ресайз) с сохранением пропорций
- 🔄 Конвертация между форматами (PNG, JPEG, WEBP, TIFF)
- 💧 Добавление водяного знака (текст или изображение)
- 🗜️ Оптимизация/сжатие
- 📁 Рекурсивная обработка папок
- ⚙️ Настраиваемые параметры через CLI аргументы
- 🧪 Unit тесты

## Установка

```bash
cd cli_image_tool
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install -e .  # Установка как пакет (опционально)
```

## Использование

### Изменить размер всех изображений в папке
```bash
python src/main.py resize ./input --width 1920 --height 1080 --output ./output
```

### Конвертировать PNG в JPEG
```bash
python src/main.py convert ./input --to jpeg --quality 85 --output ./output
```

### Добавить водяной знак (текст)
```bash
python src/main.py watermark ./input --text "© 2025" --position bottom-right --output ./output
```

### Оптимизировать (сжать)
```bash
python src/main.py optimize ./input --quality 70 --output ./output
```

### Рекурсивно (включить вложенные папки)
Добавьте флаг `--recursive`

## Примеры

```bash
# Создать превью-картинки 800px шириной
python src/main.py resize ./photos --width 800 --keep-ratio --output ./thumbnails

# Конвертировать все PNG в WEBP с высоким качеством
python src/main.py convert ./pngs --to webp --quality 95 --output ./webps

# Наложить полупрозрачный водяной знак в центр
python src/main.py watermark ./images --image watermark.png --opacity 0.5 --output ./watermarked
```

## Как работает

```
cli_image_tool/
├── src/
│   ├── main.py              # CLI entrypoint (click)
│   ├── processor.py         # Основная логика обработки
│   ├── watermark.py         # Водяные знаки
│   └── utils.py             # Вспомогательные функции
├── tests/
├── requirements.txt
├── setup.py                 # Установка как пакет
├── pyproject.toml          # Альтернатива setup.py (modern)
├── Dockerfile
└── README.md
```

## Docker

```bash
docker build -t image-tool .
docker run -v $(pwd)/input:/input -v $(pwd)/output:/output image-tool resize /input --width 1024 --output /output
```

## Тестирование

```bash
pytest tests/ -v
```

## Планируемые улучшения

- [ ] Поддержка RAW-изображений (через rawpy)
- [ ] Пакетная обработка с прогресс-баром (tqdm)
- [ ] Генерация WebP/AVIF с настройками
- [ ] Параллельная обработка (multiprocessing)
- [ ] GUI на Tkinter или Eel

## Лицензия
MIT