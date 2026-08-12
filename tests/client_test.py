from app import app, init_db

init_db()

with app.test_client() as client:
    # Register
    reg = client.post('/register', data={
        'full_name': 'TC User',
        'username': 'tcuser',
        'email': 'tcuser@example.com',
        'phone': '123',
        'gender': 'Other',
        'dob': '1990-01-01',
        'city': 'TestCity',
        'password': 'pass123',
        'confirm_password': 'pass123'
    }, follow_redirects=True)
    print('Register status:', reg.status_code)

    # Login
    # login route expects an 'email' field
    login = client.post('/login', data={
        'email': 'tcuser@example.com',
        'password': 'pass123'
    }, follow_redirects=True)
    print('Login status:', login.status_code)

    # Submit screening
    form_data = {
        'patient_name': 'PT',
        'age': '30',
        'gender': 'Other',
        'ethnicity': 'Other',
        'country_of_res': 'United States',
        'relation': 'Parent',
        'jaundice': 'no',
        'autism': 'no',
        'used_app_before': 'no',
        'screening_date': ''
    }
    for i in range(1, 11):
        form_data[f'A{i}_Score'] = '0'

    submit = client.post('/questionnaire-predict', data=form_data, follow_redirects=True)
    print('Submit status:', submit.status_code)
    print('Result page snippet:', submit.data.decode('utf-8')[:300])
