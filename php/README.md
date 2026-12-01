# Crawlora Instagram API client for PHP (`crawlora/instagram`)

This PHP package calls Crawlora's hosted Instagram API at `https://api.crawlora.net/api/v1`. It exposes 5 endpoints covering public profile, post, comment, and Reels data. It does not call or scrape Instagram directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-php-pricing)

## Install

```sh
composer require crawlora/instagram
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Instagram\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("instagram-comments", ['url' => 'sample']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 5 API operations.

## Supported Instagram API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-instagram/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/instagram/post/comments` | `instagram-comments` | Retrieve paginated Instagram comments |
| `GET` | `/instagram/post/{id}/{post_id}` | `instagram-post` | Retrieve a specific Instagram post by URL shortcode |
| `GET` | `/instagram/profile/{username}` | `instagram-profile` | Retrieve an Instagram user profile by username |
| `GET` | `/instagram/reels/{id}` | `instagram-reels` | Retrieve Instagram Reels for a user |
| `GET` | `/instagram/user/{username}/posts` | `instagram-user-posts` | Retrieve paginated Instagram user posts |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-instagram). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-instagram/blob/main/docs/usage.md).
