def get_apod(fetcher, url, params):
    response = fetcher(url, params=params)
    return response.json()