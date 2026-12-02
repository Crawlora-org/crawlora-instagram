from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelInstagramUserPostsResponseDoc = TypedDict('ModelInstagramUserPostsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelInstagramInstagramUserPostsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelInstagramInstagramUserPostsResponse = TypedDict('ModelInstagramInstagramUserPostsResponse', {
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelInstagramInstagramUserPost]],
    'paging_info': NotRequired[ModelInstagramPagingInfo],
    'username': NotRequired[str],
}, total=False)

ModelInstagramPagingInfo = TypedDict('ModelInstagramPagingInfo', {
    'max_id': NotRequired[str],
    'more_available': NotRequired[bool],
}, total=False)

ModelInstagramInstagramUserPost = TypedDict('ModelInstagramInstagramUserPost', {
    'accessibility_caption': NotRequired[str],
    'caption': NotRequired[str],
    'carousel_media_count': NotRequired[int],
    'display_uri': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'media_type': NotRequired[int],
    'product_type': NotRequired[str],
    'shortcode': NotRequired[str],
    'user': NotRequired[ModelInstagramInstagramPostAuthor],
}, total=False)

ModelInstagramInstagramPostAuthor = TypedDict('ModelInstagramInstagramPostAuthor', {
    'id': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelInstagramReelsResponseDoc = TypedDict('ModelInstagramReelsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelInstagramReelResponse],
    'msg': NotRequired[str],
}, total=False)

ModelInstagramReelResponse = TypedDict('ModelInstagramReelResponse', {
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelInstagramItem]],
    'paging_info': NotRequired[ModelInstagramPagingInfo],
}, total=False)

ModelInstagramItem = TypedDict('ModelInstagramItem', {
    'extras': NotRequired[dict[str, Any]],
    'media': NotRequired[ModelInstagramMedia],
}, total=False)

ModelInstagramMedia = TypedDict('ModelInstagramMedia', {
    'caption': NotRequired[ModelInstagramCaption],
    'code': NotRequired[str],
    'comment_count': NotRequired[int],
    'display_uri': NotRequired[str],
    'id': NotRequired[str],
    'image_versions2': NotRequired[ModelInstagramReelImageVersions],
    'like_count': NotRequired[int],
    'media_type': NotRequired[int],
    'play_count': NotRequired[int],
    'taken_at': NotRequired[int],
}, total=False)

ModelInstagramReelImageVersions = TypedDict('ModelInstagramReelImageVersions', {
    'candidates': NotRequired[list[ModelInstagramReelImageCandidate]],
}, total=False)

ModelInstagramReelImageCandidate = TypedDict('ModelInstagramReelImageCandidate', {
    'height': NotRequired[int],
    'url': NotRequired[str],
    'width': NotRequired[int],
}, total=False)

ModelInstagramCaption = TypedDict('ModelInstagramCaption', {
    'text': NotRequired[str],
    'user': NotRequired[ModelInstagramUser],
}, total=False)

