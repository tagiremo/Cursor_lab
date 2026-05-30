from pynput import mouse
from time import perf_counter
from logger import DataLogger
import math

logger = DataLogger()

# Данные для расчётов
prev_x = None
prev_y = None
prev_time = None
prev_speed = None

def calculate_distance(x1, y1, x2, y2):
    """Евклидово расстояние между двумя точками"""
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

def on_move(x, y):
    global prev_x, prev_y, prev_time, prev_speed
    
    current_time = perf_counter()
    
    # Начальные значения
    dx = None
    dy = None
    distance = None
    speed = None
    acceleration = None
    
    if prev_x is not None and prev_time is not None:
        dx = x - prev_x
        dy = y - prev_y
        distance = calculate_distance(prev_x, prev_y, x, y)
        time_diff = current_time - prev_time
        
        if time_diff > 0:
            speed = distance / time_diff
            
            # Ускорение = изменение скорости / время
            if prev_speed is not None:
                acceleration = (speed - prev_speed) / time_diff
    
    # Логируем движение
    logger.write_row([
        current_time,
        "move",
        x,
        y,
        dx,
        dy,
        speed,
        acceleration,
        distance
    ])
    
    # Обновляем предыдущие значения
    prev_x = x
    prev_y = y
    prev_time = current_time
    prev_speed = speed

def on_click(x, y, button, pressed):
    current_time = perf_counter()
    
    event_type = "click_down" if pressed else "click_up"
    
    logger.write_row([
        current_time,
        event_type,
        x,
        y,
        None,  # dx
        None,  # dy
        None,  # speed
        None,  # acceleration
        None   # distance
    ])
    
    print(f"[{event_type}] ({x}, {y}) - {button}")

def on_scroll(x, y, dx, dy):
    current_time = perf_counter()
    
    logger.write_row([
        current_time,
        "scroll",
        x,
        y,
        dx,
        dy,
        None,
        None,
        None
    ])
    
    print(f"[SCROLL] ({x}, {y}) - delta: ({dx}, {dy})")

print("\n" + "="*50)
print("ЛАБОРАТОРНАЯ: КУРСОРНЫЙ ПОЧЕРК")
print("Отслеживание движений мыши/курсора")
print("="*50)
print("\nПрограмма запущена!")
print("Данные записываются в data.csv")
print("Для выхода нажмите Ctrl+C\n")

# Запуск слушателя мыши
with mouse.Listener(
    on_move=on_move,
    on_click=on_click,
    on_scroll=on_scroll
) as listener:
    try:
        listener.join()
    except KeyboardInterrupt:
        print("\n\nПрограмма остановлена пользователем")
        print(f"Данные сохранены в {logger.filename}")