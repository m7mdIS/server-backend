import json
from pyfingerprint.pyfingerprint import PyFingerprint

# File to store fingerprint ID -> name mapping
STORAGE_FILE = 'fingerprints.json'

def load_storage():
    try:
        with open(STORAGE_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_storage(storage):
    with open(STORAGE_FILE, 'w') as f:
        json.dump(storage, f, indent=4)

def init_sensor():
    try:
        # Adjust the port and baud rate to your adapter
        f = PyFingerprint('/dev/tty.usbserial-10', 57600, 0xFFFFFFFF, 0x00000000)
        if not f.verifyPassword():
            raise ValueError('Sensor password is incorrect!')
        return f
    except Exception as e:
        print("❌ Could not initialize sensor:", e)
        return None

def enroll_fingerprint(sensor, name):
    try:
        print(f'Place finger to enroll for {name}...')
        while not sensor.readImage():
            pass

        sensor.convertImage(0x01)

        if sensor.searchTemplate()[0] >= 0:
            print("❌ Fingerprint already enrolled!")
            return

        sensor.createTemplate()
        position = sensor.storeTemplate()
        print(f'✅ Fingerprint enrolled at ID {position}')

        # Save to storage
        storage = load_storage()
        storage[str(position)] = name
        save_storage(storage)

    except Exception as e:
        print("❌ Enrollment failed:", e)

def identify_fingerprint(sensor):
    try:
        print("Place finger to identify...")
        while not sensor.readImage():
            pass

        sensor.convertImage(0x01)
        result = sensor.searchTemplate()
        position = result[0]

        if position == -1:
            print("❌ No match found!")
            return None

        storage = load_storage()
        name = storage.get(str(position), "Unknown")
        print(f'✅ Fingerprint matched! ID: {position}, Name: {name}')
        return position, name

    except Exception as e:
        print("❌ Identification failed:", e)
        return None

def main():
    sensor = init_sensor()
    if not sensor:
        return

    while True:
        print("\n--- Fingerprint System ---")
        print("1. Enroll a fingerprint")
        print("2. Identify a fingerprint")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            name = input("Enter the name or ID for this fingerprint: ")
            enroll_fingerprint(sensor, name)
        elif choice == '2':
            identify_fingerprint(sensor)
        elif choice == '3':
            print("Exiting...")
            break
        else:
            print("❌ Invalid choice!")

if __name__ == '__main__':
    main()
