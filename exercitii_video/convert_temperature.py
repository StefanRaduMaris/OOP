

class ConvertTemperature():
    
    def __init__(self,grade,unit):
        self.grade = grade
        self.unit = unit
    
    def convertToCelsius(self):
        if self.unit == 'K':
            temperature_In_Celsius = self.grade - 273.15
        elif self.unit == 'F':
            temperature_In_Celsius = (self.grade - 32) * 5/9
        print(f'Temperature in Celsiu = {temperature_In_Celsius}')
        return temperature_In_Celsius
    
    def convertToFahrenheit(self):
        if self.unit == 'C':
            temperature_in_Fahrenheit = (self.grade *9/5) +32 
        elif self.unit == 'K':
            temperature_in_Fahrenheit = (self.grade - 273.15) * 9/5 +32
        print(f'Temperature in Fahrenheit = {temperature_in_Fahrenheit}')
        return temperature_in_Fahrenheit
    
    def convertToKelvin(self):
        if self.unit == 'C':
            temperature_in_Kelvin = self.grade + 273.15 
        elif self.unit == 'F':
            temperature_in_Kelvin = (self.grade +459.67)*5/9
        print(f'Temperature in Kelvin = {temperature_in_Kelvin}')
        return temperature_in_Kelvin
    
    def temperatureDiff(self,temperature):
        if self.unit == 'C':
            t = temperature.convertToCelsius()
            diff = self.grade - t
        elif self.unit == 'F': 
            t = temperature.convertToFahrenheit()
            diff = self.grade -t
        elif self.unit == 'K': 
            t = temperature.convertToKelvin()
            diff = self.grade -t    
        print(diff)

    def isFrezening(self):
        if self.unit == 'C' and self.grade < 0 :
            print('Inghet')
        elif self.unit == 'F' and self.grade < 32 :
            print('Inghet')
        elif self.unit == 'K' and self.grade < 273.15:
            print('Inghet')
    
    def isBoiling(self):
        if self.unit == 'C' and self.grade > 100:
            print('Boiling')
        elif self.unit == 'F' and self.grade > 132 :
            print('Boiling')
        elif self.unit == 'K' and self.grade > 373.15:
            print('Boiling')


t1 = ConvertTemperature(-345,'K')
t2 = ConvertTemperature(514,'F')
t3 = ConvertTemperature(123,'C')

t1.convertToCelsius()
t1.convertToFahrenheit()
t2.convertToCelsius()
t2.convertToKelvin()
t3.convertToFahrenheit()
t3.convertToKelvin()

t1.temperatureDiff(t2)
t1.temperatureDiff(t3)
t2.temperatureDiff(t1)
t2.temperatureDiff(t3)
t3.temperatureDiff(t1)
t3.temperatureDiff(t2)

t1.isFrezening()
t1.isBoiling()
t2.isFrezening()
t2.isBoiling()
t3.isFrezening()
t3.isBoiling()