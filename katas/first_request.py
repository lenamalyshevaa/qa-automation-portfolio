import requests

response = requests.get("https://jsonplaceholder.typicode.com/users/1")

# dict_keys(['id', 'name', 'username', 'email', 'address', 'phone', 'website', 'company'])

if response.status_code == 200:
    data = response.json()
    print(f"Пользователь {data['name']}, email: {data['email']}, город: {data['address']['city']}.")
else: 
    print("Сервер ответил с ошибкой")


