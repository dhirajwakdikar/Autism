import requests
print('GET / status:', requests.get('http://127.0.0.1:5000/').status_code)
print('Title snippet:', requests.get('http://127.0.0.1:5000/').text[:200])
