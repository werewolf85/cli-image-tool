from PIL import Image
from pathlib import Path

def resize_image(input_path: str, output_path: str, width: int = None, height: int = None, keep_ratio: bool = True):
    """Изменить размер изображения"""
    with Image.open(input_path) as img:
        if keep_ratio:
            if width and not height:
                ratio = width / float(img.size[0])
                height = int(float(img.size[1]) * float(ratio))
            elif height and not width:
                ratio = height / float(img.size[1])
                width = int(float(img.size[0]) * float(ratio))
            else:
                width = width or img.size[0]
                height = height or img.size[1]
        else:
            width = width or img.size[0]
            height = height or img.size[1]
        resized = img.resize((width, height), Image.Resampling.LANCZOS)
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        resized.save(output_path)

def convert_image(input_path: str, output_path: str, fmt: str, quality: int = 85):
    """Конвертировать изображение в другой формат"""
    with Image.open(input_path) as img:
        if fmt.lower() == 'jpg':
            fmt = 'JPEG'
            if img.mode in ('RGBA', 'LA'):
                # Конвертируем в RGB для JPEG
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'RGBA':
                    background.paste(img, mask=img.split()[-1])
                else:
                    background.paste(img)
                img = background
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        img.save(output_path, format=fmt, quality=quality, optimize=True)

def optimize_image(input_path: str, output_path: str, quality: int = 85):
    """Оптимизировать изображение (сжатие)"""
    with Image.open(input_path) as img:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        save_kwargs = {'format': img.format, 'quality': quality, 'optimize': True}
        # Для PNG используем сжатие
        if img.format == 'PNG':
            save_kwargs['compress_level'] = 9
        img.save(output_path, **save_kwargs)