ModelInstagramUser = TypedDict('ModelInstagramUser', {
    'full_name': NotRequired[str],
    'id': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelInstagramProfileResponseDoc = TypedDict('ModelInstagramProfileResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelInstagramUserProfile],
    'msg': NotRequired[str],
}, total=False)

ModelInstagramUserProfile = TypedDict('ModelInstagramUserProfile', {
    'bio_links': NotRequired[list[str]],
    'biography': NotRequired[str],
    'category_name': NotRequired[str],
    'external_url': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fbid': NotRequired[str],
    'followers_count': NotRequired[int],
    'following_count': NotRequired[int],
    'full_name': NotRequired[str],
    'id': NotRequired[str],
    'is_private': NotRequired[bool],
    'is_verified': NotRequired[bool],
    'location': NotRequired[ModelInstagramBusinessAddress],
    'posts': NotRequired[list[ModelInstagramPost]],
    'posts_count': NotRequired[int],
    'profile_pic_url': NotRequired[str],
    'related_profiles': NotRequired[list[ModelInstagramRelatedProfile]],
    'username': NotRequired[str],
}, total=False)

ModelInstagramRelatedProfile = TypedDict('ModelInstagramRelatedProfile', {
    'full_name': NotRequired[str],
    'id': NotRequired[str],
    'is_private': NotRequired[bool],
    'is_verified': NotRequired[bool],
    'profile_pic_url': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelInstagramPost = TypedDict('ModelInstagramPost', {
    'caption': NotRequired[str],
    'children': NotRequired[list[ModelInstagramPost]],
    'comment_count': NotRequired[int],
    'height': NotRequired[int],
    'id': NotRequired[str],
    'is_video': NotRequired[bool],
    'like_count': NotRequired[int],
    'media_url': NotRequired[str],
    'product_type': NotRequired[str],
    'shortcode': NotRequired[str],
    'taken_at': NotRequired[str],
    'video_url': NotRequired[str],
    'view_count': NotRequired[int],
    'width': NotRequired[int],
}, total=False)

ModelInstagramBusinessAddress = TypedDict('ModelInstagramBusinessAddress', {
    'city_name': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'street_address': NotRequired[str],
    'zip_code': NotRequired[str],
}, total=False)

ModelInstagramPostResponseDoc = TypedDict('ModelInstagramPostResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelInstagramMediaItem],
    'msg': NotRequired[str],
}, total=False)

ModelInstagramMediaItem = TypedDict('ModelInstagramMediaItem', {
    'accessibility_caption': NotRequired[str],
    'caption': NotRequired[ModelInstagramIgcaption],
    'clips_metadata': NotRequired[ModelInstagramClipsMetadata],
    'code': NotRequired[str],
    'comment_count': NotRequired[int],
    'display_uri': NotRequired[str],
    'embed_context': NotRequired[dict[str, Any]],
    'extras': NotRequired[dict[str, Any]],
    'has_audio': NotRequired[bool],
    'id': NotRequired[str],
    'image_versions2': NotRequired[ModelInstagramImageVersions2],
    'like_count': NotRequired[int],
    'link': NotRequired[str],
    'media_type': NotRequired[int],
    'original_height': NotRequired[int],
    'original_width': NotRequired[int],
    'owner': NotRequired[ModelInstagramIgowner],
    'pk': NotRequired[str],
    'product_type': NotRequired[str],
    'taken_at': NotRequired[int],
    'user': NotRequired[ModelInstagramIguser],
    'video_versions': NotRequired[list[ModelInstagramVideoVersion]],
    'view_count': NotRequired[int],
}, total=False)

ModelInstagramVideoVersion = TypedDict('ModelInstagramVideoVersion', {
    'height': NotRequired[int],
    'type': NotRequired[int],
    'url': NotRequired[str],
    'width': NotRequired[int],
}, total=False)

ModelInstagramIguser = TypedDict('ModelInstagramIguser', {
    'full_name': NotRequired[str],
    'id': NotRequired[str],
    'is_private': NotRequired[bool],
    'is_verified': NotRequired[bool],
    'pk': NotRequired[str],
    'profile_pic_url': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelInstagramIgowner = TypedDict('ModelInstagramIgowner', {
    'id': NotRequired[str],
    'is_private': NotRequired[bool],
    'pk': NotRequired[str],
    'profile_pic_url': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelInstagramImageVersions2 = TypedDict('ModelInstagramImageVersions2', {
    'candidates': NotRequired[list[ModelInstagramImageCandidate]],
}, total=False)

ModelInstagramImageCandidate = TypedDict('ModelInstagramImageCandidate', {
    'height': NotRequired[int],
    'url': NotRequired[str],
    'width': NotRequired[int],
}, total=False)

ModelInstagramClipsMetadata = TypedDict('ModelInstagramClipsMetadata', {
    'audio_type': NotRequired[str],
    'is_shared_to_fb': NotRequired[bool],
    'original_sound_info': NotRequired[ModelInstagramOriginalSoundInfo],
}, total=False)

ModelInstagramOriginalSoundInfo = TypedDict('ModelInstagramOriginalSoundInfo', {
    'audio_asset_id': NotRequired[str],
    'ig_artist': NotRequired[ModelInstagramIgartist],
    'is_explicit': NotRequired[bool],
    'original_audio_title': NotRequired[str],
    'should_mute_audio': NotRequired[bool],
}, total=False)

ModelInstagramIgartist = TypedDict('ModelInstagramIgartist', {
    'id': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelInstagramIgcaption = TypedDict('ModelInstagramIgcaption', {
    'created_at': NotRequired[int],
    'pk': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelInstagramCommentsResponseDoc = TypedDict('ModelInstagramCommentsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelInstagramInstagramCommentsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelInstagramInstagramCommentsResponse = TypedDict('ModelInstagramInstagramCommentsResponse', {
    'comments': NotRequired[list[ModelInstagramInstagramComment]],
    'extras': NotRequired[dict[str, Any]],
    'paging_info': NotRequired[ModelInstagramPagingInfo],
    'shortcode': NotRequired[str],
}, total=False)

ModelInstagramInstagramComment = TypedDict('ModelInstagramInstagramComment', {
    'comment_like_count': NotRequired[int],
    'created_at': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'parent_comment_id': NotRequired[str],
    'reply_count': NotRequired[int],
    'text': NotRequired[str],
    'user': NotRequired[ModelInstagramInstagramCommentUser],
}, total=False)

ModelInstagramInstagramCommentUser = TypedDict('ModelInstagramInstagramCommentUser', {
    'id': NotRequired[str],
    'profile_pic_url': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

InstagramCommentsResponse = ModelInstagramCommentsResponseDoc
InstagramCommentsParams = TypedDict('InstagramCommentsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
    'max_id': NotRequired[str],
}, total=False)

InstagramPostResponse = ModelInstagramPostResponseDoc
InstagramPostParams = TypedDict('InstagramPostParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'post_id': Required[str],
}, total=False)

InstagramProfileResponse = ModelInstagramProfileResponseDoc
InstagramProfileParams = TypedDict('InstagramProfileParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
}, total=False)

InstagramReelsResponse = ModelInstagramReelsResponseDoc
InstagramReelsParams = TypedDict('InstagramReelsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'max_id': NotRequired[str],
}, total=False)

InstagramUserPostsResponse = ModelInstagramUserPostsResponseDoc
InstagramUserPostsParams = TypedDict('InstagramUserPostsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'max_id': NotRequired[str],
}, total=False)

class InstagramGroup:
    @overload
    def comments(self, **params: Unpack[InstagramCommentsStreamParams]) -> BinaryIO: ...
    @overload
    def comments(self, **params: Unpack[InstagramCommentsTextResponseParams]) -> str: ...
    @overload
    def comments(self, **params: Unpack[InstagramCommentsDefaultParams]) -> InstagramCommentsResponse: ...
    @overload
    def post(self, **params: Unpack[InstagramPostStreamParams]) -> BinaryIO: ...
    @overload
    def post(self, **params: Unpack[InstagramPostTextResponseParams]) -> str: ...
    @overload
    def post(self, **params: Unpack[InstagramPostDefaultParams]) -> InstagramPostResponse: ...
    @overload
    def profile(self, **params: Unpack[InstagramProfileStreamParams]) -> BinaryIO: ...
    @overload
    def profile(self, **params: Unpack[InstagramProfileTextResponseParams]) -> str: ...
    @overload
    def profile(self, **params: Unpack[InstagramProfileDefaultParams]) -> InstagramProfileResponse: ...
    @overload
    def reels(self, **params: Unpack[InstagramReelsStreamParams]) -> BinaryIO: ...
    @overload
    def reels(self, **params: Unpack[InstagramReelsTextResponseParams]) -> str: ...
    @overload
    def reels(self, **params: Unpack[InstagramReelsDefaultParams]) -> InstagramReelsResponse: ...
    @overload
    def user_posts(self, **params: Unpack[InstagramUserPostsStreamParams]) -> BinaryIO: ...
    @overload
    def user_posts(self, **params: Unpack[InstagramUserPostsTextResponseParams]) -> str: ...
    @overload
    def user_posts(self, **params: Unpack[InstagramUserPostsDefaultParams]) -> InstagramUserPostsResponse: ...

OperationId = Literal[
    'instagram-comments',
    'instagram-post',
    'instagram-profile',
    'instagram-reels',
    'instagram-user-posts',
]

class CrawloraClient:
    instagram: InstagramGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['instagram-comments'],
        params: InstagramCommentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> InstagramCommentsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['instagram-post'],
        params: InstagramPostParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> InstagramPostResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['instagram-profile'],
        params: InstagramProfileParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> InstagramProfileResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['instagram-reels'],
        params: InstagramReelsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> InstagramReelsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['instagram-user-posts'],
        params: InstagramUserPostsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> InstagramUserPostsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['instagram-comments'],
        params: InstagramCommentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> InstagramCommentsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['instagram-post'],
        params: InstagramPostParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> InstagramPostResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['instagram-profile'],
        params: InstagramProfileParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> InstagramProfileResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['instagram-reels'],
        params: InstagramReelsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> InstagramReelsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['instagram-user-posts'],
        params: InstagramUserPostsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> InstagramUserPostsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class InstagramClient(CrawloraClient):
    def __enter__(self) -> InstagramClient: ...
    @overload
    def comments(self, **params: Unpack[InstagramCommentsStreamParams]) -> BinaryIO: ...
    @overload
    def comments(self, **params: Unpack[InstagramCommentsTextResponseParams]) -> str: ...
    @overload
    def comments(self, **params: Unpack[InstagramCommentsDefaultParams]) -> InstagramCommentsResponse: ...
    @overload
    def post(self, **params: Unpack[InstagramPostStreamParams]) -> BinaryIO: ...
    @overload
    def post(self, **params: Unpack[InstagramPostTextResponseParams]) -> str: ...
    @overload
    def post(self, **params: Unpack[InstagramPostDefaultParams]) -> InstagramPostResponse: ...
    @overload
    def profile(self, **params: Unpack[InstagramProfileStreamParams]) -> BinaryIO: ...
    @overload
    def profile(self, **params: Unpack[InstagramProfileTextResponseParams]) -> str: ...
    @overload
    def profile(self, **params: Unpack[InstagramProfileDefaultParams]) -> InstagramProfileResponse: ...
    @overload
    def reels(self, **params: Unpack[InstagramReelsStreamParams]) -> BinaryIO: ...
    @overload
    def reels(self, **params: Unpack[InstagramReelsTextResponseParams]) -> str: ...
    @overload
    def reels(self, **params: Unpack[InstagramReelsDefaultParams]) -> InstagramReelsResponse: ...
    @overload
    def user_posts(self, **params: Unpack[InstagramUserPostsStreamParams]) -> BinaryIO: ...
    @overload
    def user_posts(self, **params: Unpack[InstagramUserPostsTextResponseParams]) -> str: ...
    @overload
    def user_posts(self, **params: Unpack[InstagramUserPostsDefaultParams]) -> InstagramUserPostsResponse: ...

class AsyncInstagramClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncInstagramClient: ...
    instagram: _AsyncInstagramGroup
    @overload
    async def comments(self, **params: Unpack[InstagramCommentsStreamParams]) -> BinaryIO: ...
    @overload
    async def comments(self, **params: Unpack[InstagramCommentsTextResponseParams]) -> str: ...
    @overload
    async def comments(self, **params: Unpack[InstagramCommentsDefaultParams]) -> InstagramCommentsResponse: ...
    @overload
    async def post(self, **params: Unpack[InstagramPostStreamParams]) -> BinaryIO: ...
    @overload
    async def post(self, **params: Unpack[InstagramPostTextResponseParams]) -> str: ...
    @overload
    async def post(self, **params: Unpack[InstagramPostDefaultParams]) -> InstagramPostResponse: ...
    @overload
    async def profile(self, **params: Unpack[InstagramProfileStreamParams]) -> BinaryIO: ...
    @overload
    async def profile(self, **params: Unpack[InstagramProfileTextResponseParams]) -> str: ...
    @overload
    async def profile(self, **params: Unpack[InstagramProfileDefaultParams]) -> InstagramProfileResponse: ...
    @overload
    async def reels(self, **params: Unpack[InstagramReelsStreamParams]) -> BinaryIO: ...
    @overload
    async def reels(self, **params: Unpack[InstagramReelsTextResponseParams]) -> str: ...
    @overload
    async def reels(self, **params: Unpack[InstagramReelsDefaultParams]) -> InstagramReelsResponse: ...
    @overload
    async def user_posts(self, **params: Unpack[InstagramUserPostsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_posts(self, **params: Unpack[InstagramUserPostsTextResponseParams]) -> str: ...
    @overload
    async def user_posts(self, **params: Unpack[InstagramUserPostsDefaultParams]) -> InstagramUserPostsResponse: ...

class _AsyncInstagramGroup:
    @overload
    async def comments(self, **params: Unpack[InstagramCommentsStreamParams]) -> BinaryIO: ...
    @overload
    async def comments(self, **params: Unpack[InstagramCommentsTextResponseParams]) -> str: ...
    @overload
    async def comments(self, **params: Unpack[InstagramCommentsDefaultParams]) -> InstagramCommentsResponse: ...
    @overload
    async def post(self, **params: Unpack[InstagramPostStreamParams]) -> BinaryIO: ...
    @overload
    async def post(self, **params: Unpack[InstagramPostTextResponseParams]) -> str: ...
    @overload
    async def post(self, **params: Unpack[InstagramPostDefaultParams]) -> InstagramPostResponse: ...
    @overload
    async def profile(self, **params: Unpack[InstagramProfileStreamParams]) -> BinaryIO: ...
    @overload
    async def profile(self, **params: Unpack[InstagramProfileTextResponseParams]) -> str: ...
    @overload
    async def profile(self, **params: Unpack[InstagramProfileDefaultParams]) -> InstagramProfileResponse: ...
    @overload
    async def reels(self, **params: Unpack[InstagramReelsStreamParams]) -> BinaryIO: ...
    @overload
    async def reels(self, **params: Unpack[InstagramReelsTextResponseParams]) -> str: ...
    @overload
    async def reels(self, **params: Unpack[InstagramReelsDefaultParams]) -> InstagramReelsResponse: ...
    @overload
    async def user_posts(self, **params: Unpack[InstagramUserPostsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_posts(self, **params: Unpack[InstagramUserPostsTextResponseParams]) -> str: ...
    @overload
    async def user_posts(self, **params: Unpack[InstagramUserPostsDefaultParams]) -> InstagramUserPostsResponse: ...

InstagramCommentsDefaultParams = TypedDict('InstagramCommentsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
    'max_id': NotRequired[str],
}, total=False)

InstagramCommentsTextResponseParams = TypedDict('InstagramCommentsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
    'max_id': NotRequired[str],
}, total=False)

InstagramCommentsStreamParams = TypedDict('InstagramCommentsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
    'max_id': NotRequired[str],
}, total=False)

InstagramPostDefaultParams = TypedDict('InstagramPostDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'post_id': Required[str],
}, total=False)

InstagramPostTextResponseParams = TypedDict('InstagramPostTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'post_id': Required[str],
}, total=False)

InstagramPostStreamParams = TypedDict('InstagramPostStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'post_id': Required[str],
}, total=False)

InstagramProfileDefaultParams = TypedDict('InstagramProfileDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
}, total=False)

InstagramProfileTextResponseParams = TypedDict('InstagramProfileTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
}, total=False)

InstagramProfileStreamParams = TypedDict('InstagramProfileStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
}, total=False)

InstagramReelsDefaultParams = TypedDict('InstagramReelsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'max_id': NotRequired[str],
}, total=False)

InstagramReelsTextResponseParams = TypedDict('InstagramReelsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'max_id': NotRequired[str],
}, total=False)

InstagramReelsStreamParams = TypedDict('InstagramReelsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'max_id': NotRequired[str],
}, total=False)

InstagramUserPostsDefaultParams = TypedDict('InstagramUserPostsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'max_id': NotRequired[str],
}, total=False)

InstagramUserPostsTextResponseParams = TypedDict('InstagramUserPostsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'max_id': NotRequired[str],
}, total=False)

InstagramUserPostsStreamParams = TypedDict('InstagramUserPostsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'max_id': NotRequired[str],
}, total=False)
