ROCK PAPER SCAMMED - WRITEUPS
---
## Thông tin
- Thể loại: Web Exploitation
- Điểm số/mức độ: 50/dễ
- Tác giả: bl0rph

## Tóm tắt
- Tận dụng lỗ hổng thiếu chống replay trên Session Cookie để thực hiện Replay Attacks lên server để "chiến thắng" trò kéo búa bao với nhà cái.
- Thử thách yêu cầu phải thắng nhà cái liên tiếp 7 lần trong trò kéo búa bao (Xác suất 1/2187).
- Trang web lưu toàn bộ dữ liệu của lần chơi trong một session cookie mà không có cơ chế kiểm chứng/chống replay (One-time-use).
- Qua đó, có thể dùng session cookie cũ như một bản "quick save" game để liên tục thử lại sau mỗi lần chọn hành động, từ đó replay liên tục để thắng nhà cái.

## Phân tích
<img width="960" height="733" alt="Screenshot 2026-12-22 at 12 54 58" src="https://github.com/user-attachments/assets/aca9e14a-9fbf-45bf-b01f-91aba15d3c1c" />

- Thử bruteforce rõ ràng không phải ý hay. Trước tiên tôi kiểm tra quy luật ra kéo búa bao của nhà cái, xem có thật sự random không [`capture.py`](./capture.py). Log [`isRandom_log.txt`](./isRandom_log.txt) cho thấy rock: 40; paper: 31; scissors: 29, tuy không tròn 1/3 tuyệt đối, nhưng đủ để tin rằng nhà cái thật sự ra random mỗi lần chơi.
- 
