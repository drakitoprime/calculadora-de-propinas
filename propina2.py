def calcular_propina(total_cuenta, porcentaje_propina):
    """Calcula el valor de la propina y el total a pagar"""
    propina = total_cuenta * (porcentaje_propina / 100)
    total_pagar = total_cuenta + propina
    return propina, total_pagar


def main():
    print("====================================")
    print("💰 Calculadora de Propinas 💰")
    print("====================================")

    try:
        total_cuenta = float(input("Ingresa el total de la cuenta ($):500 "))
        porcentaje_propina = float(input("Ingresa el porcentaje de propina (%):30 "))

        propina, total_pagar = calcular_propina(total_cuenta, porcentaje_propina)

        print("\n========== RESULTADOS ==========")
        print(f"Cuenta original: ${total_cuenta:,.2f}")
        print(f"Propina ({porcentaje_propina}%): ${propina:,.2f}")
        print(f"Total a pagar: ${total_pagar:,.2f}")
        print("================================")

    except ValueError:
        print("⚠️ Por favor, ingresa solo números válidos.")

if __name__ == "__main__":
    main()