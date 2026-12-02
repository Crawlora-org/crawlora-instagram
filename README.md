# Instagram clients for Crawlora

Official Crawlora client packages for the hosted Instagram API. Access 5 API endpoints covering public profile, post, comment, and Reels data from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Instagram locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Instagram or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/instagram`](javascript/README.md)
- Python: [`crawlora-instagram`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-instagram`](go.mod)
- Ruby: [`crawlora-instagram`](ruby/README.md)
- Java: [`net.crawlora:crawlora-instagram:0.3.0`](java/README.md)
- PHP: [`crawlora/instagram`](php/README.md)
- Rust: [`crawlora-instagram`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 5 selected public Instagram API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/instagram/post/comments` | `instagram-comments` | Retrieve paginated Instagram comments |
| `GET` | `/instagram/post/{id}/{post_id}` | `instagram-post` | Retrieve a specific Instagram post by URL shortcode |
| `GET` | `/instagram/profile/{username}` | `instagram-profile` | Retrieve an Instagram user profile by username |
| `GET` | `/instagram/reels/{id}` | `instagram-reels` | Retrieve Instagram Reels for a user |
| `GET` | `/instagram/user/{username}/posts` | `instagram-user-posts` | Retrieve paginated Instagram user posts |

## License

MIT. See [LICENSE](LICENSE).
