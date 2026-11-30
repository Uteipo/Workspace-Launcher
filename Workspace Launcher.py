import customtkinter as ctk
from tkinter import messagebox, filedialog
import winreg
import json
import sys
import os 
import subprocess
import webbrowser
ctk.set_appearance_mode('dark')
ctk.set_default_color_theme('blue')
app = ctk.CTk()
app.title('Workspace Launcher')
app.geometry('1000x650')
app.resizable(False, False)
title = ctk.CTkLabel(app, text='Workspace Launcher', font=ctk.CTkFont(family='Segoe UI', size=22, weight='bold'))
title.pack(pady=(22, 4))
subtitle = ctk.CTkLabel(app, text='Запуск рабочих и игровых сценариев в один клик', font=ctk.CTkFont(family='Segoe UI', size=13), text_color='#a1a1aa')
subtitle.pack(pady=(0, 20))
grid_frame = ctk.CTkScrollableFrame(app, fg_color='transparent')
grid_frame.pack(fill='both', expand=True, padx=25, pady=10)  
grid_frame.grid_columnconfigure((0, 1), weight=1)
def reset_cards():
    if messagebox.askyesno('Сброс карточек', 'Вернуть стандартный набор карточек?'):
        cards.clear()
        cards.extend(DEFAULT_CARDS)
        save_cards(cards)
        render_cards()
def delete_card(index):
    if messagebox.askyesno('Удаление', 'Удалить эту карточку?'):
        cards.pop(index)
        save_cards(cards)
        render_cards()
def render_cards():
    for widget in grid_frame.winfo_children():
        widget.destroy()
    for index, card in enumerate(cards):
        row = index // 2 
        col = index % 2 
        card_frame = ctk.CTkFrame(grid_frame, fg_color='#27272a', corner_radius=15, height=175)
        card_frame.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
        card_frame.pack_propagate(False)
        
        card_title = ctk.CTkLabel(card_frame, text=card['title'], font=ctk.CTkFont(family='Segoe UI', size=16, weight='bold'))
        card_title.pack(pady=(15, 5))
        
        del_btn = ctk.CTkButton(card_frame, text='✕', width=28, height=28, fg_color='transparent', hover_color='#3f3f46', text_color='#a1a1aa', command=lambda idx=index: delete_card(idx))
        del_btn.place(relx=1.0, rely=0.0, x=-8, y=8, anchor='ne')
        
        card_desc = ctk.CTkLabel(card_frame, text=card['desc'], font=ctk.CTkFont(family='Segoe UI', size=12), text_color='#a1a1aa')
        card_desc.pack(pady=(0, 15))
        
        card_btn = ctk.CTkButton(card_frame, text=card['btn_text'], corner_radius=10, height=36, fg_color=card['btn_color'], command=lambda c=card: run_card_action(c))
        card_btn.pack(side='bottom', fill='x', padx=15, pady=15)
def run_card_action(card):
    print('КЛИК ПО КАРТОЧКЕ:', card)
    if card['id'] == 'game':
        run_game_mode()
    elif card['id'] == 'dev':
        run_dev_mode()
    elif card['id'] == 'sleep':
        run_sleep_mode()
    else:
        for item in card['target'].split(';'):
            item = item.strip()
            if not item:
                continue
            try:
                if item.startswith('http'):
                    webbrowser.open(item)
                else:
                    norm_path = os.path.normpath(item)
                    subprocess.Popen([norm_path], cwd=os.path.dirname(norm_path), shell=True)
            except Exception as e:    
                messagebox.showerror('Ошибка запуска', f'Не удалось открыть:\n{e}')
APP_DIR = os.path.join(os.getenv('LOCALAPPDATA'), 'WorkspaceLauncher')
os.makedirs(APP_DIR, exist_ok=True)
CONFIG_FILE = os.path.join(APP_DIR, 'cards.json')
DEFAULT_CARDS = [
    {'id': 'game', 'title': 'Игровой режим', 'desc': 'Запуск Steam и макс. производительность', 'btn_text': 'Активировать', 'btn_color': '#1f6aa5', 'target': ''},
    {'id': 'dev', 'title': 'Режим разработки', 'desc': 'Открытие GitHub и рабочей среды', 'btn_text': 'Запустить', 'btn_color': '#1f6aa5', 'target': ''},
    {'id': 'sleep', 'title': 'Выключение ПК', 'desc': 'Мгновенное завершение работы Windows', 'btn_text': 'Выключить', 'btn_color': '#dc2626', 'target': ''}
]
def save_cards(cards_list):
    with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
        json.dump(cards_list, f, ensure_ascii=False, indent=4)
def load_cards():
    if not os.path.exists(CONFIG_FILE):
        save_cards(DEFAULT_CARDS)
        return DEFAULT_CARDS.copy()
    with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)
cards = load_cards()
def run_game_mode():
    subprocess.run(['powercfg', '/setactive', '8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c'], creationflags=subprocess.CREATE_NO_WINDOW)
    try: 
        os.startfile(r'C:\Program Files (x86)\Steam\steam.exe') 
    except FileNotFoundError:
        pass
    messagebox.showinfo('Игровой режим', 'Максимальная производительность активирована')
