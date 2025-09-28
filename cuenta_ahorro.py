from cuenta_bancaria_abs import CuentaBancaria

class CuentaAhorro(CuentaBancaria):
    def __init__(self, nombre_titular, dni_titular, fecha_nacimiento, saldo=0,limite_extraccion = 500, interes = float(0.001)):
        super().__init__(nombre_titular, dni_titular, fecha_nacimiento, saldo)
        self._limite_extraccion = limite_extraccion
        self._interes = interes
        
    def calcular_interes (self):
        return self._saldo + self._interes
            
    def extraer(self,monto):
        if monto <= self.obtener_saldo() and monto <= self._limite_extraccion:
            if monto <= self.obtener_saldo():
                self._saldo -= monto
                print(f"Se ha extraido ${monto} \nSu saldo acutal es de: ${self.obtener_saldo()} + el interes ganado : ${self._interes}\nTotal ${self.calcular_interes()}")
            else:
                print("No posee saldo suficiente para esta operación")
        else:
            if monto > self._limite_extraccion:
                print("Usted no puede extraer ese monto")
            else:
                print("Usted no posee saldo suficiente para realizar la operación")
                
    def depositar(self,monto):
        if monto > 0:
                self._saldo += monto
                print(f"Se ha depositado ${monto} \nsu saldo es de: ${self.obtener_saldo()} + un interes de ${self._interes}.\nTotal : ${self.calcular_interes()}")
        else:
                print("El monto a depositar debeser mayor a 0")
                
    