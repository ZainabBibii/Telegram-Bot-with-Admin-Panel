import json

def save_data(data):
    try:
        with open("/tmp/data.json", "w") as f:
            json.dump(data, f, indent=4)

        # Read back to confirm
        with open("/tmp/data.json", "r") as f:
            new_data = json.load(f)

        print("✅ Data saved successfully:", new_data)
    except Exception as e:
        print(f"❌ Error saving data: {e}")
