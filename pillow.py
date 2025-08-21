from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageFont
import os

class ImageProcessor:
    def __init__(self):
        self.image = None

    def _check_image(self):
        if not self.image:
            print("Сначала откройте изображение!")
            return False
        return True

    def open_image(self, path):
        try:
            self.image = Image.open(path)
            print(f"Изображение {os.path.basename(path)} успешно открыто!")
        except FileNotFoundError:
            print("Файл не найден!")

    def save_image(self, path):
        if self._check_image():
            self.image.save(path)
            print(f"Изображение сохранено как {path}")

    def resize_image(self, width, height):
        if self._check_image():
            self.image = self.image.resize((width, height))
            print("Изображение изменено!")

    def rotate_image(self, angle):
        if self._check_image():
            self.image = self.image.rotate(angle, expand=True)
            print("Изображение повернуто!")

    def convert_to_grayscale(self):
        if self._check_image():
            self.image = self.image.convert("L")
            print("Изображение преобразовано в Ч/Б!")

    def apply_blur(self):
        if self._check_image():
            self.image = self.image.filter(ImageFilter.BLUR)
            print("Размытие применено!")

    def adjust_brightness(self, factor):
        if self._check_image():
            self.image = ImageEnhance.Brightness(self.image).enhance(factor)
            print(f"Яркость изменена на {factor}!")

    def add_text(self, text, font_ratio=0.1):
        if self._check_image():
            draw = ImageDraw.Draw(self.image)
            w, h = self.image.size
            size = int(w * font_ratio)
            font = ImageFont.truetype("arial.ttf", size)
            bbox = draw.textbbox((0, 0), text, font=font)
            x = (w - (bbox[2]-bbox[0])) // 2
            y = int(h * 0.05)
            draw.text((x, y), text, fill="black", font=font)
            print(f"Текст '{text}' добавлен!")

    def batch_process(self, folder, action):
        if not os.path.isdir(folder):
            print("Папка не найдена")
            return
        files = [f for f in os.listdir(folder) if f.lower().endswith(('png','jpg','jpeg'))]
        if not files:
            print("В папке нет изображений!")
            return
        print(f"Обрабатывается {len(files)} изображений...")
        for f in files:
            img = Image.open(os.path.join(folder, f))
            if action == "grayscale": img = img.convert("L")
            elif action == "blur": img = img.filter(ImageFilter.BLUR)
            elif action == "resize": img = img.resize((800,600))
            img.save(os.path.join(folder, f"processed_{f}"))
        print("Пакетная обработка завершена!")

def main():
    processor = ImageProcessor()
    opened = False
    while True:
        print("\nМеню:")
        if not opened: print("1. Открыть изображение")
        print("2. Изменить размер\n3. Повернуть\n4. Добавить фильтр\n5. Добавить текст\n"
        "6. Сохранить изображение\n7. Пакетная обработка\n0. Выход")
        choice = input("Выберите действие: ")

        if choice == "1" and not opened:
            processor.open_image(input("Введите путь к изображению: "))
            opened = processor.image is not None
        elif choice == "2":
            processor.resize_image(int(input("Ширина: ")), int(input("Высота: ")))
        elif choice == "3":
            processor.rotate_image(int(input("Угол поворота: ")))
        elif choice == "4":
            f = input("Фильтр (grayscale/blur/brightness): ").lower()
            if f=="grayscale": processor.convert_to_grayscale()
            elif f=="blur": processor.apply_blur()
            elif f=="brightness": processor.adjust_brightness(float(input("Коэффициент: ")))
        elif choice == "5":
            processor.add_text(input("Введите текст: "))
        elif choice == "6":
            processor.save_image(input("Путь для сохранения: "))
        elif choice == "7":
            folder = input("Путь к папке: ")
            action = input("Действие (grayscale/blur/resize): ").lower()
            processor.batch_process(folder, action)
        elif choice == "0":
            break
        else:
            print("Некорректный выбор!")

if __name__ == "__main__":
    main()
