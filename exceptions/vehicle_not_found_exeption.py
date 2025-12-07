class VehicleNotFoundException(Exception):
    def __init__(self):
        return super().__init__("Vehicle not found")
    