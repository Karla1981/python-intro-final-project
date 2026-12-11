import os
import requests

# os.environ.get() reads the RESTCOUNTRIES_API_KEY and stores it in API_KEY
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")
# API_URL
API_URL = "https://api.restcountries.com/countries/v5"

# Fetch data function
def fetch_data():
    # The API expects your key in an Authorization header, without it the req comes back with a 401 status code and no data
    headers = {"Authorization": f"Bearer {API_KEY}"}
    records = []
    offset = 0
    more = True

    #Fetch data from the API. Returns the raw JSON response, or an empty list on failure.
    try:
        while more:
            params = {
                "response_fields": "names.common,capitals,region,population,area",
                "limit": 100,
                "offset": offset,
            }
            response = requests.get(API_URL, headers=headers, params=params) #response = requests.get(API_URL)
            response.raise_for_status() # check that the request did not fail w/an erro code like 404
            page = response.json()["data"]# reads the json text from response and convert it into dics/lists
            records.extend(page["objects"])
            more = page["meta"]["more"]
            offset += 100
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []
    
    return records
# Process data function
def process_data(data):
    # data is a list or a nested dict 
    records = data if isinstance(data, list) else data.get("data", {}).get("objects", [])
    result = []

    for record in records:
        capitals = record.get("capitals") or []
        names = record.get("names") or {}
        area = record.get("area") or {}

        result.append({
            "name": names.get("common", "Unknown"),
            "capital": capitals[0].get("name", "N/A") if capitals else "N/A",
            "region": record.get("region", "Unknown"),
            "area": area.get("kilometers", 0),
        })
    return result


# Display result function
def display_results(results, query):
    # Print results to the terminal in a readable format.
    results = [r for r in results if r.get("region", "").lower() == query]
    if not results:
        print(f"No results found for {query}.")#{query}
        return
    print(f"\n{len(results)} result(s) found:")
    print("-" * 30)

    for r in results:# name capital region area
        print(f" Country:    {r['name']}")
        print(f" Capital:    {r.get('capital', 'N/A')}")
        print(f" Region:     {r.get('region', 'Unknown')}")
        print(f" Area:       {r.get('area') or 0:,}")
        print("-" * 30)

# Main function - display evething here
def main():
    # Phase 1: fetch and process
    data = fetch_data()
    if not data:
        print("No data returned.")
        return
    # process_data()
    records = process_data(data)[:20]# Gets only 5 countries [:5]

    # Phase 2: Interact
    query = input("Enter a region to filter by: ").strip()
    if not query:
        print("Please enter a value.")
        return
    
    # Handles cases where an input is upper case or all upper case, changes them to lower case and stores them in 'results' 
    results = [r for r in records if r.get("region", "").lower() == query.lower()]

    #print display_results()
    display_results(results, query)
    
if __name__ == "__main__":
    main()