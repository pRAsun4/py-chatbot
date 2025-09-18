
# In-memory store (domain → custom data)
website_data = {}

def set_custom_data(domain: str, data: str):
    website_data[domain] = data

def get_custom_data(domain: str) -> str:
    return website_data.get(domain, "")
