import click
import os
from pathlib import Path
from typing import List
from .processor import resize_image, convert_image, optimize_image
from .watermark import add_watermark_text, add_watermark_image

@click.group()
@click.option('--verbose', is_flag=True, help='Подробный вывод')
def cli(verbose):
    """CLI утилита для обработки изображений"""
    if verbose:
        click.echo("Режим подробного вывода включен")

@cli.command()
@click.argument('input_dir', type=click.Path(exists=True))
@click.option('--output', '-o', required=True, type=click.Path(), help='Выходная папка')
@click.option('--width', type=int, help='Новая ширина')
@click.option('--height', type=int, help='Новая высота')
@click.option('--keep-ratio', is_flag=True, help='Сохранять пропорции')
@click.option('--recursive', '-r', is_flag=True, help='Рекурсивно обрабатывать подпапки')
def resize(input_dir, output, width, height, keep_ratio, recursive):
    """Изменить размер изображений"""
    if not width and not height:
        raise click.BadParameter("Нужно указать --width или --height")
    click.echo(f"Изменяем размер в {input_dir} -> {output}")
    images = get_images(input_dir, recursive)
    os.makedirs(output, exist_ok=True)
    for img_path in images:
        try:
            out_path = get_output_path(img_path, input_dir, output)
            resize_image(img_path, out_path, width, height, keep_ratio)
            click.echo(f"✓ {img_path} -> {out_path}")
        except Exception as e:
            click.echo(f"✗ {img_path}: {e}", err=True)

@cli.command()
@click.argument('input_dir', type=click.Path(exists=True))
@click.option('--output', '-o', required=True, type=click.Path(), help='Выходная папка')
@click.option('--to', required=True, help='Формат: jpeg, png, webp, tiff')
@click.option('--quality', default=85, help='Качество (1-100)')
@click.option('--recursive', '-r', is_flag=True)
def convert(input_dir, output, to, quality, recursive):
    """Конвертировать изображения в другой формат"""
    click.echo(f"Конвертируем в {to.upper()} -> {output}")
    images = get_images(input_dir, recursive)
    os.makedirs(output, exist_ok=True)
    for img_path in images:
        try:
            out_path = get_output_path(img_path, input_dir, output, new_ext=to)
            convert_image(img_path, out_path, to, quality)
            click.echo(f"✓ {img_path} -> {out_path}")
        except Exception as e:
            click.echo(f"✗ {img_path}: {e}", err=True)

@cli.command()
@click.argument('input_dir', type=click.Path(exists=True))
@click.option('--output', '-o', required=True, type=click.Path(), help='Выходная папка')
@click.option('--text', help='Текст водяного знака')
@click.option('--image', type=click.Path(exists=True), help='Файл-водяной знак (изображение)')
@click.option('--position', default='bottom-right', help='Позиция: top-left, center, bottom-right')
@click.option('--opacity', default=0.5, help='Непрозрачность (0-1)')
@click.option('--recursive', '-r', is_flag=True)
def watermark(input_dir, output, text, image, position, opacity, recursive):
    """Добавить водяной знак"""
    if not text and not image:
        raise click.BadParameter("Нужно указать --text или --image")
    click.echo(f"Накладываем водяной знак -> {output}")
    images = get_images(input_dir, recursive)
    os.makedirs(output, exist_ok=True)
    for img_path in images:
        try:
            out_path = get_output_path(img_path, input_dir, output)
            if text:
                add_watermark_text(img_path, out_path, text, position, opacity)
            elif image:
                add_watermark_image(img_path, out_path, image, position, opacity)
            click.echo(f"✓ {img_path} -> {out_path}")
        except Exception as e:
            click.echo(f"✗ {img_path}: {e}", err=True)

@cli.command()
@click.argument('input_dir', type=click.Path(exists=True))
@click.option('--output', '-o', required=True, type=click.Path(), help='Выходная папка')
@click.option('--quality', default=85, help='Качество (1-100)')
@click.option('--recursive', '-r', is_flag=True)
def optimize(input_dir, output, quality, recursive):
    """Оптимизировать (сжать) изображения"""
    click.echo(f"Оптимизируем -> {output}")
    images = get_images(input_dir, recursive)
    os.makedirs(output, exist_ok=True)
    for img_path in images:
        try:
            out_path = get_output_path(img_path, input_dir, output)
            optimize_image(img_path, out_path, quality)
            click.echo(f"✓ {img_path} -> {out_path}")
        except Exception as e:
            click.echo(f"✗ {img_path}: {e}", err=True)

def get_images(input_dir: str, recursive: bool) -> List[Path]:
    """Получить список изображений"""
    input_path = Path(input_dir)
    exts = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff', '.webp'}
    if recursive:
        return [p for p in input_path.rglob('*') if p.suffix.lower() in exts]
    else:
        return [p for p in input_path.iterdir() if p.is_file() and p.suffix.lower() in exts]

def get_output_path(img_path: Path, input_dir: str, output_dir: str, new_ext: str = None) -> Path:
    """Вычислить выходной путь с сохранением структуры папок"""
    input_path = Path(input_dir)
    out_path = Path(output_dir)
    rel_path = img_path.relative_to(input_path)
    if new_ext:
        rel_path = rel_path.with_suffix(f'.{new_ext}')
    return out_path / rel_path

if __name__ == '__main__':
    cli()