import tkinter as tk
from tkinter import ttk, messagebox

from logic.linear import calculate_y1
from utils.validator import parse_float


class LinearTab(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent, padding=20)
        self._build_ui()

    def _build_ui(self):
        # Title
        title = ttk.Label(self, text="Лінійна частина", font=("Helvetica", 14, "bold"))
        title.grid(row=0, column=0, columnspan=3, pady=(0, 10), sticky="w")

        formula = ttk.Label(self, text="Y1 = √(a + c) + 1/(a + c)",
                            font=("Courier", 12), foreground="#2255aa")
        formula.grid(row=1, column=0, columnspan=3, pady=(0, 15), sticky="w")

        # Inputs
        ttk.Label(self, text="a =").grid(row=2, column=0, sticky="e", padx=(0, 8), pady=6)
        self.entry_a = ttk.Entry(self, width=20)
        self.entry_a.grid(row=2, column=1, sticky="w", pady=6)

        ttk.Label(self, text="c =").grid(row=3, column=0, sticky="e", padx=(0, 8), pady=6)
        self.entry_c = ttk.Entry(self, width=20)
        self.entry_c.grid(row=3, column=1, sticky="w", pady=6)

        # Buttons
        btn_frame = ttk.Frame(self)
        btn_frame.grid(row=4, column=0, columnspan=3, pady=15, sticky="w")

        ttk.Button(btn_frame, text="Обчислити", command=self.calculate).pack(side="left", padx=(0, 10))
        ttk.Button(btn_frame, text="Очистити", command=self.clear).pack(side="left")

        # Result
        ttk.Label(self, text="Результат:").grid(row=5, column=0, sticky="ne", padx=(0, 8), pady=6)
        self.result_var = tk.StringVar(value="—")
        result_lbl = ttk.Label(self, textvariable=self.result_var,
                               font=("Courier", 13, "bold"), foreground="#117733")
        result_lbl.grid(row=5, column=1, sticky="w", pady=6)

        # Hint
        hint = ttk.Label(self, text="Умова: (a + c) > 0", foreground="gray", font=("Helvetica", 9))
        hint.grid(row=6, column=0, columnspan=3, sticky="w", pady=(10, 0))

    def calculate(self):
        try:
            a = parse_float(self.entry_a.get(), "a")
            c = parse_float(self.entry_c.get(), "c")
            y = calculate_y1(a, c)
            self.result_var.set(f"Y1 = {y:.6f}")
        except ValueError as e:
            messagebox.showerror("Помилка вводу", str(e))

    def clear(self):
        self.entry_a.delete(0, "end")
        self.entry_c.delete(0, "end")
        self.result_var.set("—")

    def load_from_data(self, data: dict):
        """Заповнює поля зі словника (з файлу)."""
        if "a" in data:
            self.entry_a.delete(0, "end")
            self.entry_a.insert(0, data["a"])
        if "c" in data:
            self.entry_c.delete(0, "end")
            self.entry_c.insert(0, data["c"])
