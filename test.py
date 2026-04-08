import flet as ft
import os
from datetime import datetime

HISTORY_FILE = "history.txt"


def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return f.readlines()
    return []


def save_history(history):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        f.writelines(history)

def main(page: ft.Page):
    text = ft.Text(value='')
    field = ft.TextField(label='Введите имя')
    favorites = []

    history = load_history()

    def show_name(e):
        name = field.value
        greeting = f"Привет, {name}!\n"
        text.value = greeting
        history.append(greeting)
        if len(history) > 5:
            history.pop(0)
        save_history(history)
        page.update()

    def add_to_favorites(e):
        name = field.value
        if name not in favorites:
            favorites.append(name)
        favorites_text.value = f"Любимые имена:\n" + "\n".join(favorites)
        page.update()

    def filter_time(greeting_time_of_day):
        filtered_history = []
        for greeting in history:
            if greeting_time_of_day == "morning" and datetime.now().hour < 12:
                filtered_history.append(greeting)
            elif greeting_time_of_day == "evening" and datetime.now().hour >= 12:
                filtered_history.append(greeting)
        history_text.value = "".join(filtered_history)
        page.update()

    btn = ft.Button(content=ft.Text("Показать"), on_click=show_name)
    fav_btn = ft.Button(content=ft.Text("Добавить в избранное"), on_click=add_to_favorites)
    morning_btn = ft.Button(content=ft.Text("Показать утренние"), on_click=lambda e: filter_time("morning"))
    evening_btn = ft.Button(content=ft.Text("Показать вечерние"), on_click=lambda e: filter_time("evening"))

    history_text = ft.Text(value="История:\n" + "".join(history))
    favorites_text = ft.Text(value="Любимые имена:")  

    page.add(text, field, btn, fav_btn, morning_btn, evening_btn, history_text, favorites_text)

ft.run(main, view=ft.AppView.WEB_BROWSER) 