# @crawlora-org/instagram — Instagram API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Instagram API.
It exposes 5 API endpoints for public profile, post, comment, and Reels data through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-javascript-homepage). It does not run a browser or scrape Instagram locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Instagram or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-javascript-pricing)

## Install

```sh
npm install @crawlora-org/instagram
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { InstagramClient } from "@crawlora-org/instagram";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new InstagramClient({ apiKey });
const result1 = await client.profile({ username: "instagram" });
console.log(result1);
const result2 = await client.post({ id: "0", post_id: "C0ffee12345" });
console.log(result2);
```

The client also exports `Client` as an alias for `InstagramClient`. Operation
methods are available directly in camelCase and through the `instagram`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-instagram/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-instagram/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Instagram API endpoints

This package exposes each route below as a direct method and through the `instagram` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-instagram/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/instagram/post/comments` | `instagram-comments` | Retrieve paginated Instagram comments |
| `GET` | `/instagram/post/{id}/{post_id}` | `instagram-post` | Retrieve a specific Instagram post by URL shortcode |
| `GET` | `/instagram/profile/{username}` | `instagram-profile` | Retrieve an Instagram user profile by username |
| `GET` | `/instagram/reels/{id}` | `instagram-reels` | Retrieve Instagram Reels for a user |
| `GET` | `/instagram/user/{username}/posts` | `instagram-user-posts` | Retrieve paginated Instagram user posts |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
