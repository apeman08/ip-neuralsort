from random import randint, uniform

class Data:
    def __init__(self, size):
        self.size = size

    def generate_data(self):
        training_data = []


        for i in range(self.size):
            
            input_list = []
            for i in range(2):    
                a = randint(0, 1000)
                if a > 500:
                    input_list.append(1)
                else:
                    input_list.append(0)
            
            
            inputs = input_list
            ergebnis = inputs[0] & inputs[1]
            constructor = {"input": inputs, "expected": ergebnis}
            training_data.append(constructor)

        oo = 0
        zz = 0
        oz = 0
        zo = 0

        for i in training_data:

            for value in i.values():
                if isinstance(value, list):
                    if value == [0,0]:
                        zz += 1
                    elif value == [0,1]:
                        zo += 1
                    elif value == [1,0]:
                        oz += 1
                    elif value == [1,1]:
                        oo += 1

        #print(f"[0, 0]: {zz}; [0, 1]: {zo}; [1, 0]: {oz}; [1, 1]: {oo}")
        return training_data

class Neuron:
    def __init__(self):
        self.bias = uniform(-1.0, 1.0)
        self.weights = [uniform(-1.0, 1.0), uniform(-1.0, 1.0)]
        self.gesamt_richtig = 0
        self.times_ran = 0
    
    def rohwert(self, a: int, b: int):
        wert = (a * self.weights[0]) + (b * self.weights[1]) + self.bias
        return wert
    
    def aktivierung(self, rohwert: float):
        if rohwert > 0:
            return 1
        else:
            return 0
        
    def error_calc(self, expected, output):
        error = expected - output
        return error
    
    def and_logic(self, a: int, b: int, expected: int):
        
        rohwert = self.rohwert(a, b)
        output = self.aktivierung(rohwert)
        error = self.error_calc(expected, output)
        
        #print(f"Expected: {expected}, Output: {output}, Weights: {self.weights}, Bias: {self.bias}")
        if expected == output:
            self.gesamt_richtig = self.gesamt_richtig + 1
        
        self.weights[0] += 0.1 * error * a
        self.weights[1] += 0.1 * error * b
        self.bias += 0.1 * error
        self.times_ran = self.times_ran + 1
    
    def get_percentage(self):
        p = self.gesamt_richtig / self.times_ran * 100
        self.gesamt_richtig = 0
        self.times_ran = 0
        return p

    def predict(self, a: int, b: int):
        rohwert = self.rohwert(a, b)
        output = self.aktivierung(rohwert)
        return output