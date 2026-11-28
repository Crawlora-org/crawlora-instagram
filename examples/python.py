import os

from crawlora_instagram import InstagramClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with InstagramClient(api_key=api_key) as client:
    profile = client.profile(username='instagram')
    print('profile', profile)
    post = client.post(id='0', post_id='C0ffee12345')
    print('post', post)
