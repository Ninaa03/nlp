def safe_get(data, key, default=None):

    if key in data:

        return data[key]

    return default