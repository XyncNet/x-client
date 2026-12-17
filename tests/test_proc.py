import pytest
from aiohttp.http_exceptions import HttpProcessingError

from x_client.aiohttp import Client

AKAMAI = """<HTML><HEAD><TITLE>Error</TITLE></HEAD><BODY>
An error occurred while processing your request.<p>
Reference&#32;&#35;97&#46;4a3ad417&#46;1797477060&#46;21386431
</BODY></HTML>"""


class Resp:
    def __init__(self, status: int, body: str, content_type: str):
        self.status, self.body, self.content_type = status, body, content_type

    async def text(self) -> str:
        return self.body


async def test_html_error_brief():
    with pytest.raises(HttpProcessingError) as e:
        await Client._proc(None, Resp(598, AKAMAI, "text/html"))
    assert (e.value.code, e.value.message) == (598, "Error")  # без номера запроса — одинаковые сбои склеиваются


async def test_json_error_as_is():
    body = '{"ret_code":10001,"ret_msg":"bad"}'
    with pytest.raises(HttpProcessingError) as e:
        await Client._proc(None, Resp(400, body, "application/json"))
    assert (e.value.code, e.value.message) == (400, body)
