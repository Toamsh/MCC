# Device Controller Logic

class DeviceController:
    def __init__(self):
        pass  # Initialize devices here

    def turn_on(self, device_id):
        print(f"Turning on device {device_id}")  # Logic to turn on the device

    def turn_off(self, device_id):
        print(f"Turning off device {device_id}")  # Logic to turn off the device

    def set_state(self, device_id, state):
        if state == 'on':
            self.turn_on(device_id)
        elif state == 'off':
            self.turn_off(device_id)
        else:
            print(f"Unknown state: {state}")