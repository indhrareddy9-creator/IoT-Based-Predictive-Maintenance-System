
import json

def validate_data(payload):
    required = ["vibration","temperature","pressure","flow"]
    return all(k in payload for k in required)
