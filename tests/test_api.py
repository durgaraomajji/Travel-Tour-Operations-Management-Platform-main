def test_health(client):
    r=client.get('/health');assert r.status_code==200

def test_register_login(client):
    email='testcustomer@example.com'
    r=client.post('/api/v1/auth/register',json={'name':'Test Customer','email':email,'password':'StrongPass@123','role':'Customer'})
    assert r.status_code in (200,409)
    r=client.post('/api/v1/auth/login',data={'username':email,'password':'StrongPass@123'})
    assert r.status_code==200
    assert 'access_token' in r.json()
