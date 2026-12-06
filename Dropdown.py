import tkinter as tk
from tkinter import ttk, messagebox

translations = {
    "sun": {
        "igbo": "anyanwụ",
        "hausa": "rana",
        "yoruba": "oòrùn",
        "idoma": "Ènɔ̀",
        "tiv": "yange"
    },
    "moon": {
        "igbo": "ọnwa",
        "hausa": "wata",
        "yoruba": "òṣùpá",
        "idoma": "Òyìchō / ɔɥá",
        "tiv": None
    },
    "star": {
        "igbo": "kpakpando",
        "hausa": "tauraro",
        "yoruba": "ìràwọ̀",
        "idoma": None,
        "tiv": None
    },
    "sky": {
        "igbo": "mbara igwe",
        "hausa": "sama",
        "yoruba": "sánmà / ojú ọ̀run",
        "idoma": None,
        "tiv": None
    },
    "rain": {
        "igbo": "mmiri ozuzo",
        "hausa": "ruwan sama",
        "yoruba": "òjò",
        "idoma": "ówó",
        "tiv": "ra / la"
    },
    "fire": {
        "igbo": "ọkụ",
        "hausa": "wuta",
        "yoruba": "iná",
        "idoma": "Òlà",
        "tiv": "usu"
    },
    "tree": {
        "igbo": "osisi",
        "hausa": "itace",
        "yoruba": "igi",
        "idoma": "Òchí",
        "tiv": None
    },
    "road": {
        "igbo": "ụzọ",
        "hausa": "hanya",
        "yoruba": "ọ̀nà",
        "idoma": "Òwè",
        "tiv": None
    },
    "market": {
        "igbo": "ahịa",
        "hausa": "kasuwa",
        "yoruba": "ọjà",
        "idoma": None,
        "tiv": None
    },
    "money": {
        "igbo": "ego",
        "hausa": "kuɗi",
        "yoruba": "owó",
        "idoma": "Ìjè",
        "tiv": None
    },
    "watermelon": {
        "igbo": "elegede",
        "hausa": "kankana",
        "yoruba": "elegede / bàrà",
        "idoma": None,
        "tiv": None
    },
    "dog": {
        "igbo": "nkịta",
        "hausa": "kare",
        "yoruba": "ajá",
        "idoma": "Ewo",
        "tiv": "iwya"
    },
    "goat": {
        "igbo": "ewu",
        "hausa": "akuya",
        "yoruba": "ewúrẹ́",
        "idoma": "Èwū",
        "tiv": "ivo"
    },
    "chicken": {
        "igbo": "ọkụkọ",
        "hausa": "kaza",
        "yoruba": "adìyẹ",
        "idoma": "Ūgū",
        "tiv": "ikyegh"
    },
    "river": {
        "igbo": "osimiri",
        "hausa": "kogi",
        "yoruba": "odò",
        "idoma": None,
        "tiv": None
    },
    "mountain": {
        "igbo": "ugwu",
        "hausa": "dutse",
        "yoruba": "òkè",
        "idoma": None,
        "tiv": None
    },
    "day": {
        "igbo": "ụbọchị",
        "hausa": "rana / yini",
        "yoruba": "ọjọ́",
        "idoma": None,
        "tiv": None
    },
    "night": {
        "igbo": "abalị",
        "hausa": "dare",
        "yoruba": "òru",
        "idoma": "Òtú",
        "tiv": "tuwu"
    },
    "happiness": {
        "igbo": "ọṅụ",
        "hausa": "farin ciki",
        "yoruba": "ayọ̀ / ìdùnnú",
        "idoma": "Ngbede",
        "tiv": None
    },
    "peace": {
        "igbo": "udo",
        "hausa": "zaman lafiya",
        "yoruba": "àlàáfíà",
        "idoma": None,
        "tiv": None
    }
}

root = tk.Tk()
root.title("Nigerian Language Translator")
root.geometry("750x650")
root.minsize(650, 550)

header = tk.Frame(root, height=120)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="NIGERIAN LANGUAGES"
).pack()

tk.Label(
    header,
    text="English to Five Nigerian Languages"
).pack()

main_frame = tk.Frame(root, padx=40)
main_frame.pack(fill="both", expand=True)

tk.Label(
    main_frame,
    text="Select Nigerian Language"
).pack(anchor="w")

language_var = tk.StringVar(value="Igbo")

language_dropdown = ttk.Combobox(
    main_frame,
    textvariable=language_var,
    values=["Igbo", "Hausa", "Yoruba", "Idoma", "Tiv"],
    state="readonly"
)

language_dropdown.pack(fill="x")

