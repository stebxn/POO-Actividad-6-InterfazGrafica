import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import math

class FiguraGeometrica:
    def calcular_area(self):
        pass
    
    def calcular_perimetro(self):
        pass

class Circulo(FiguraGeometrica):
    def __init__(self, radio):
        self.radio = radio

    def calcular_area(self):
        return math.pi * (self.radio ** 2)

    def calcular_perimetro(self):
        return 2 * math.pi * self.radio

class Rectangulo(FiguraGeometrica):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura

    def calcular_perimetro(self):
        return (2 * self.base) + (2 * self.altura)

class Cuadrado(Rectangulo):
    def __init__(self, lado):
        super().__init__(lado, lado)

class TrianguloRectangulo(FiguraGeometrica):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_hipotenusa(self):
        return math.sqrt((self.base ** 2) + (self.altura ** 2))

    def calcular_area(self):
        return (self.base * self.altura) / 2

    def calcular_perimetro(self):
        return self.base + self.altura + self.calcular_hipotenusa()

    def determinar_tipo_triangulo(self):
        hipotenusa = self.calcular_hipotenusa()
        if (self.base == self.altura) and (self.base == hipotenusa):
            return "Equilátero"
        elif (self.base != self.altura) and (self.base != hipotenusa) and (self.altura != hipotenusa):
            return "Escaleno"
        else:
            return "Isósceles"

class InterfazFiguras:
    def __init__(self, root):
        self.root = root
        self.root.title("Figuras Geométricas")
        self.root.geometry("500x450")
        
        tk.Label(root, text="Calculadora de Figuras", font=("Arial", 16, "bold")).pack(pady=10)
        
        frame_selector = tk.Frame(root)
        frame_selector.pack(pady=5)
        tk.Label(frame_selector, text="Selecciona una figura:").pack(side=tk.LEFT, padx=5)
        
        self.combo_figuras = ttk.Combobox(frame_selector, 
                                          values=["Círculo", "Rectángulo", "Cuadrado", "Triángulo Rectángulo"],
                                          state="readonly", width=20)
        self.combo_figuras.current(0)
        self.combo_figuras.pack(side=tk.LEFT)
        self.combo_figuras.bind("<<ComboboxSelected>>", self.actualizar_campos)

        self.frame_inputs = tk.LabelFrame(root, text="Datos de Entrada", padx=10, pady=10)
        self.frame_inputs.pack(fill="both", expand="yes", padx=20, pady=10)

        self.lbl_campo1 = tk.Label(self.frame_inputs, text="Campo 1:")
        self.entry_campo1 = tk.Entry(self.frame_inputs)
        
        self.lbl_campo2 = tk.Label(self.frame_inputs, text="Campo 2:")
        self.entry_campo2 = tk.Entry(self.frame_inputs)

        tk.Button(root, text="Calcular", bg="#add8e6", font=("Arial", 10, "bold"),
                  command=self.calcular).pack(pady=10)

        self.frame_resultados = tk.LabelFrame(root, text="Resultados", padx=10, pady=10)
        self.frame_resultados.pack(fill="both", expand="yes", padx=20, pady=10)

        self.lbl_res_area = tk.Label(self.frame_resultados, text="Área: -", font=("Arial", 11))
        self.lbl_res_area.pack(anchor="w")
        
        self.lbl_res_perimetro = tk.Label(self.frame_resultados, text="Perímetro: -", font=("Arial", 11))
        self.lbl_res_perimetro.pack(anchor="w")

        self.actualizar_campos()

    def actualizar_campos(self, event=None):
        figura = self.combo_figuras.get()
        
        self.entry_campo1.delete(0, tk.END)
        self.entry_campo2.delete(0, tk.END)
        self.lbl_res_area.config(text="Área: -")
        self.lbl_res_perimetro.config(text="Perímetro: -")

        if figura == "Círculo":
            self.lbl_campo1.config(text="Radio:")
            self.lbl_campo1.grid(row=0, column=0, sticky="e", pady=5)
            self.entry_campo1.grid(row=0, column=1, pady=5)
            
            self.lbl_campo2.grid_forget() 
            self.entry_campo2.grid_forget()
            
        elif figura == "Cuadrado":
            self.lbl_campo1.config(text="Lado:")
            self.lbl_campo1.grid(row=0, column=0, sticky="e", pady=5)
            self.entry_campo1.grid(row=0, column=1, pady=5)
            
            self.lbl_campo2.grid_forget()
            self.entry_campo2.grid_forget()
            
        else: 
            self.lbl_campo1.config(text="Base:")
            self.lbl_campo1.grid(row=0, column=0, sticky="e", pady=5)
            self.entry_campo1.grid(row=0, column=1, pady=5)
            
            self.lbl_campo2.config(text="Altura:")
            self.lbl_campo2.grid(row=1, column=0, sticky="e", pady=5)
            self.entry_campo2.grid(row=1, column=1, pady=5)

    def calcular(self):
        figura_seleccionada = self.combo_figuras.get()
        try:
            v1 = float(self.entry_campo1.get())
            v2 = 0
            if figura_seleccionada in ["Rectángulo", "Triángulo Rectángulo"]:
                v2 = float(self.entry_campo2.get())

            mi_figura = None
            
            if figura_seleccionada == "Círculo":
                mi_figura = Circulo(radio=v1)
            elif figura_seleccionada == "Cuadrado":
                mi_figura = Cuadrado(lado=v1)
            elif figura_seleccionada == "Rectángulo":
                mi_figura = Rectangulo(base=v1, altura=v2)
            elif figura_seleccionada == "Triángulo Rectángulo":
                mi_figura = TrianguloRectangulo(base=v1, altura=v2)

            if mi_figura:
                area = mi_figura.calcular_area()
                perim = mi_figura.calcular_perimetro()
                
                self.lbl_res_area.config(text=f"Área: {area:.2f}")
                self.lbl_res_perimetro.config(text=f"Perímetro: {perim:.2f}")

        except ValueError:
            messagebox.showerror("Error", "Por favor ingresa valores numéricos válidos.")

if __name__ == "__main__":
    root = tk.Tk()
    app = InterfazFiguras(root)
    root.mainloop()