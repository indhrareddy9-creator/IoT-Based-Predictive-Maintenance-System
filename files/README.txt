
IoT Predictive Maintenance - Execution Steps

1. Install dependencies:
   pip install -r requirements.txt

2. Run server:
   python app.py

3. Test API:
   curl -X POST http://localhost:5000/predict \
        -H "Content-Type: application/json" \
        -d "{\"vibration\":1.2,\"temperature\":50,\"pressure\":3.1,\"flow\":10}"

4. Response:
   {"failure_probability": 0.72}
