import json
import os

def load_config():
    # Lấy đường dẫn tuyệt đối đến file testsetting.json
    # Logic: Từ folder utils (hiện tại) -> ra folder cha -> vào file json
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    config_path = os.path.join(base_path, "testsetting.json")
    
    with open(config_path, "r") as f:
        config = json.load(f)
    return config