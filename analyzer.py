import pandas as pd
import os
import math


def show_stats():
    if not os.path.exists("data.csv"):
        print("\nНет данных. Сначала запустите main.py и подвигайте мышью")
        return
    
    df = pd.read_csv("data.csv")
    
    if len(df) == 0:
        print("\nНет записей в data.csv")
        return
    
    print("\n" + "="*50)
    print("АНАЛИЗ КУРСОРНОГО ПОЧЕРКА")
    print("="*50)
    
    # Отделяем движения от кликов
    moves = df[df["event_type"] == "move"]
    clicks = df[df["event_type"].str.contains("click")]
    scrolls = df[df["event_type"] == "scroll"]
    
    print(f"\n📊 ОБЩАЯ СТАТИСТИКА:")
    print(f"   Всего событий: {len(df)}")
    print(f"   Движений: {len(moves)}")
    print(f"   Кликов: {len(clicks)}")
    print(f"   Скроллов: {len(scrolls)}")
    
    # Анализ движений
    if len(moves) > 0:
        # Скорость
        speeds = pd.to_numeric(moves["speed"], errors="coerce").dropna()
        if len(speeds) > 0:
            print(f"\n📈 СКОРОСТЬ ДВИЖЕНИЯ КУРСОРА:")
            print(f"   Средняя: {speeds.mean():.2f} пикс/сек")
            print(f"   Максимальная: {speeds.max():.2f} пикс/сек")
            print(f"   Минимальная: {speeds.min():.2f} пикс/сек")
        
        # Ускорение
        accels = pd.to_numeric(moves["acceleration"], errors="coerce").dropna()
        if len(accels) > 0:
            print(f"\n⚡ УСКОРЕНИЕ:")
            print(f"   Среднее: {accels.mean():.2f} пикс/сек²")
            print(f"   Макс. ускорение: {accels.max():.2f} пикс/сек²")
        
        # Расстояния между точками
        distances = pd.to_numeric(moves["distance_from_prev"], errors="coerce").dropna()
        if len(distances) > 0:
            print(f"\n📏 ПЕРЕМЕЩЕНИЯ:")
            print(f"   Среднее расстояние между замерами: {distances.mean():.2f} пикс")
            print(f"   Общий путь курсора: {distances.sum():.2f} пикс")
    
    # Анализ кликов
    if len(clicks) > 0:
        print(f"\n🖱️ КЛИКИ:")
        print(f"   Всего кликов: {len(clicks)}")
        
        # Координаты кликов
        click_x = pd.to_numeric(clicks["x"], errors="coerce").dropna()
        click_y = pd.to_numeric(clicks["y"], errors="coerce").dropna()
        
        if len(click_x) > 0:
            print(f"   Средняя X клика: {click_x.mean():.1f}")
            print(f"   Средняя Y клика: {click_y.mean():.1f}")
    
    # Область экрана
    if len(moves) > 0:
        xs = pd.to_numeric(moves["x"], errors="coerce").dropna()
        ys = pd.to_numeric(moves["y"], errors="coerce").dropna()
        
        if len(xs) > 0:
            print(f"\n🖥️ ОБЛАСТЬ ЭКРАНА:")
            print(f"   X: от {xs.min():.0f} до {xs.max():.0f}")
            print(f"   Y: от {ys.min():.0f} до {ys.max():.0f}")
    
    # Самые частые клики
    if len(clicks) > 0:
        from collections import Counter
        click_positions = list(zip(clicks["x"], clicks["y"]))
        common_clicks = Counter(click_positions).most_common(3)
        
        if common_clicks:
            print(f"\n📍 ПОПУЛЯРНЫЕ МЕСТА КЛИКОВ:")
            for pos, count in common_clicks:
                print(f"   ({pos[0]:.0f}, {pos[1]:.0f}) — {count} раз")


def show_trajectory():
    """Показывает последние 10 точек траектории"""
    if not os.path.exists("data.csv"):
        print("\nНет данных")
        return
    
    df = pd.read_csv("data.csv")
    moves = df[df["event_type"] == "move"].tail(10)
    
    if len(moves) == 0:
        print("Нет данных о движениях")
        return
    
    print("\n" + "-"*50)
    print("ПОСЛЕДНИЕ 10 ТОЧЕК ТРАЕКТОРИИ:")
    print("-"*50)
    
    for i, row in moves.iterrows():
        print(f"({row['x']:.0f}, {row['y']:.0f}) — "
              f"скорость: {row['speed']:.1f} пикс/сек" if pd.notna(row['speed']) else "")


if __name__ == "__main__":
    show_stats()
    show_trajectory()