tk.Label(
    main_frame,
    text="Enter English Word"
).pack(anchor="w")

word_var = tk.StringVar()

word_entry = tk.Entry(
    main_frame,
    textvariable=word_var
)

word_entry.pack(fill="x")

result_frame = tk.Frame(
    main_frame,
    padx=20,
    relief="groove",
    bd=1
)

result_frame.pack(fill="x")

tk.Label(
    result_frame,
    text="TRANSLATION RESULT"
).pack()

english_result = tk.Label(
    result_frame,
    text="English: --"
)

english_result.pack()

translated_result = tk.Label(
    result_frame,
    text="Translation: --",
    wraplength=550
)

translated_result.pack()

language_result = tk.Label(
    result_frame,
    text="Language: --"
)

language_result.pack()


def translate_word():
    word = word_var.get().strip().lower()
    language = language_var.get().lower()

    if not word:
        messagebox.showwarning(
            "Missing Word",
            "Please enter an English word."
        )
        return

    if word not in translations:
        messagebox.showerror(
            "Word Not Found",
            "This word is not available in our database."
        )
        return

    result = translations[word][language]

    english_result.config(
        text=f"English: {word.title()}"
    )

    language_result.config(
        text=f"Language: {language.title()}"
    )

    if result is not None:
        translated_result.config(
            text=result
        )
    else:
        translated_result.config(
            text="Translation not available."
        )


def display_words():
    window = tk.Toplevel(root)
    window.title("Available English Words")
    window.geometry("400x500")

    tk.Label(
        window,
        text="AVAILABLE ENGLISH WORDS"
    ).pack()

    listbox = tk.Listbox(
        window,
        width=35,
        height=20
    )

    listbox.pack(
        padx=20,
        fill="both",
        expand=True
    )

    for number, word in enumerate(translations, start=1):
        listbox.insert(
            tk.END,
            f"{number}. {word.title()}"
        )


def translate_all():
    language = language_var.get().lower()

    window = tk.Toplevel(root)
    window.title(f"All {language.title()} Translations")
    window.geometry("550x600")

    tk.Label(
        window,
        text=f"ALL WORDS IN {language.upper()}"
    ).pack()

    output = tk.Text(
        window,
        wrap="word",
        padx=15
    )

    output.pack(
        fill="both",
        expand=True,
        padx=15
    )

    for number, (word, data) in enumerate(
        translations.items(),
        start=1
    ):
        result = data[language]

        if result is None:
            result = "Not available"

        output.insert(
            tk.END,
            f"{number}. {word.title()} = {result}\n\n"
        )

    output.config(state="disabled")


def display_all_languages():
    window = tk.Toplevel(root)
    window.title("Complete Translation Table")
    window.geometry("800x600")

    tk.Label(
        window,
        text="COMPLETE TRANSLATION TABLE"
    ).pack()

    table_frame = tk.Frame(window)

    table_frame.pack(
        fill="both",
        expand=True,
        padx=10
    )

    columns = (
        "English",
        "Igbo",
        "Hausa",
        "Yoruba",
        "Idoma",
        "Tiv"
    )

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    for column in columns:
        table.heading(
            column,
            text=column
        )

        table.column(
            column,
            width=120,
            anchor="center"
        )

    for word, data in translations.items():
        values = [
            word.title(),
            data["igbo"] or "N/A",
            data["hausa"] or "N/A",
            data["yoruba"] or "N/A",
            data["idoma"] or "N/A",
            data["tiv"] or "N/A"
        ]

        table.insert(
            "",
            tk.END,
            values=values
        )

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=table.yview
    )

    table.configure(
        yscrollcommand=scrollbar.set
    )

    table.pack(
        side="left",
        fill="both",
        expand=True
    )

    scrollbar.pack(
        side="right",
        fill="y"
    )


tk.Button(
    main_frame,
    text="TRANSLATE WORD",
    command=translate_word
).pack(fill="x")

button_frame = tk.Frame(main_frame)
button_frame.pack(fill="x")

tk.Button(
    button_frame,
    text="Available Words",
    command=display_words
).pack(
    side="left",
    expand=True,
    fill="x"
)

tk.Button(
    button_frame,
    text="Translate All",
    command=translate_all
).pack(
    side="left",
    expand=True,
    fill="x"
)

tk.Button(
    button_frame,
    text="All Languages",
    command=display_all_languages
).pack(
    side="left",
    expand=True,
    fill="x"
)

word_entry.bind(
    "<Return>",
    lambda event: translate_word()
)

tk.Label(
    root,
    text="Nigerian Multilingual Translation System | Version 2.0"
).pack()

root.mainloop()
