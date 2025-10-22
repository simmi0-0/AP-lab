class Appliance:
    def __init__(self, model: str):
        self.model = model
        self.is_on = False
        print(f"Appliance {self.model} initialized.")

    def turn_on(self) -> str:
        self.is_on = True
        return f"Appliance {self.model} is now powered on."

    def status(self) -> str:
        return f"{self.model} Status: {'ON' if self.is_on else 'OFF'}"


class WashingMachine(Appliance):
    def __init__(self, model: str, capacity: int):
        super().__init__(model)
        self.capacity = capacity
        self.cycle = "Quick Wash" 

    def turn_on(self) -> str:
        base_msg = super().turn_on()
        
        return f"{base_msg} -> Setting cycle to **{self.cycle}** for {self.capacity}kg load."


class Microwave(Appliance):
    def __init__(self, model: str, power_level: str):
        super().__init__(model)
        self.power_level = power_level
        self.door_closed = True 

    def turn_on(self) -> str:
        if not self.door_closed:
            return f"Error: {self.model} cannot start. Door is open!"
            
        base_msg = super().turn_on()
        
        return f"{base_msg} -> Ready to cook at **{self.power_level}** power."


class Refrigerator(Appliance):
    def __init__(self, model: str, temp_celsius: int):
        super().__init__(model)
        self.temp_celsius = temp_celsius

    def turn_on(self) -> str:
        self.is_on = True
        
        return f"Refrigerator {self.model} powered on. Compressor engaging to maintain **{self.temp_celsius}°C**."