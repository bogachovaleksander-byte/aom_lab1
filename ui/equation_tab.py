import tkinter as tk
from tkinter import ttk

from logic.equation import solve_quadratic


class EquationTab(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent, padding=20)
        self._build_ui()

    def _build_ui(self):
        ttk.Label(self, text="Розв'язання рівняння", font=("Helvetica", 14, "bold"))\
            .grid(row=0, column=0, pady=(0, 10), sticky="w")

        ttk.Label(self, text="57.567x² − 11.675x − 34.114 = 0",
                  font=("Courier", 12), foreground="#2255aa")\
            .grid(row=1, column=0, pady=(0, 15), sticky="w")

        ttk.Label(self, text="Коефіцієнти фіксовані за умовою задачі.",
                  foreground="gray")\
            .grid(row=2, column=0, sticky="w", pady=(0, 15))

        ttk.Button(self, text="Знайти корені", command=self.solve)\
            .grid(row=3, column=0, sticky="w", pady=(0, 15))

        # Result box
        ttk.Label(self, text="Результат:", font=("Helvetica", 11, "bold"))\
            .grid(row=4, column=0, sticky="w")

        self.result_text = tk.Text(self, height=8, width=55, state="disabled",
                                   font=("Courier", 11), bg="#f4f4f4", relief="flat",
                                   borderwidth=1)
        self.result_text.grid(row=5, column=0, sticky="w", pady=(5, 0))

    def solve(self):
        roots, description = solve_quadratic()

        self.result_text.config(state="normal")
        self.result_text.delete("1.0", "end")

        self.result_text.insert("end", f"Опис: {description}\n\n")
        if roots:
            for i, r in enumerate(roots, 1):
                self.result_text.insert("end", f"  x{i} = {r:.6f}\n")
            # Verification
            self.result_text.insert("end", "\nПеревірка (підстановка):\n")
            for i, r in enumerate(roots, 1):
                val = 57.567 * r**2 - 11.675 * r - 34.114
                self.result_text.insert("end", f"  f(x{i}) = {val:.2e}\n")
        else:
            self.result_text.insert("end", "  Дійсних коренів немає.\n")

        self.result_text.config(state="disabled")
