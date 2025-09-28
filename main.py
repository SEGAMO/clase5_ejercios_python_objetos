from cuenta_ahorro import CuentaAhorro

cuenta1 =CuentaAhorro("Sergio","25.433.284","1986/19/07")
print(f"Bienvenido {cuenta1._nombre_titular}")
print(f"Su saldo inicial es : ${cuenta1.obtener_saldo()}")
cuenta1.depositar(100)
cuenta1.extraer(5.75)
