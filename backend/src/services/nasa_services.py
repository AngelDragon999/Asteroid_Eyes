def get_asteroids(fetcher, url, params):
    response = fetcher(url, params=params)
    return response.json()