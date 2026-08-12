import requests
from bs4 import BeautifulSoup

BASE = 'http://127.0.0.1:5000'

s = requests.Session()

# Register a test user (ignore if already exists)
reg_data = {
    'full_name': 'Test User',
    'username': 'testuser',
    'email': 'testuser@example.com',
    'phone': '0000000000',
    'gender': 'Other',
    'dob': '1990-01-01',
    'city': 'Testville',
    'password': 'password123',
    'confirm_password': 'password123'
}

r = s.post(BASE + '/register', data=reg_data)
print('Register status:', r.status_code)

# Login
login_data = {
    'username': 'testuser',
    'password': 'password123',
}

r = s.post(BASE + '/login', data=login_data)
print('Login status:', r.status_code)

# Prepare screening form data
form_data = {
    'patient_name': 'Sample Patient',
    'age': '25',
    'gender': 'Other',
    'ethnicity': 'Other',
    'country_of_res': 'United States',
    'relation': 'Parent',
    'jaundice': 'no',
    'autism': 'no',
    'used_app_before': 'no',
    'screening_date': '',
}

# AQ answers A1..A10 values as '1' or '0'
for i in range(1, 11):
    form_data[f'A{i}_Score'] = '0'

r = s.post(BASE + '/questionnaire-predict', data=form_data)
print('Submit status:', r.status_code)
print('Redirected to:', r.url)

# If redirected to result, fetch and print a summary
if '/result' in r.url or r.history:
    rr = s.get(r.url)
    print('Result page status:', rr.status_code)
    print(rr.text[:400])
else:
    print('Form may have failed; check response length:', len(r.text))
