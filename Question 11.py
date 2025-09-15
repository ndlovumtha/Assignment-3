import requests

# The URL of the API endpoint
url = 'https://jsonplaceholder.typicode.com/posts/1'

# Make the GET request
response = requests.get(url)

# Check if the request was successful (status code 200)
if response.status_code == 200:
    data = response.json()
    print("Request successful! Here's the data:")
    print(data)
else:
    print(f"Error: Unable to fetch data. Status code: {response.status_code}")


    