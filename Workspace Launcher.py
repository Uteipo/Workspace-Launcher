import customtkinter as ctk
from tkinter import messagebox
import winreg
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
grid_frame = ctk.CTkFrame(app, fg_color='transparent', )
grid_frame.pack(fill='both', expand=True, padx=25, pady=10)  
grid_frame.grid_columnconfigure((0, 1), weight=1)
grid_frame.grid_rowconfigure((0, 1), weight=1)
game_card = ctk.CTkFrame(grid_frame, fg_color='#27272a', corner_radius=15)
game_card.grid(row = 0, column=0, padx=10, pady=10, sticky='nsew')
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
    key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Software\Microsoft\Windows\CurrentVersion\Run', 0, winreg.KEY_SET_VALUE,)
    if  auto_switch.get() == 1:
        winreg.SetValueEx(key, 'WorkspaceLauncher', 0, winreg.REG_SZ, f'"{sys.executable}"')
    else:
        try:
             winreg.DeleteValue(key, 'WorkspaceLauncher')
        except FileNotFoundError:
             pass
    winreg.CloseKey(key)
auto_card = ctk.CTkFrame(grid_frame, fg_color='#27272a', corner_radius=15)
auto_card.grid(row=1, column=1, padx=10, pady=10, sticky='nsew')
auto_title = ctk.CTkLabel(auto_card, text= 'Автозапуск', font=ctk.CTkFont(family='Segoe UI', size=16, weight='bold'))
auto_title.pack(pady=(15, 5))
auto_desc = ctk.CTkLabel(auto_card, text = 'Открывать лаунчер при входе в Windows', font=ctk.CTkFont(family='Segoe UI', size=16, weight='bold'))
auto_switch = ctk.CTkSwitch(auto_card, text='Запускать с Windows',  font=ctk.CTkFont(family='Segoe UI', size=14),command=toggle_autostart)
auto_switch.pack(pady=20)
sleep_card = ctk.CTkFrame(grid_frame, fg_color='#27272a', corner_radius=15)
sleep_card.grid(row=1, column = 0, padx=10, pady=10, stick='nsew')
sleep_title = ctk.CTkLabel (sleep_card, text='Выключение ПК', font=ctk.CTkFont(family='Segoe UI', size=16, weight='bold'))
sleep_title.pack(pady=(15, 5))
sleep_desc= ctk.CTkLabel(sleep_card, text='Мгновенное завершение работы Windows', font=ctk.CTkFont(family='Segoe UI', size=12), text_color='#a1a1aa')
sleep_desc.pack(pady=(0, 15))
ctk.CTkLabel(sleep_card, text='Мгновенное завершение работы Windows', font=ctk.CTkFont(family='Segoe UI', size=12), text_color='#a1a1aa')
sleep_title.pack(pady=(0, 15))
sleep_btn=ctk.CTkButton(sleep_card, text='Выключить', corner_radius=10, height=36, fg_color='#dc2626', hover_color='#b91c1c', command=run_sleep_mode)
sleep_btn.pack(side='bottom', fill='x', padx=15, pady=15)
dev_card = ctk.CTkFrame(grid_frame, fg_color='#27272a', corner_radius=15)
dev_card.grid(row=0, column=1, padx=10, pady=10, sticky='nsew')
dev_title = ctk.CTkLabel(dev_card, text='Режим разработки', font=ctk.CTkFont(family='Segoe UI', size=16, weight='bold'))
dev_title.pack(pady=(15, 5))
dev_desc = ctk.CTkLabel(dev_card, text='Открывать GitHub и рабочей среды', font=ctk.CTkFont(family='Segoe UI', size=12), text_color='#a1a1aa')
dev_desc.pack(pady=(0, 15))
game_title = ctk.CTkLabel(game_card,text= 'Игровой режим', font=ctk.CTkFont(family='Segoe UI', size=12), text_color='#a1a1aa')
game_title.pack(pady=(15, 5))
game_desc = ctk.CTkLabel(game_card, text='Запуск Steam и макс. производительность', font=ctk.CTkFont(family='Segoe UI', size=12,))
game_desc.pack(pady=(0, 15))                 
game_btn=ctk.CTkButton(game_card, text='Активировать', corner_radius=10, height=36,command=run_game_mode)
game_btn.pack(side='bottom', fill='x', padx='15', pady='15')
dev_btn = ctk.CTkButton(dev_card, text= 'Запустить', corner_radius=10, height=36, command=run_dev_mode)
dev_btn.pack(side = 'bottom', fill='x', padx = 15, pady = 15)
app.mainloop()