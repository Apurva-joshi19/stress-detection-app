import requests

# Test cases
tests = [
    [1,1,1,1,1,1,1,1,5,1],  # Low stress
    [5,5,5,5,5,5,5,5,1,5],  # High stress  
    [3,3,3,3,3,3,3,3,3,3]   # Moderate
]

print("🧪 TESTING YOUR REAL MODEL")
print("="*50)

for i, features in enumerate(tests, 1):
    response = requests.post("http://127.0.0.1:8000/predict", 
                           json={"features": features})
    result = response.json()
    print(f"{i}. {features} → {result}")

print("\n✅ TESTS COMPLETE!")
