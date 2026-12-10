import re
PATTERNS = [
    r"what(?:'s| is) the weather(?: like)? in (?P<place>.+?)[?.!]*$",
    r"weather in (?P<place>.+?)[?.!]*$",
    r"tell me the weather in (?P<place>.+?)[?.!]*$",
    r"how hot is it in (?P<place>.+?)[?.!]*$",
    r"temperature in (?P<place>.+?)[?.!]*$",
]
def extract_place(prompt):
    for pattern in PATTERNS:
        match = re.search(pattern, prompt.strip(), flags=re.IGNORECASE)
        if match:
            place = match.group("place").strip(" .?!,")
            return place or None
    return None
