import tkinter as tk
from tkinter import simpledialog, messagebox
import math

class Notas:
    def __init__(self):
        self.lista_notas = []

    def agregar_nota(self, nota):
        self.lista_notas.append(nota)

    def calcular_promedio(self):
        if not self.lista_notas:
            return 0.0
        suma = sum(self.lista_notas)
        return suma / len(self.lista_notas)

    def calcular_desviacion(self):
        if not self.lista_notas:
            return 0.0
        promedio = self.calcular_promedio()
        suma_diferencias = 0
        for n in self.lista_notas:
            suma_diferencias += (n - promedio) ** 2
        
        varianza = suma_diferencias / len(self.lista_notas)
        return math.sqrt(varianza)

    def calcular_mayor(self):
        if not self.lista_notas:
            return 0.0
        return max(self.lista_notas)

    def calcular_menor(self):
        if not self.lista_notas:
            return 0.0
        return min(self.lista_notas)

def main():
    root = tk.Tk()
    root.withdraw() 

    mis_notas = Notas()
    continuar = True

    while continuar:
        try:
            entrada = simpledialog.askstring("Ingreso de Datos", "Ingrese una nota (o 'fin' para terminar):")
            
            if entrada is None: 
                break
                
            if entrada.lower() == 'fin':
                break
            
            valor = float(entrada)
            if 0 <= valor <= 5.0: 
                mis_notas.agregar_nota(valor)
            else:
                messagebox.showerror("Error", "La nota debe estar entre 0.0 y 5.0")
                
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese un número válido.")

    if len(mis_notas.lista_notas) > 0:
        prom = mis_notas.calcular_promedio()
        desv = mis_notas.calcular_desviacion()
        mayor = mis_notas.calcular_mayor()
        menor = mis_notas.calcular_menor()

        mensaje = (
            f"--- Resultados del Curso ---\n\n"
            f"Notas registradas: {mis_notas.lista_notas}\n"
            f"Promedio: {prom:.2f}\n"
            f"Desviación Estándar: {desv:.2f}\n"
            f"Nota Mayor: {mayor}\n"
            f"Nota Menor: {menor}"
        )
        messagebox.showinfo("Análisis de Notas", mensaje)
    else:
        messagebox.showwarning("Atención", "No se ingresaron notas.")

if __name__ == "__main__":
    main()