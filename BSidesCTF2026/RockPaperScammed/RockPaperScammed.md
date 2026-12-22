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

## Phân tích và khai thác
### Kiểm tra tính ngẫu nhiên trong lựa chọn của nhà cái
<img width="960" height="733" alt="Screenshot 2026-12-22 at 12 54 58" src="https://github.com/user-attachments/assets/aca9e14a-9fbf-45bf-b01f-91aba15d3c1c" />

- Trước tiên tôi kiểm tra quy luật ra kéo búa bao của nhà cái, xem có thật sự random không bằng script: [`capture.py`](./capture.py). Log [`isRandom_log.txt`](./isRandom_log.txt) cho thấy rock: 40; paper: 31; scissors: 29, tuy không tròn 1/3 tuyệt đối, nhưng đủ để tin rằng nhà cái thật sự ra random mỗi lần chơi thay vì quy luật.

### Thông điệp ẩn của nhà cái
- Vì nhà cái thật sự random, nên chỉ có cách bruteforce với xác suất 1/2187, đây không nên là cách solve chuẩn trong thời gian của CTF, trừ khi server không có chức năng chống DoS :D. Nên phải có cách khác.
- Nhà cái đưa ra một dòng mã tàng hình mỗi lần trả kết quả. Đây là kỹ thuật Unicode Tag Characters Steganography (U+E0000–U+E007F), hay còn gọi là Invisible Unicode. Giải mã chuỗi này bằng cách giữ lại các ký tự từ U+E0000-U+E007F, sau đó trừ đi U+E0000. Ta được flag: shellmates{rps_d34l3r_l1n3_r34d_wh0l3s4l3}.
- Nhưng đây chỉ là flag decoy, vậy cách giải đúng là phải thắng nhà cái đủ 7 lần để hắn nhả flag.

<img width="1487" height="683" alt="Screenshot 2026-12-22 at 13 29 09" src="https://github.com/user-attachments/assets/591e5c77-8588-4af7-97c5-eff8d3367d2a" />

### Replay Attacks
#### Chiến thuật: 
> Sử dụng dữ liệu trạng thái lưu trong Session Cookie sau mỗi lần chơi, để Replay Attacks và "gian lận" chiến thắng nhà cái.
- Mỗi lần lựa chọn, người chơi sẽ gửi một request chứa data json lên server, bao gồm 2 thông tin Session Cookie và lựa chọn. Server sẽ trả về cookie mới, một cú "quick save" điển hình trong game nhập vai.
<img width="1170" height="515" alt="Screenshot 2026-12-22 at 13 39 17" src="https://github.com/user-attachments/assets/8616cf3f-8497-4604-ad6a-6855945e8f69" />

> Tôi ra kéo và nhà cái ra búa, kết quả thua, được lưu trên cookie `...Khjo`.
> Vì nhà cái trước đó đã ra búa và lưu vào trong cookie `...Khjo`. Tôi dùng lại cookie, đổi dữ liệu thành bao, và đã chiến thắng được nhà cái. Lúc này sử dụng "file save" là cookie `...Q9bU` để tiếp tục chơi.
<img width="1166" height="599" alt="Screenshot 2026-12-22 at 13 43 36" src="https://github.com/user-attachments/assets/357cb01c-7b5c-48c7-9e81-f86252aba2f9" />

- Tiếp tục replay cookie `...Q9bU` đến khi thắng nhà cái.
<img width="1160" height="635" alt="Screenshot 2026-12-22 at 13 47 33" src="https://github.com/user-attachments/assets/f6e6fcc1-d8bb-4b51-94ba-f2fbf0003544" />

- Lặp lại cách 'gian lận' ở các bước trên đến khi chiến thắng đủ 7 lần nhà cái sẽ đưa ra flag thật.
<img width="1186" height="453" alt="Screenshot 2026-12-22 at 13 51 40" src="https://github.com/user-attachments/assets/2348979a-c439-4fb1-8819-c079dc11575e" />

## Flag:
```
shellmates{1_CAME_T0_PLAY_R0CK_PAPER_SC1SS0RS_AND_LEFT_W1TH_A_DEGREE_1N_F1NANC1AL_FRAUD}
```
