import requests
import json

def fetch_data():
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/posts")
        response.raise_for_status()  # handle errors
        data = response.json()
        return data
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return []

def search_data(data, keyword):
    return [item for item in data if keyword.lower() in item['title'].lower()]

def main():
    data = fetch_data()
    if not data:
        return

    keyword = input("Enter search term: ")
    results = search_data(data, keyword)

    print(f"\nResults for '{keyword}':\n")
    for item in results:
        print(f"ID: {item['id']} | Title: {item['title']}")

if __name__ == "__main__":
    main()
