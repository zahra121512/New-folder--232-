import tkinter as tk
from tkinter import ttk
from googletrans import Translator, LANGUAGES
import threading

def get_lang_dict():
    # Reverse LANGUAGES to map name to code
    return {name.title(): code for code, name in LANGUAGES.items()}

LANG_DICT = get_lang_dict()
LANG_NAMES = sorted(LANG_DICT.keys())

def translate_text():
    text = input_text.get("1.0", tk.END).strip()
    dest_lang_name = lang_var.get()
    dest_lang = LANG_DICT.get(dest_lang_name, 'es')
    if not text:
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, "Enter text to translate.")
        return

    def do_translate():
        translator = Translator()
        try:
            translated = translator.translate(text, dest=dest_lang)
            output_text.delete("1.0", tk.END)
            output_text.insert(tk.END, translated.text)
        except Exception as e:
            output_text.delete("1.0", tk.END)
            output_text.insert(tk.END, f"Error: {e}")

    threading.Thread(target=do_translate).start()

def clear_text():
    input_text.delete("1.0", tk.END)
    output_text.delete("1.0", tk.END)

root = tk.Tk()
root.title("Real-Time Multi-Language Translator")

tk.Label(root, text="Enter text:").pack()
input_frame = tk.Frame(root)
input_frame.pack()
input_text = tk.Text(input_frame, height=5, width=50)
input_text.pack(side=tk.LEFT)
input_scroll = tk.Scrollbar(input_frame, command=input_text.yview)
input_scroll.pack(side=tk.RIGHT, fill=tk.Y)
input_text.config(yscrollcommand=input_scroll.set)

tk.Label(root, text="Select language:").pack()
lang_var = tk.StringVar(value='Spanish')
lang_menu = ttk.Combobox(root, textvariable=lang_var, values=LANG_NAMES, state="readonly")
lang_menu.pack()

tk.Button(root, text="Translate", command=translate_text).pack(pady=2)
tk.Button(root, text="Clear", command=clear_text).pack(pady=2)

tk.Label(root, text="Translated text:").pack()
output_frame = tk.Frame(root)
output_frame.pack()
output_text = tk.Text(output_frame, height=5, width=50)
output_text.pack(side=tk.LEFT)
output_scroll = tk.Scrollbar(output_frame, command=output_text.yview)
output_scroll.pack(side=tk.RIGHT, fill=tk.Y)
output_text.config(yscrollcommand=output_scroll.set)

root.mainloop()