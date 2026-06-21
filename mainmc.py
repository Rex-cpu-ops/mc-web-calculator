import json
import os

def load_database():
    filename = 'database.json'
    print("[DEBUG] database.json load karne ki koshish ho rahi hai...")
    if os.path.exists(filename):
        try:
            with open(filename, 'r') as file:
                data = json.load(file)
                print("[DEBUG] database.json kamyabi se load ho gaya!")
                return data
        except Exception as e:
            print(f"[ERROR] database.json padhne mein galti hui: {str(e)}")
            return {}
    print("[WARNING] database.json file mili hi nahi!")
    return {}

def calculate_from_image_path(image_path):
    RECIPES = load_database()
    total_resources = {}
    base_name = os.path.basename(image_path)
    file_title, _ = os.path.splitext(base_name)
    build_name = file_title.replace('_', ' ').strip().lower()
    
    found_build = False
    if build_name in RECIPES:
        found_build = True
        for resource, amount in RECIPES[build_name].items():
            total_resources[resource] = amount
            
    return total_resources, build_name