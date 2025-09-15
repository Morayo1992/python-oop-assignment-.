# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"

# Child class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model)  # inherit brand & model from Device
        self.os = os
        self.storage = storage
        self.apps = []  # encapsulated attribute (list of apps)
    
    def install_app(self, app):
        self.apps.append(app)
        print(f"{app} installed on {self.model}")
    
    def show_apps(self):
        return f"Installed apps: {', '.join(self.apps) if self.apps else 'No apps yet'}"
    
    def device_info(self):  # polymorphism: overriding parent method
        return f"{self.brand} {self.model} runs on {self.os} with {self.storage}GB storage."

# Example usage
phone1 = Smartphone("Samsung", "Galaxy S23", "Android", 256)
phone2 = Smartphone("Apple", "iPhone 14", "iOS", 128)

phone1.install_app("WhatsApp")
phone1.install_app("Instagram")

print(phone1.device_info())
print(phone1.show_apps())

print(phone2.device_info())
print(phone2.show_apps())
