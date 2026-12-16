# Nhạc nền Noel – giấy phép

`noel-nhac-nen.mp3` là bản nhạc không lời do script `tao-nhac.py` trong thư mục này tự tổng hợp
(tiếng hộp nhạc + đệm nhẹ). Không dùng bất kỳ bản ghi âm hay mẫu âm thanh nào của người khác.

Giai điệu đều thuộc **phạm vi công cộng (public domain)**:

| Bài | Tác giả | Năm |
|---|---|---|
| Silent Night (Đêm thánh vô cùng) | Franz Xaver Gruber | 1818 |
| Jingle Bells | James Lord Pierpont | 1857 |
| We Wish You a Merry Christmas | Dân ca Anh | thế kỷ 16 |
| Deck the Halls | Dân ca xứ Wales | thế kỷ 18 |

Phần phối khí và file âm thanh được phát hành theo **CC0 1.0** (https://creativecommons.org/publicdomain/zero/1.0/):
được dùng, sửa, chia sẻ tự do, không cần xin phép.

Tạo lại: `python3 tao-nhac.py noel.wav && ffmpeg -i noel.wav -ac 1 -b:a 64k noel-nhac-nen.mp3`
