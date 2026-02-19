import tkinter as tk
from tkinter import ttk, messagebox

from logic.cyclic import calculate_f_scalar
from utils.validator import parse_float, parse_float_list


class CyclicTab(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent, padding=20)
        self._build_ui()

    def _build_ui(self):
        ttk.Label(self, text="Циклічна частина", font=("Helvetica", 14, "bold"))\
            .grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 6))

        ttk.Label(self, text="f = Σ (aᵢ² + 56·cᵢ·f·gᵢ),  i = 0..10",
                  font=("Courier", 12), foreground="#2255aa")\
            .grid(row=1, column=0, columnspan=2, sticky="w", pady=(0, 15))

        hint = ttk.Label(self, text="Вводьте 11 чисел через пробіл для a, c, g",
                         foreground="gray", font=("Helvetica", 9))
        hint.grid(row=2, column=0, columnspan=2, sticky="w", pady=(0, 10))

        # f scalar
        ttk.Label(self, text="f =").grid(row=3, column=0, sticky="e", padx=(0, 8), pady=5)
        self.entry_f = ttk.Entry(self, width=50)
        self.entry_f.grid(row=3, column=1, sticky="w", pady=5)

        # a list
        ttk.Label(self, text="a (11 чисел) =").grid(row=4, column=0, sticky="ne", padx=(0, 8), pady=5)
        self.entry_a = ttk.Entry(self, width=50)
        self.entry_a.grid(row=4, column=1, sticky="w", pady=5)

        # c list
        ttk.Label(self, text="c (11 чисел) =").grid(row=5, column=0, sticky="ne", padx=(0, 8), pady=5)
        self.entry_c = ttk.Entry(self, width=50)
        self.entry_c.grid(row=5, column=1, sticky="w", pady=5)

        # g list
        ttk.Label(self, text="g (11 чисел) =").grid(row=6, column=0, sticky="ne", padx=(0, 8), pady=5)
        self.entry_g = ttk.Entry(self, width=50)
        self.entry_g.grid(row=6, column=1, sticky="w", pady=5)

        # Buttons
        btn_frame = ttk.Frame(self)
        btn_frame.grid(row=7, column=0, columnspan=2, pady=15, sticky="w")
        ttk.Button(btn_frame, text="Обчислити", command=self.calculate).pack(side="left", padx=(0, 10))
        ttk.Button(btn_frame, text="Очистити", command=self.clear).pack(side="left")

        # Result
        ttk.Label(self, text="f =", font=("Helvetica", 12, "bold"))\
            .grid(row=8, column=0, sticky="e", padx=(0, 8))
        self.result_var = tk.StringVar(value="—")
        ttk.Label(self, textvariable=self.result_var, font=("Courier", 13, "bold"),
                  foreground="#117733")\
            .grid(row=8, column=1, sticky="w")

        # Table
        ttk.Label(self, text="Таблиця кроків:", font=("Helvetica", 11, "bold"))\
            .grid(row=9, column=0, columnspan=2, sticky="w", pady=(12, 4))

        cols = ("i", "aᵢ", "cᵢ", "gᵢ", "доданок")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=11)
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, anchor="center")
        self.tree.grid(row=10, column=0, columnspan=2, sticky="w")

    def calculate(self):
        try:
            f_val = parse_float(self.entry_f.get(), "f")
            a_list = parse_float_list(self.entry_a.get(), "a", 11)
            c_list = parse_float_list(self.entry_c.get(), "c", 11)
            g_list = parse_float_list(self.entry_g.get(), "g", 11)

            total, steps = calculate_f_scalar(a_list, c_list, f_val, g_list)
            self.result_var.set(f"{total:.6f}")

            # Fill table
            for row in self.tree.get_children():
                self.tree.delete(row)
            for s in steps:
                self.tree.insert("", "end", values=(
                    s["i"],
                    f"{s['a_i']:.3f}",
                    f"{s['c_i']:.3f}",
                    f"{s['g_i']:.3f}",
                    f"{s['term']:.4f}"
                ))
        except ValueError as e:
            messagebox.showerror("Помилка вводу", str(e))

    def clear(self):
        for entry in (self.entry_f, self.entry_a, self.entry_c, self.entry_g):
            entry.delete(0, "end")
        self.result_var.set("—")
        for row in self.tree.get_children():
            self.tree.delete(row)

    def load_from_data(self, data: dict):
        if "f" in data:
            self.entry_f.delete(0, "end")
            self.entry_f.insert(0, data["f"])
        if "a_list" in data:
            self.entry_a.delete(0, "end")
            self.entry_a.insert(0, data["a_list"])
        if "c_list" in data:
            self.entry_c.delete(0, "end")
            self.entry_c.insert(0, data["c_list"])
        if "g_list" in data:
            self.entry_g.delete(0, "end")
            self.entry_g.insert(0, data["g_list"])
