import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from ui.linear_tab import LinearTab
from ui.equation_tab import EquationTab
from ui.cyclic_tab import CyclicTab
from utils.file_io import load_from_file, save_result, get_sample_input_content

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Лабораторна робота №1")
        self.resizable(True, True)
        self.minsize(700, 500)
        self._apply_style()
        self._build_menu()
        self._build_ui()

    def _apply_style(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TNotebook.Tab", padding=[12, 6], font=("Helvetica", 10))
        style.configure("TFrame", background="#fafafa")
        style.configure("TLabel", background="#fafafa")

    def _build_menu(self):
        menubar = tk.Menu(self)
        self.config(menu=menubar)

        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Файл", menu=file_menu)
        file_menu.add_command(label="Завантажити дані з файлу...", command=self.load_file)
        file_menu.add_command(label="Зберегти результати...", command=self.save_results)
        file_menu.add_separator()
        file_menu.add_command(label="Створити приклад input.txt", command=self.create_sample)
        file_menu.add_separator()
        file_menu.add_command(label="Вихід", command=self.quit)

        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Довідка", menu=help_menu)
        help_menu.add_command(label="Про програму", command=self.show_about)

    def _build_ui(self):
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.linear_tab = LinearTab(self.notebook)
        self.equation_tab = EquationTab(self.notebook)
        self.cyclic_tab = CyclicTab(self.notebook)

        self.notebook.add(self.linear_tab,   text="  Лінійний  ")
        self.notebook.add(self.equation_tab, text="  Рівняння  ")
        self.notebook.add(self.cyclic_tab,   text="  Циклічний  ")

    def load_file(self):
        path = filedialog.askopenfilename(
            title="Відкрити файл даних",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if not path:
            return
        try:
            data = load_from_file(path)
            self.linear_tab.load_from_data(data)
            self.cyclic_tab.load_from_data(data)
            messagebox.showinfo("Успіх", f"Дані завантажено з:\n{path}")
        except Exception as e:
            messagebox.showerror("Помилка", str(e))

    def save_results(self):
        path = filedialog.asksaveasfilename(
            title="Зберегти результати",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt")]
        )
        if not path:
            return
        lines = [
            "=== Результати Лабораторної роботи №1 ===\n",
            f"Y1 = {self.linear_tab.result_var.get()}\n",
            f"f  = {self.cyclic_tab.result_var.get()}\n",
        ]
        try:
            save_result(path, "\n".join(lines))
            messagebox.showinfo("Збережено", f"Результати збережено у:\n{path}")
        except Exception as e:
            messagebox.showerror("Помилка", str(e))

    def create_sample(self):
        path = filedialog.asksaveasfilename(
            title="Зберегти приклад input.txt",
            initialfile="input.txt",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt")]
        )
        if not path:
            return
        try:
            save_result(path, get_sample_input_content())
            messagebox.showinfo("Готово", f"Файл збережено:\n{path}")
        except Exception as e:
            messagebox.showerror("Помилка", str(e))

    def show_about(self):
        messagebox.showinfo(
            "Про програму",
            "Лабораторна робота №1\n"
            "Варіант 1\n\n"
            "• Лінійний: Y1 = √(a+c) + 1/(a+c)\n"
            "• Рівняння: 57.567x² - 11.675x - 34.114 = 0\n"
            "• Циклічний: f = Σ(aᵢ² + 56·cᵢ·f·gᵢ)\n\n"
            "Python + Tkinter"
        )
