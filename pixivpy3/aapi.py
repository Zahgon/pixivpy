# To keep code compatibility with previous versions:
# ruff: noqa: A002: Function argument `filter` is shadowing a Python builtin
# To keep code compatibility with previous versions:
# ruff: noqa: ARG002: Unused method argument: `req_auth`

from __future__ import annotations

import datetime as dt
import re
import urllib.parse as up
from typing import Any, Literal, Union

try:
    # Python>=3.10
    from typing import TypeAlias
except ImportError:
    from typing_extensions import TypeAlias

from requests.structures import CaseInsensitiveDict

from . import models
from .api import BasePixivAPI
from .models import ModelT
from .utils import ParamDict, ParsedJson, PixivError, Response

# from typeguard import typechecked
_FILTER: TypeAlias = Literal["for_ios", ""]
_TYPE: TypeAlias = Literal["illust", "manga", ""]
_RESTRICT: TypeAlias = Literal["public", "private", ""]
_CONTENT_TYPE: TypeAlias = Literal["illust", "manga", ""]
_MODE: TypeAlias = Literal[
    "day",
    "week",
    "month",
    "day_male",
    "day_female",
    "week_original",
    "week_rookie",
    "day_manga",
    "day_r18",
    "day_male_r18",
    "day_female_r18",
    "week_r18",
    "week_r18g",
    "",
]
_SEARCH_TARGET: TypeAlias = Literal[
    "partial_match_for_tags", "exact_match_for_tags", "title_and_caption", "keyword", ""
]
_SORT: TypeAlias = Literal["date_desc", "date_asc", "popular_desc", ""]
_DURATION: TypeAlias = Literal[
    "within_last_day", "within_last_week", "within_last_month", "", None
]
_BOOL: TypeAlias = Literal["true", "false"]

DateOrStr = Union[dt.date, str]


