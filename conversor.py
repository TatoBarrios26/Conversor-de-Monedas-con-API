import requests

def convertir(moneda_origen, moneda_destino, monto):
    url = f"https://api.exchangerate.host/convert?from={moneda_origen}&to={moneda_destino}&amount={monto}"
    response = requests.get(url)
    data = response.json()
    if data.get("info"):
        return data["result"]
    else:
        return None

if __name__ == "__main__":
    print("=== Conversor de Monedas ===")
    origen = input("Moneda origen (ej: USD): ").upper()
    destino = input("Moneda destino (ej: EUR): ").upper()
    monto = float(input("Monto: "))
    resultado = convertir(origen, destino, monto)
    if resultado:
        print(f"{monto} {origen} = {resultado:.2f} {destino}")
    else:
        print("Error al obtener el tipo de cambio.")
