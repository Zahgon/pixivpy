from __future__ import annotations

import logging
from typing import Any

import requests
from requests_toolbelt.adapters import host_header_ssl  # type: ignore[unused-ignore]

from .aapi import AppPixivAPI

logger = logging.getLogger(__name__)


# @typechecked
class ByPassSniApi(AppPixivAPI):
    def __init__(self, **requests_kwargs: Any) -> None:
        """Initialize requests kwargs if need be"""
        super(AppPixivAPI, self).__init__(**requests_kwargs)
        session = requests.Session()
        session.mount("https://", host_header_ssl.HostHeaderSSLAdapter())
        self.requests = session

    def require_appapi_hosts(
        self, hostname: str = "app-api.secure.pixiv.net", timeout: int = 3
    ) -> str | bool:
        """通过 DoH 服务请求真实的 IP 地址。"""
        pass
