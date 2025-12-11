import tkinter as tk
from tkinter import messagebox
import numpy as np

class MatrixCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Kalkulator Matriks (2x2)")
        
        # Array untuk menyimpan widget Entry (input) Matriks
        self.matrix_A_entries = [[None for _ in range(2)] for _ in range(2)]
        self.matrix_B_entries = [[None for _ in range(2)] for _ in range(2)]
        
        # Variabel untuk Hasil
        self.result_vars = [[tk.StringVar(root) for _ in range(2)] for _ in range(2)]
        
        self.create_widgets()

    def create_widgets(self):
        # Frame Matriks A
        frame_a = tk.LabelFrame(self.root, text="Matriks A", padx=10, pady=10)
        frame_a.grid(row=0, column=0, padx=10, pady=5)
        self.create_matrix_inputs(frame_a, self.matrix_A_entries)

        # Frame Operasi
        frame_ops = tk.LabelFrame(self.root, text="Operasi", padx=10, pady=10)
        frame_ops.grid(row=0, column=1, padx=10, pady=5)
        
        tk.Button(frame_ops, text="A + B", command=lambda: self.perform_operation("tambah")).pack(fill='x', pady=5)
        tk.Button(frame_ops, text="A - B", command=lambda: self.perform_operation("kurang")).pack(fill='x', pady=5)
        tk.Button(frame_ops, text="A x B", command=lambda: self.perform_operation("kali")).pack(fill='x', pady=5)
        
        # Frame Matriks B
        frame_b = tk.LabelFrame(self.root, text="Matriks B", padx=10, pady=10)
        frame_b.grid(row=0, column=2, padx=10, pady=5)
        self.create_matrix_inputs(frame_b, self.matrix_B_entries)

        # Frame Hasil
        frame_result = tk.LabelFrame(self.root, text="Hasil", padx=10, pady=10)
        frame_result.grid(row=1, column=0, columnspan=3, padx=10, pady=10)
        self.create_result_display(frame_result)

    def create_matrix_inputs(self, parent_frame, entry_array):
        for i in range(2):
            for j in range(2):
                entry = tk.Entry(parent_frame, width=5, justify='center')
                entry.grid(row=i, column=j, padx=2, pady=2)
                entry_array[i][j] = entry
    
    def create_result_display(self, parent_frame):
        for i in range(2):
            for j in range(2):
                label = tk.Label(parent_frame, textvariable=self.result_vars[i][j], width=5, relief="groove")
                label.grid(row=i, column=j, padx=5, pady=5)
                self.result_vars[i][j].set("0") # Nilai awal

    def get_matrix_data(self, entry_array):
        matrix_list = []
        try:
            for i in range(2):
                row = []
                for j in range(2):
                    # Ambil nilai, konversi ke float (atau int jika Anda yakin)
                    val = float(entry_array[i][j].get())
                    row.append(val)
                matrix_list.append(row)
            return np.array(matrix_list)
        except ValueError:
            messagebox.showerror("Input Error", "Semua elemen matriks harus berupa angka.")
            return None

    def perform_operation(self, operation):
        matrix_a = self.get_matrix_data(self.matrix_A_entries)
        matrix_b = self.get_matrix_data(self.matrix_B_entries)
        
        if matrix_a is None or matrix_b is None:
            return

        result_matrix = None
        
        if operation == "tambah":
            result_matrix = matrix_a + matrix_b
        elif operation == "kurang":
            result_matrix = matrix_a - matrix_b
        elif operation == "kali":
            # Perkalian matriks menggunakan operator @ (atau np.dot())
            result_matrix = matrix_a @ matrix_b
        
        if result_matrix is not None:
            self.display_result(result_matrix)

    def display_result(self, result_matrix):
        for i in range(2):
            for j in range(2):
                # Format hasil menjadi string (membulatkan untuk tampilan)
                self.result_vars[i][j].set(f"{result_matrix[i, j]:.2f}")

if __name__ == "__main__":
    root = tk.Tk()
    app = MatrixCalculator(root)
    root.mainloop()