def run_dev_mode():
    webbrowser.open('https://github.com')
    subprocess.run(['code'], shell=True, creationflags=subprocess.CREATE_NO_WINDOW)
    messagebox.showinfo('Режим разработки', 'Рабочие вкладки открыты!')
def run_sleep_mode():
    if messagebox.askyesno('Выключение ПК', 'Вы точно хотите выключить компьютер прямо сейчас?'):
        subprocess.run(['shutdown', '/s', '/t', '0'], creationflags=subprocess.CREATE_NO_WINDOW)
def toggle_autostart():
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Software\Microsoft\Windows\CurrentVersion\Run', 0, winreg.KEY_SET_VALUE)
        if auto_switch.get() == 1:
            winreg.SetValueEx(key, 'WorkspaceLauncher', 0, winreg.REG_SZ, f'"{sys.executable}"')
        else:
            try:
                winreg.DeleteValue(key, 'WorkspaceLauncher')
            except FileNotFoundError:
                pass
        winreg.CloseKey(key)
    except Exception as e:
        messagebox.showerror('Ошибка', f'Не удалось изменить автозагрузку:\n{e}')
def check_autostart():
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Software\Microsoft\Windows\CurrentVersion\Run', 0, winreg.KEY_READ)
        winreg.QueryValueEx(key, 'WorkspaceLauncher')
        winreg.CloseKey(key)
        auto_switch.select()
    except FileNotFoundError:
        pass
bottom_frame = ctk.CTkFrame(app, fg_color='transparent')
bottom_frame.pack(side='bottom', fill='x', padx=25, pady=(0, 15))
def paste_text(event):
    try:
        event.widget.event_generate('<<Paste>>')
    except:
        pass
    return "break"
def open_add_dialog():
    dialog = ctk.CTkToplevel(app)
    dialog.title('Новая карточка')
    dialog.geometry('420x360')
    dialog.resizable(False, False)
    dialog.grab_set()
    ctk.CTkLabel(dialog, text='Название карточки:').pack(pady=(15, 5))
    title_entry = ctk.CTkEntry(dialog, width=340, placeholder_text='Например: YouTube')
    title_entry.pack()
    title_entry.bind('<Control-v>', paste_text)   
    ctk.CTkLabel(dialog, text='Описание:').pack(pady=(12, 5))
    desc_entry = ctk.CTkEntry(dialog, width=340, placeholder_text='Например: Открыть видеохостинг')
    desc_entry.pack()
    desc_entry.bind('<Control-v>', paste_text)   
    ctk.CTkLabel(dialog, text='Ссылка или путь к программе:').pack(pady=(12, 5))
    path_frame = ctk.CTkFrame(dialog, fg_color='transparent')
    path_frame.pack()  
    target_entry = ctk.CTkEntry(path_frame, width=250, placeholder_text='https://... или путь к .exe')
    target_entry.pack(side='left', padx=(0, 8))
    target_entry.bind('<Control-v>', paste_text)
    def browse_file():
        file_path = filedialog.askopenfilename(title='Выберите программу')
        if file_path:   
            current = target_entry.get().strip()
            if current:
                target_entry.insert('end', f'; {file_path}')
            else:
                target_entry.insert(0, file_path)
                
    browse_btn = ctk.CTkButton(path_frame, text='Обзор...', width=82, command=browse_file)
    browse_btn.pack(side='left')
    def save_new_card():
        title_val = title_entry.get().strip()
        desc_val = desc_entry.get().strip()
        target_val = target_entry.get().strip()
        if not title_val or not target_val:
            messagebox.showwarning('Ошибка', 'Заполни название и путь/ссылку!', parent=dialog)
            return
        cards.append({'id': 'custom', 'title': title_val, 'desc': desc_val or 'Пользовательский сценарий', 'btn_text': 'Запустить', 'btn_color': '#1f6aa5', 'target': target_val})
        save_cards(cards)
        render_cards()
        dialog.destroy()
    save_btn = ctk.CTkButton(dialog, text='Сохранить карточку', corner_radius=10, height=36, width=340, command=save_new_card)
    save_btn.pack(pady=22)
add_btn = ctk.CTkButton(bottom_frame, text='+ Добавить карточку', corner_radius=10, height=34, command=open_add_dialog)
add_btn.pack(side='left')
reset_btn = ctk.CTkButton(bottom_frame, text='Сбросить', corner_radius=10, height=34, width=100, fg_color='#3f3f46', hover_color='#52525b', command=reset_cards)
reset_btn.pack(side='left', padx=(10, 0))
auto_switch = ctk.CTkSwitch(bottom_frame, text='Запускать с Windows', font=ctk.CTkFont(family='Segoe UI', size=14), command=toggle_autostart)
auto_switch.pack(side='right')
check_autostart()
render_cards()
app.mainloop()
