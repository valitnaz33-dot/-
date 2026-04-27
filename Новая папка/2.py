import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os
quotes = [
    {
        "text": "Будьте собой; все остальные уже заняты.",
        "author": "Оскар Уайльд",
        "topic": "Мотивация"
    },
    {
        "text": "Жизнь — это то, что происходит, пока вы строите планы.",
        "author": "Джон Леннон",
        "topic": "Жизнь"
    },
    {
        "text": "Успех — это умение идти от неудачи к неудаче, не теряя энтузиазма.",
        "author": "Уинстон Черчилль",
        "topic": "Мотивация"
    },
    {
        "text": "В середине трудности кроется возможность.",
        "author": "Альберт Эйнштейн",
        "topic": "Мудрость"
    },
    {
        "text": "Единственное счастье в жизни — это постоянное стремление вперёд.",
        "author": "Эмиль Золя",
        "topic": "Счастье"
    }
]
history = []
def load_history():
    global history
    if os.path.exists("history.json"):
        try:
            with open("history.json", "r", encoding="utf-8") as f:
                history = json.load(f)
        except (json.JSONDecodeError, IOError):
            messagebox.showerror("Ошибка", "Не удалось загрузить историю. Создаётся новая.")
            history = []
    else:
        history = []
def save_history():
    try:
        with open("history.json", "w", encoding="utf-8") as f:
            json.dump(history, f, ensure_ascii=False, indent=4)
    except IOError:
        messagebox.showerror("Ошибка", "Не удалось сохранить историю.")
def generate_quote():
    if not quotes:
        messagebox.showwarning("Предупреждение", "Список цитат пуст!")
        return

    quote = random.choice(quotes)
    history.append(quote)
    save_history()
    update_history_list()
    display_quote(quote)

def update_history_list(filtered_quotes=None):
    listbox.delete(0, tk.END)
    display_list = filtered_quotes if filtered_quotes is not None else history
    for q in display_list:
        listbox.insert(tk.END, f'"{q["text"]}" - {q["author"]} [{q["topic"]}]')
def display_quote(quote):
    quote_text.delete(1.0, tk.END)
    quote_text.insert(tk.END, f'"{quote["text"]}"\n\n- {quote["author"]}\n[{quote["topic"]}]')
def filter_quotes():
    author_filter = author_entry.get().strip().lower()
    topic_filter = topic_entry.get().strip().lower()

    if not author_filter and not topic_filter:
        update_history_list()
        return

    filtered = []
    for q in history:
        author_match = not author_filter or author_filter in q["author"].lower()
        topic_match = not topic_filter or topic_filter in q["topic"].lower()

        if author_match and topic_match:
            filtered.append(q)

    update_history_list(filtered)

def clear_filters():
    author_entry.delete(0, tk.END)
    topic_entry.delete(0, tk.END)
    update_history_list()
root = tk.Tk()
root.title("Random Quote Generator")
root.geometry("800x600")
root.resizable(True, True)

load_history()
generate_button = ttk.Button(root, text="Сгенерировать цитату", command=generate_quote)
generate_button.pack(pady=10)
quote_text = tk.Text(root, height=5, width=80, wrap=tk.WORD, font=("Arial", 12))
quote_text.pack(pady=10, padx=20)

filter_frame = ttk.Frame(root)
filter_frame.pack(pady=10)

ttk.Label(filter_frame, text="Автор:").grid(row=0, column=0, padx=5)
author_entry = ttk.Entry(filter_frame, width=20)
author_entry.grid(row=0, column=1, padx=5)
ttk.Label(filter_frame, text="Тема:").grid(row=0, column=2, padx=5)
topic_entry = ttk.Entry(filter_frame, width=20)
topic_entry.grid(row=0, column=3, padx=5)

filter_button = ttk.Button(filter_frame, text="Применить фильтр", command=filter_quotes)
filter_button.grid(row=0, column=4, padx=5)
clear_button = ttk.Button(filter_frame, text="Очистить фильтры", command=clear_filters)
clear_button.grid(row=0, column=5, padx=5)
ttk.Label(root, text="История цитат:").pack()
listbox = tk.Listbox(root, width=90, height=15)
listbox.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
update_history_list()
root.mainloop()
