# Crawlora Instagram JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `5`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| instagram | `instagram.comments` | `instagram-comments` | `GET /instagram/post/comments` | `url` (query string required)<br>`max_id` (query string) | `ApiKeyAuth` | `InstagramCommentsResponse` |  |
| instagram | `instagram.post` | `instagram-post` | `GET /instagram/post/{id}/{post_id}` | `id` (path string required)<br>`post_id` (path string required) | `ApiKeyAuth` | `InstagramPostResponse` |  |
| instagram | `instagram.profile` | `instagram-profile` | `GET /instagram/profile/{username}` | `username` (path string required) | `ApiKeyAuth` | `InstagramProfileResponse` |  |
| instagram | `instagram.reels` | `instagram-reels` | `GET /instagram/reels/{id}` | `id` (path string required)<br>`max_id` (query string) | `ApiKeyAuth` | `InstagramReelsResponse` |  |
| instagram | `instagram.userPosts` | `instagram-user-posts` | `GET /instagram/user/{username}/posts` | `username` (path string required)<br>`max_id` (query string) | `ApiKeyAuth` | `InstagramUserPostsResponse` |  |
