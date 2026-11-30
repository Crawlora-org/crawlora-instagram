# Instagram API endpoint reference and client usage

This reference lists all 5 public Instagram API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/instagram`, `crawlora-instagram`, and `crawlora-instagram` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Instagram locally; Crawlora is independent from and not endorsed by Instagram or its owners.

The package tracks the public API contract revision `sha256:ad69c904a7825f8e69e3ec981e59bc868db99a105e7b8d70b33b7e19870a9f18` bundled with release `0.2.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `instagram`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `comments` | `comments` | `instagram.comments` | `GET /instagram/post/comments` | `url` (query, required), `max_id` (query, optional) | Retrieve paginated Instagram comments |
| `post` | `post` | `instagram.post` | `GET /instagram/post/{id}/{post_id}` | `id` (path, required), `post_id` (path, required) | Retrieve a specific Instagram post by URL shortcode |
| `profile` | `profile` | `instagram.profile` | `GET /instagram/profile/{username}` | `username` (path, required) | Retrieve an Instagram user profile by username |
| `reels` | `reels` | `instagram.reels` | `GET /instagram/reels/{id}` | `id` (path, required), `max_id` (query, optional) | Retrieve Instagram Reels for a user |
| `userPosts` | `user_posts` | `instagram.user_posts` | `GET /instagram/user/{username}/posts` | `username` (path, required), `max_id` (query, optional) | Retrieve paginated Instagram user posts |

## Client forms

- JavaScript: import `InstagramClient` (also exported as `Client`) from `@crawlora-org/instagram`; use `new InstagramClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `InstagramClient` (also exported as `Client`) from `crawlora_instagram`; use `with InstagramClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncInstagramClient`, used with `async with` and `await`.
- Rust: add `crawlora-instagram` with Cargo; import `Client` and the generated operation parameter struct, then call `client.instagram.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-instagram/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
