# Crawlora Instagram Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `5`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| instagram | `instagram.comments` | `instagram-comments` | `GET /instagram/post/comments` | `url` (query String required)<br>`max_id` (query String) | `ApiKeyAuth` | `InstagramCommentsResponse` |  |
| instagram | `instagram.post` | `instagram-post` | `GET /instagram/post/{id}/{post_id}` | `id` (path String required)<br>`post_id` (path String required) | `ApiKeyAuth` | `InstagramPostResponse` |  |
| instagram | `instagram.profile` | `instagram-profile` | `GET /instagram/profile/{username}` | `username` (path String required) | `ApiKeyAuth` | `InstagramProfileResponse` |  |
| instagram | `instagram.reels` | `instagram-reels` | `GET /instagram/reels/{id}` | `id` (path String required)<br>`max_id` (query String) | `ApiKeyAuth` | `InstagramReelsResponse` |  |
| instagram | `instagram.user_posts` | `instagram-user-posts` | `GET /instagram/user/{username}/posts` | `username` (path String required)<br>`max_id` (query String) | `ApiKeyAuth` | `InstagramUserPostsResponse` |  |
