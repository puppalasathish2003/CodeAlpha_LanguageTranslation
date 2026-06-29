import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

# Supported languages
languages = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Korean": "ko"
}

def translate_text():
    text = input_text.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning("Warning", "Please enter text.")
        return

    source = languages[source_lang.get()]
    target = languages[target_lang.get()]

    try:
        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)

    except Exception as e:
        messagebox.showerror("Error", str(e))


def copy_text():
    root.clipboard_clear()
    root.clipboard_append(output_text.get("1.0", tk.END))
    messagebox.showinfo("Copied", "Translated text copied!")

root = tk.Tk()
root.title("AI Language Translation Tool")
root.geometry("700x550")
root.resizable(False, False)

title = tk.Label(
    root,
    text="🌍 AI Language Translation Tool",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="Source").grid(row=0, column=0, padx=20)
tk.Label(frame, text="Target").grid(row=0, column=1, padx=20)

source_lang = ttk.Combobox(frame, values=list(languages.keys()), state="readonly")
source_lang.current(0)
source_lang.grid(row=1, column=0, padx=20)

target_lang = ttk.Combobox(frame, values=list(languages.keys()), state="readonly")
target_lang.current(1)
target_lang.grid(row=1, column=1, padx=20)

tk.Label(root, text="Enter Text").pack(pady=5)

input_text = tk.Text(root, height=8, width=70)
input_text.pack()

tk.Button(
    root,
    text="Translate",
    command=translate_text,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11, "bold")
).pack(pady=10)

tk.Label(root, text="Translated Text").pack()

output_text = tk.Text(root, height=8, width=70)
output_text.pack()

tk.Button(
    root,
    text="Copy",
    command=copy_text,
    bg="#2196F3",
    fg="white",
    font=("Arial", 11, "bold")
).pack(pady=10)

root.mainloop()