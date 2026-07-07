from gemini_client import get_client

client = get_client()

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Reply only with WORKING"
)

print(response.text)