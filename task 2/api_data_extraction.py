
import requests
import csv
import json

# API URL
url = "https://jsonplaceholder.typicode.com/posts"

try:
    # Send GET request
    response = requests.get(url, timeout=30)

    # Check API response
    if response.status_code == 200:

        print("API request successful!")
        print("Status Code:", response.status_code)

        # Convert JSON response into Python data
        data = response.json()

        # Display first 5 records
        print("\nFirst 5 records:")
        print(json.dumps(data[:5], indent=4))

        # Convert JSON data into CSV
        with open("api_data.csv", "w", newline="", encoding="utf-8") as file:

            columns = ["userId", "id", "title", "body"]

            writer = csv.DictWriter(file, fieldnames=columns)

            writer.writeheader()
            writer.writerows(data)

        print("\nTotal records:", len(data))
        print("CSV file created successfully!")
        print("File name: api_data.csv")

    else:
        print("API request failed!")
        print("Status Code:", response.status_code)

except requests.exceptions.RequestException as error:
    print("Network or API error:", error)