# App-API (6.x - app-api.pixiv.net)
# noinspection PyShadowingBuiltins
# @typechecked
class AppPixivAPI(BasePixivAPI):
    def __init__(self, **requests_kwargs: Any) -> None:
        """Initialize requests kwargs if need be"""
        super().__init__(**requests_kwargs)

    # noinspection HttpUrlsUsage
    def set_api_proxy(self, proxy_hosts: str = "http://app-api.pixivlite.com") -> None:
        """Set proxy hosts: eg pixivlite.com"""
        pass

    # Check auth and set BearerToken to headers
    def no_auth_requests_call(
        self,
        method: str,
        url: str,
        headers: ParamDict = None,
        params: ParamDict = None,
        data: ParamDict = None,
        req_auth: bool = True,
    ) -> Response:
        pass

    def parse_result(self, res: Response) -> ParsedJson:
        pass

    def _load_result(self, res: Response, model: type[ModelT], /) -> ModelT:
        pass

    @classmethod
    def _load_model(cls, data: ParsedJson, model: type[ModelT], /) -> ModelT:
        pass

    @classmethod
    def format_bool(cls, bool_value: bool | str | None) -> _BOOL:
        pass

    @classmethod
    def _format_date(cls, date: DateOrStr) -> str:
        pass

    # 返回翻页用参数
    @classmethod
    def parse_qs(cls, next_url: str | None) -> dict[str, Any] | None:
        pass

    # 用户详情
    def user_detail(
        self,
        user_id: int | str,
        filter: _FILTER = "for_ios",
        req_auth: bool = True,
    ) -> models.UserInfoDetailed:
        pass

    # 用户作品列表
    ## type: [illust, manga]
    def user_illusts(
        self,
        user_id: int | str,
        type: _TYPE = "illust",
        filter: _FILTER = "for_ios",
        offset: int | str | None = None,
        req_auth: bool = True,
    ) -> models.UserIllustrations:
        pass

    # 用户收藏作品列表
    # tag: 从 user_bookmark_tags_illust 获取的收藏标签
    def user_bookmarks_illust(
        self,
        user_id: int | str,
        restrict: _RESTRICT = "public",
        filter: _FILTER = "for_ios",
        max_bookmark_id: int | str | None = None,
        tag: str | None = None,
        req_auth: bool = True,
    ) -> models.UserBookmarksIllustrations:
        pass

    # 用户收藏小说列表
    def user_bookmarks_novel(
        self,
        user_id: int | str,
        restrict: _RESTRICT = "public",
        filter: _FILTER = "for_ios",
        max_bookmark_id: int | str | None = None,
        tag: str | None = None,
        req_auth: bool = True,
    ) -> models.UserBookmarksNovel:
        pass

    def user_related(
        self,
        seed_user_id: int | str,
        filter: _FILTER = "for_ios",
        offset: int | str | None = None,
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    def user_recommended(
        self,
        filter: _FILTER = "for_ios",
        offset: int | str | None = None,
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    # 关注用户的新作
    # restrict: [public, private]
    def illust_follow(
        self,
        restrict: _RESTRICT = "public",
        offset: int | str | None = None,
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    # 作品详情 (类似PAPI.works(),iOS中未使用)
    def illust_detail(self, illust_id: int | str, req_auth: bool = True) -> ParsedJson:
        pass

    # 作品评论
    def illust_comments(
        self,
        illust_id: int | str,
        offset: int | str | None = None,
        include_total_comments: str | bool | None = None,
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    # 相关作品列表
    def illust_related(
        self,
        illust_id: int | str,
        filter: _FILTER = "for_ios",
        seed_illust_ids: int | str | list[str] | None = None,
        offset: int | str | None = None,
        viewed: str | list[str] | None = None,
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    # 插画推荐 (Home - Main)
    # content_type: [illust, manga]
    def illust_recommended(
        self,
        content_type: _CONTENT_TYPE = "illust",
        include_ranking_label: bool | str = True,
        filter: _FILTER = "for_ios",
        max_bookmark_id_for_recommend: int | str | None = None,
        min_bookmark_id_for_recent_illust: int | str | None = None,
        offset: int | str | None = None,
        include_ranking_illusts: str | bool | None = None,
        bookmark_illust_ids: str | list[int | str] | None = None,
        include_privacy_policy: str | list[int | str] | None = None,
        viewed: str | list[str] | None = None,
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    # 小说作品评论
    def novel_comments(
        self,
        novel_id: int | str,
        offset: int | str | None = None,
        include_total_comments: str | bool | None = None,
        req_auth: bool = True,
    ) -> models.NovelComments:
        pass

    # 小说推荐
    def novel_recommended(
        self,
        include_ranking_label: bool | str = True,
        filter: _FILTER = "for_ios",
        offset: int | str | None = None,
        include_ranking_novels: str | bool | None = None,
        already_recommended: str | list[str] | None = None,
        max_bookmark_id_for_recommend: int | str | None = None,
        include_privacy_policy: str | list[int | str] | None = None,
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    # 作品排行
    # mode: [day, week, month, day_male, day_female, week_original, week_rookie, day_manga]
    # date: '2016-08-01'
    # mode (Past): [day, week, month, day_male, day_female, week_original, week_rookie,
    #               day_r18, day_male_r18, day_female_r18, week_r18, week_r18g]
    def illust_ranking(
        self,
        mode: _MODE = "day",
        filter: _FILTER = "for_ios",
        date: DateOrStr | None = None,
        offset: int | str | None = None,
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    # 趋势标签 (Search - tags)
    def trending_tags_illust(
        self, filter: _FILTER = "for_ios", req_auth: bool = True
    ) -> ParsedJson:
        pass

    # 搜索 (Search)
    # search_target - 搜索类型
    #   partial_match_for_tags  - 标签部分一致
    #   exact_match_for_tags    - 标签完全一致
    #   title_and_caption       - 标题说明文
    # sort: [date_desc, date_asc, popular_desc] - popular_desc为会员的热门排序
    # duration: [within_last_day, within_last_week, within_last_month]
    # search_ai_type: 0|1 (0: 过滤AI生成作品, 1: 显示AI生成作品)
    # start_date, end_date: '2020-07-01'
    def search_illust(
        self,
        word: str,
        search_target: _SEARCH_TARGET = "partial_match_for_tags",
        sort: _SORT = "date_desc",
        duration: _DURATION = None,
        start_date: DateOrStr | None = None,
        end_date: DateOrStr | None = None,
        filter: _FILTER = "for_ios",
        search_ai_type: Literal[0, 1] | None = None,
        offset: int | str | None = None,
        req_auth: bool = True,
    ) -> models.SearchIllustrations:
        pass

    # 搜索小说 (Search Novel)
    # search_target - 搜索类型
    #   partial_match_for_tags  - 标签部分一致
    #   exact_match_for_tags    - 标签完全一致
    #   text                    - 正文
    #   keyword                 - 关键词
    # sort: [date_desc, date_asc]
    # search_ai_type: 0|1 (0: 过滤AI生成作品, 1: 显示AI生成作品)
    # start_date/end_date: 2020-06-01
    def search_novel(
        self,
        word: str,
        search_target: _SEARCH_TARGET = "partial_match_for_tags",
        sort: _SORT = "date_desc",
        merge_plain_keyword_results: _BOOL = "true",
        include_translated_tag_results: _BOOL = "true",
        start_date: DateOrStr | None = None,
        end_date: DateOrStr | None = None,
        filter: str | None = None,
        search_ai_type: Literal[0, 1] | None = None,
        offset: int | str | None = None,
        req_auth: bool = True,
    ) -> models.SearchNovel:
        pass

    def search_user(
        self,
        word: str,
        sort: _SORT = "date_desc",
        duration: _DURATION = None,
        filter: _FILTER = "for_ios",
        offset: int | str | None = None,
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    # 作品收藏详情
    def illust_bookmark_detail(
        self, illust_id: int | str, req_auth: bool = True
    ) -> ParsedJson:
        pass

    # 新增收藏
    def illust_bookmark_add(
        self,
        illust_id: int | str,
        restrict: _RESTRICT = "public",
        tags: str | list[str] | None = None,
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    # 删除收藏
    def illust_bookmark_delete(
        self, illust_id: int | str, req_auth: bool = True
    ) -> ParsedJson:
        pass

    # 关注用户
    def user_follow_add(
        self,
        user_id: int | str,
        restrict: _RESTRICT = "public",
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    # 取消关注用户
    def user_follow_delete(
        self, user_id: int | str, req_auth: bool = True
    ) -> ParsedJson:
        pass

    # 设置用户选项中是否展现AI生成作品
    def user_edit_ai_show_settings(
        self, setting: _BOOL, req_auth: bool = True
    ) -> ParsedJson:
        pass

    # 用户收藏标签列表
    def user_bookmark_tags_illust(
        self,
        user_id: int | str,
        restrict: _RESTRICT = "public",
        offset: int | str | None = None,
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    # Following用户列表
    def user_following(
        self,
        user_id: int | str,
        restrict: _RESTRICT = "public",
        offset: int | str | None = None,
        req_auth: bool = True,
    ) -> models.UserFollowing:
        pass

    # Followers用户列表
    def user_follower(
        self,
        user_id: int | str,
        filter: _FILTER = "for_ios",
        offset: int | str | None = None,
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    # 好P友
    def user_mypixiv(
        self,
        user_id: int | str,
        offset: int | str | None = None,
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    # 黑名单用户
    def user_list(
        self,
        user_id: int | str,
        filter: _FILTER = "for_ios",
        offset: int | str | None = None,
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    # 获取ugoira信息
    def ugoira_metadata(
        self, illust_id: int | str, req_auth: bool = True
    ) -> ParsedJson:
        pass

    # 用户小说列表
    def user_novels(
        self,
        user_id: int | str,
        filter: _FILTER = "for_ios",
        offset: int | str | None = None,
        req_auth: bool = True,
    ) -> models.UserNovels:
        pass

    # 小说系列详情
    def novel_series(
        self,
        series_id: int | str,
        filter: _FILTER = "for_ios",
        last_order: str | None = None,
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    # 小说详情
    def novel_detail(
        self,
        novel_id: int | str,
        req_auth: bool = True,
    ) -> models.NovelInfo:
        pass

    def novel_new(
        self,
        filter: _FILTER = "for_ios",
        max_novel_id: int | str | None = None,
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    # 正在关注的用户的新小说
    # restrict: [public, private, all]
    def novel_follow(
        self,
        restrict: _RESTRICT = "public",
        offset: int | None = None,
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    # 小说 (webview)
    #  raw=True, return html content directly
    def webview_novel(
        self,
        novel_id: int | str,
        raw: bool = False,
        req_auth: bool = True,
    ) -> models.WebviewNovel | str:
        # change new endpoint due to #337
        pass

    # 小说正文 (deprecated)
    def novel_text(
        self, novel_id: int | str, req_auth: bool = True
    ) -> models.WebviewNovel:
        # /v1/novel/text no longer exist
        pass

    # 大家的新作
    # content_type: [illust, manga]
    def illust_new(
        self,
        content_type: _CONTENT_TYPE = "illust",
        filter: _FILTER = "for_ios",
        max_illust_id: int | str | None = None,
        req_auth: bool = True,
    ) -> ParsedJson:
        pass

    # 特辑详情 (无需登录,调用Web API)
    def showcase_article(self, showcase_id: int | str) -> ParsedJson:
        pass
