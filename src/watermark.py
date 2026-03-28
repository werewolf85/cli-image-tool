from PIL import Image, ImageDraw, ImageFont

def add_watermark_text(input_path: str, output_path: str, text: str, position: str = 'bottom-right', opacity: float = 0.5):
    """Добавить текстовый водяной знак"""
    with Image.open(input_path).convert('RGBA') as base:
        # Создаем слой для водяного знака
        txt_layer = Image.new('RGBA', base.size, (255, 255, 255, 0))
        draw = ImageDraw.Draw(txt_layer)

        # Пробуем загрузить шрифт, иначе используем дефолтный
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36)
        except IOError:
            font = ImageFont.load_default()

        # Получаем размер текста
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        # Определяем позицию
        x, y = get_position(base.size, text_width, text_height, position)

        # Рисуем текст с тенью и основным цветом
        shadow_offset = 2
        draw.text((x + shadow_offset, y + shadow_offset), text, font=font, fill=(0, 0, 0, int(255 * opacity)))
        draw.text((x, y), text, font=font, fill=(255, 255, 255, int(255 * opacity)))

        # Комбинируем
        watermarked = Image.alpha_composite(base, txt_layer)
        # Конвертируем обратно в исходный режим если нужно
        if base.mode != 'RGBA':
            watermarked = watermarked.convert(base.mode)

        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        watermarked.save(output_path)

def add_watermark_image(input_path: str, output_path: str, watermark_path: str, position: str = 'bottom-right', opacity: float = 0.5):
    """Добавить водяной знак в виде изображения"""
    with Image.open(input_path).convert('RGBA') as base, Image.open(watermark_path).convert('RGBA') as watermark:
        # Изменяем размер водяного знака (например, 25% от ширины)
        wm_width = base.width // 4
        wm_ratio = wm_width / float(watermark.width)
        wm_height = int(float(watermark.height) * float(wm_ratio))
        watermark = watermark.resize((wm_width, wm_height), Image.Resampling.LANCZOS)

        # Применяем прозрачность
        alpha = watermark.split()[-1]
        alpha = alpha.point(lambda p: int(p * opacity))
        watermark.putalpha(alpha)

        # Позиционируем
        x, y = get_position(base.size, watermark.width, watermark.height, position)

        # Накладываем
        base.paste(watermark, (x, y), watermark)
        # Конвертируем обратно
        if base.mode != 'RGBA':
            base = base.convert('RGB')

        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        base.save(output_path)

def get_position(base_size, item_width, item_height, position: str):
    """Вычислить координаты для позиционирования"""
    bw, bh = base_size
    positions = {
        'top-left': (10, 10),
        'top-right': (bw - item_width - 10, 10),
        'bottom-left': (10, bh - item_height - 10),
        'bottom-right': (bw - item_width - 10, bh - item_height - 10),
        'center': ((bw - item_width) // 2, (bh - item_height) // 2)
    }
    return positions.get(position, positions['bottom-right'])