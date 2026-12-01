# Crawlora Instagram API client for Java

The official Java client for Crawlora's hosted Instagram API. It exposes 5 endpoints covering public profile, post, comment, and Reels data. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-instagram</artifactId>
  <version>0.2.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-java-console) to get an API key.

```java
import net.crawlora.instagram.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.comments(Map.ofEntries(Map.entry("url", "sample")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Instagram API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-instagram/blob/main/docs/usage.md) also lists parameters and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/instagram/post/comments` | `instagram-comments` | Retrieve paginated Instagram comments |
| `GET` | `/instagram/post/{id}/{post_id}` | `instagram-post` | Retrieve a specific Instagram post by URL shortcode |
| `GET` | `/instagram/profile/{username}` | `instagram-profile` | Retrieve an Instagram user profile by username |
| `GET` | `/instagram/reels/{id}` | `instagram-reels` | Retrieve Instagram Reels for a user |
| `GET` | `/instagram/user/{username}/posts` | `instagram-user-posts` | Retrieve paginated Instagram user posts |

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-instagram)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=instagram-java-api-docs)
