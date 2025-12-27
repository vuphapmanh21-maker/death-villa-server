import os
import fastapi_poe as fp
from fastapi_poe import make_app

# Định nghĩa Bot "Người đưa thư"
class ProxyBot(fp.PoeBot):
    async def get_response(self, request: fp.QueryRequest):
        # Lấy tin nhắn người chơi gửi đến
        user_msg = request.query[-1].content

        # Gọi con Bot não bộ (@Brain_DeathVilla_V1) để xử lý
        # Lưu ý: "Brain_DeathVilla_V1" phải khớp tên bot gốc của bạn
        async for msg in fp.stream_request(
            request, "Brain_DeathVilla_V1", request.query
        ):
            yield msg

    async def get_settings(self, setting: fp.SettingsRequest) -> fp.SettingsResponse:
        # Khai báo phụ thuộc
        return fp.SettingsResponse(server_bot_dependencies={"Brain_DeathVilla_V1": 1})

# Cấu hình chạy Server
# Yêu cầu POE_ACCESS_KEY sẽ được điền bên Render sau
app = make_app(ProxyBot(), api_key=os.environ.get("POE_ACCESS_KEY", ""))
