import tkinter as tk
from tkinter import messagebox
import locale

# Configurar formato de moneda en pesos colombianos
locale.setlocale(locale.LC_ALL, 'es_CO.UTF-8')

# --- Función para limpiar texto numérico ---
def limpiar_numero(texto):
    """
    Limpia una cadena numérica eliminando caracteres no válidos como comas o puntos repetidos.
    """
    texto = texto.replace(",", ".")  # Reemplaza coma por punto decimal
    texto = ''.join([c for c in texto if c.isdigit() or c == '.'])  # Deja solo números y punto
    return texto.strip()

# --- Función para calcular propina ---
def calcular_propina():
    total_txt = entrada_total.get().strip()
    propina_txt = entrada_propina.get().strip()

    try:
        total = float(limpiar_numero(total_txt))
        porcentaje = float(limpiar_numero(propina_txt))

        if total < 0 or porcentaje < 0:
            messagebox.showerror("Error", "Por favor ingresa valores positivos.")
            return

        propina = total * (porcentaje / 100)
        total_pagar = total + propina

        propina_fmt = locale.currency(propina, grouping=True)
        total_fmt = locale.currency(total_pagar, grouping=True)

        resultado.set(f"{total_fmt} (Propina: {propina_fmt})")

    except ValueError:
        messagebox.showerror("Error", "Por favor ingresa valores numéricos válidos.")


# Crear ventana principal
ventana = tk.Tk()
ventana.title("Calculadora de Propina")
ventana.geometry("400x360")
ventana.resizable(False, False)

# Título principal
tk.Label(
    ventana,
    text="💰 Calculadora de Propinas 💰",
    font=("Segoe UI", 14, "bold")
).pack(pady=10)

# --- Campo: Total de la cuenta ---
frame_total = tk.Frame(ventana)
frame_total.pack(pady=5, padx=10, fill="x")

tk.Label(frame_total, text="Total de la cuenta ($ COP):", font=("Segoe UI", 10)).pack(side="left", padx=5)
entrada_total = tk.Entry(frame_total, font=("Segoe UI", 11))
entrada_total.pack(fill="x", pady=4)

# --- Campo: Porcentaje de propina ---
frame_propina = tk.Frame(ventana)
frame_propina.pack(pady=5, padx=10, fill="x")

tk.Label(frame_propina, text="Porcentaje de propina (%):", font=("Segoe UI", 10)).pack(side="left", padx=5)
entrada_propina = tk.Entry(frame_propina, font=("Segoe UI", 11))
entrada_propina.insert(0, "10")
entrada_propina.pack(fill="x", pady=4)

# --- Resultado ---
resultado = tk.StringVar(value="-")

frame_resultado = tk.Frame(ventana)
frame_resultado.pack(pady=10, padx=10)

tk.Label(
    frame_resultado,
    text="Total a pagar (con propina):",
    font=("Segoe UI", 10, "bold")
).grid(row=0, column=0, sticky="e")

tk.Label(
    frame_resultado,
    textvariable=resultado,
    font=("Segoe UI", 12, "bold"),
    fg="green"
).grid(row=0, column=1, sticky="w", padx=5)

# --- Botón para calcular ---
tk.Button(
    ventana,
    text="Calcular Propina",
    font=("Segoe UI", 11, "bold"),
    bg="#4CAF50",
    fg="white",
    relief="raised",
    command=calcular_propina
).pack(pady=15)

# Ejecutar ventana principal
ventana.mainloop()