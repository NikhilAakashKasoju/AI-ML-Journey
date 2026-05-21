class SimplePredictor:
    def __init__(self, multiplier):
        self.multiplier = multiplier

    def predict(self, input_list):
        multiplied_list = []
        for i in input_list:
            multiplied_list.append(i * self.multiplier)

        return multiplied_list
    
obj = SimplePredictor(5)

original_list = [1,2,3,4]
result = obj.predict(original_list)
print(result)