import tkinter as tk
from tkinter import messagebox
import math

class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def calcular_area(self):
        return math.pi * (self.radio ** 2)

    def calcular_perimetro(self):
        return 2 * math.pi * self.radio

class Cilindro(Circulo):
    def __init__(self, radio, altura):
        super().__init__(radio) 
        self.altura = altura

    def calcular_volumen(self):
        return self.calcular_area() * self.altura

    def calcular_superficie(self):
        area_base = self.calcular_area()
        perimetro_base = self.calcular_perimetro()
        return (2 * area_base) + (perimetro_base * self.altura)

class VentanaCilindro:
    def __init__(self, root):
        self.root = root
        self.root.title("Ejercicio 8.5 - Cilindro")
        self.root.geometry("400x350")

        frame_datos = tk.LabelFrame(root, text="Dimensiones", padx=10, pady=10)
        frame_datos.pack(padx=20, pady=10, fill="x")

        tk.Label(frame_datos, text="Radio (cm):").grid(row=0, column=0, padx=5, pady=5)
        self.entry_radio = tk.Entry(frame_datos)
        self.entry_radio.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame_datos, text="Altura (cm):").grid(row=1, column=0, padx=5, pady=5)
        self.entry_altura = tk.Entry(frame_datos)
        self.entry_altura.grid(row=1, column=1, padx=5, pady=5)

        tk.Button(root, text="Calcular", bg="#a8e6cf", font=("Arial", 10, "bold"), 
                  command=self.calcular).pack(pady=10)

        self.lbl_volumen = tk.Label(root, text="Volumen: ", font=("Arial", 12))
        self.lbl_volumen.pack(pady=5)

        self.lbl_superficie = tk.Label(root, text="Superficie: ", font=("Arial", 12))
        self.lbl_superficie.pack(pady=5)

    def calcular(self):
        try:
            r = float(self.entry_radio.get())
            h = float(self.entry_altura.get())

            mi_cilindro = Cilindro(r, h)
            
            vol = mi_cilindro.calcular_volumen()
            sup = mi_cilindro.calcular_superficie()

            self.lbl_volumen.config(text=f"Volumen: {vol:.2f} cm³")
            self.lbl_superficie.config(text=f"Superficie: {sup:.2f} cm²")

        except ValueError:
            messagebox.showerror("Error", "Ingrese valores numéricos válidos.")

if __name__ == "__main__":
    root = tk.Tk()
    app = VentanaCilindro(root)
    root.mainloop()