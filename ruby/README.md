# Crawlora Instagram API client for Ruby (`crawlora-instagram`)

This Ruby gem calls Crawlora's hosted Instagram API at `https://api.crawlora.net/api/v1`. It exposes 5 endpoints covering public profile, post, comment, and Reels data; it does not call or scrape Instagram directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-ruby-pricing)

## Install

```ruby
gem "crawlora-instagram"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/instagram"

client = Crawlora::Instagram::Client.new
result = client.request("instagram-comments", JSON.parse("{\"url\": \"sample\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 5 API operations.

```ruby
client = Crawlora::Instagram::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Instagram API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-instagram/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/instagram/post/comments` | `instagram-comments` | Retrieve paginated Instagram comments |
| `GET` | `/instagram/post/{id}/{post_id}` | `instagram-post` | Retrieve a specific Instagram post by URL shortcode |
| `GET` | `/instagram/profile/{username}` | `instagram-profile` | Retrieve an Instagram user profile by username |
| `GET` | `/instagram/reels/{id}` | `instagram-reels` | Retrieve Instagram Reels for a user |
| `GET` | `/instagram/user/{username}/posts` | `instagram-user-posts` | Retrieve paginated Instagram user posts |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-instagram) for account setup, the API operation reference, and release history.
