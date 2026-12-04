# 🎲 RF Boardgame

Sảnh board game giải trí + **trò chơi dân gian Việt Nam** chạy hoàn toàn trong trình duyệt — **1 file HTML duy nhất**, không cần mạng, không cần cài đặt, không cần server.

## Cách dùng
Mở `index.html` bằng bất kỳ trình duyệt nào (Chrome / Safari / Firefox / Edge).

---

## 20 bàn chơi

### Cờ & bàn cờ chiến thuật
| # | Trò chơi | Chế độ | Ghi chú |
|---|----------|--------|---------|
| 1 | ♞ **Cờ Vua** | vs Máy / 2 người | Đủ luật: nhập thành, bắt tốt qua đường, phong cấp, chiếu bí. AI minimax + alpha-beta |
| 2 | 🀄 **Cờ Tướng** | vs Máy / 2 người | Đủ luật phương Đông: cung, sông, cản chân Mã, mắt Tượng, Pháo cần ngòi, lộ tướng |
| 3 | 🪙 **Cờ Gánh** | vs Máy / 2 người | Cờ dân gian Việt 5×5: đi 1 bước, **gánh** và **chém** để ăn quân |
| 4 | 🐴 **Cờ Cá Ngựa** | vs Máy / 2 người | Vòng 24 ô, 4 ngựa/người: ra chuồng khi được 6 hoặc 1, đá ngựa địch, về đích đúng số |
| 5 | ⭕ **Cờ Caro** 15×15 | vs Máy / 2 người | AI chấm thế trận 4 hướng, chặn đôi, có nút Hoàn tác |
| 6 | ❌ **Cờ XO** | vs Máy / 2 người | Mức Khó dùng minimax → gần như chỉ có thể hoà |
| 7 | 🔴 **Nối Bốn** | vs Máy / 2 người | 7 cột × 6 hàng, minimax + alpha-beta |
| 8 | ⚫ **Cờ Lật** (Othello) | vs Máy / 2 người | Tự xử lý mất lượt, tính điểm cuối ván |
| 9 | 🎩 **Cờ Tỷ Phú 2D/3D** | 1–4 người vs Máy / 2 người | **Bàn gộp 76 ô**: Cờ Tỷ Phú Việt Nam × Business Tour (22 đất VN + 24 thành phố + 4 khu nghỉ dưỡng, giải vô địch, sân bay, đảo hoang, sở thuế…), 20+20 thẻ Cơ hội/Khí vận **xếp ngẫu nhiên**, 2D ⇄ 3D, **phóng to/thu nhỏ** |

### Bài & xếp quân
| # | Trò chơi | Chế độ | Ghi chú |
|---|----------|--------|---------|
| 10 | 🧱 **Rút Gỗ 3D** (Jenga) | vs Máy / 2 người | Tháp gỗ **mô hình 3D** 10–18 tầng: kéo để xoay 360°, rút thanh có hiệu ứng, tháp đổ khi quá rủi ro |
| 11 | 🃏 **Lật Thẻ** (Memory) | 1 người / 2 người | 6–10 cặp theo độ khó, đếm lượt + thời gian, đấu điểm khi chơi 2 người |

### Giải đố & may mắn
| # | Trò chơi | Chế độ | Ghi chú |
|---|----------|--------|---------|
| 12 | 💣 **Dò Mìn** | 1 người / 2 người | 9×9 → 16×16, cắm cờ, suy luận. Chế độ 2 người: ai mở trúng mìn trước thì thua |
| 13 | 🚢 **Đấu Tàu Chiến** | vs Máy / 2 người | Lưới 8×8, hạm đội 4 tàu, bắn toạ độ; chế độ 2 người có màn che chuyền máy |
| 14 | 🐍 **Rắn & Thang** | vs Máy / 2 người | Xúc xắc có animation, 3 sơ đồ bàn theo độ khó |

### 🇻🇳 Trò chơi dân gian Việt Nam (2D ⇄ 3D + phóng to/thu nhỏ)
| # | Trò chơi | Chế độ | Ghi chú |
|---|----------|--------|---------|
| 15 | 🌰 **Ô Ăn Quan** | vs Máy / 2 người | Bàn **12 ô** (10 ô dân 5 quân + 2 ô quan 10 điểm): rải quân, bốc tiếp khi ô kế còn quân, **ăn quân qua ô trống**, ăn quan, chuỗi ăn liên tiếp. Chọn **chiều rải** trái/phải; máy mô phỏng cả 2 chiều trước khi đi |
| 16 | 🎲 **Bầu Cua Tôm Cá** | 1 người (đặt cược) | **3 xúc xắc khối lập phương 3D** xoay thật (6 mặt Bầu · Cua · Tôm · Cá · Gà · Nai), chíp 50–500đ, vốn 2.000đ, 10 ván; con vật ra n lần trả **cược × n**. Mục tiêu lãi theo độ khó |
| 17 | 🪶 **Đá Cầu** | vs Máy / 2 người | Cầu rơi theo trọng lực, bấm **ĐÁ** (hoặc Space) đúng nhịp — vòng sáng dưới sân báo thời điểm đá đẹp; chuỗi cú đá, 3 mạng, mục tiêu 8/15/25 cú |
| 18 | 🪢 **Kéo Co** | vs Máy | Bấm **KÉO** liên tục để kéo dây qua vạch **+100**; máy kéo 1,4 / 2,3 / 3,3 lần mỗi giây theo độ khó. Có cột “thế trận” theo dõi dây |
| 19 | 🎋 **Nhảy Sạp** | vs Máy / 2 người | Sạp đập **mở – đóng** theo nhịp nhanh dần; bước đúng lúc sạp mở, sạp đóng mà bước là **kẹp chân** (3 mạng) |
| 20 | 🎯 **Ném Còn** | vs Máy / 2 người | Ném còn xuyên **vòng trên cây cột**: canh thanh lực ở **giữa (≈50%)**; lệch < 9% là trúng, < 4% là xuyên vòng hoàn hảo. 5 lượt/ván |

**Khung nhìn 2D ⇄ 3D + zoom dùng chung cho cả 6 trò dân gian**
- Thanh dưới bàn có **🗺 2D / 🧊 3D**, **－ · % · ＋**, **⤢** (về vừa khung) và dòng gợi ý thao tác.
- **2D**: bàn phẳng, nhìn thẳng, chữ và số rõ nhất.
- **3D**: cả bàn nghiêng như sa bàn (`rotateX/rotateZ` + perspective), các khối có **bóng đổ và độ dày**; riêng **Bầu Cua** là **xúc xắc khối 6 mặt** quay thật, **Đá Cầu** là quả cầu có **3 lông** dựng đứng, **Ném Còn** có vòng cột dày nghiêng.
- **Phóng to/thu nhỏ tuỳ ý 45% – 300%**: nút **＋ －**, **Ctrl/⌘ + lăn chuột**, **chụm 2 ngón** trên điện thoại; **kéo** (hoặc vuốt) để **dịch chuyển** bàn khi đã zoom; **⤢** hoặc **nháy đúp** để về vừa khung.
- Khung nhìn **tự canh vừa** (kể cả khi nghiêng 3D) nên bàn không bị cắt; trên điện thoại 420px không tràn ngang.
- Bấm trong bàn vẫn chính xác khi đang nghiêng 3D — vùng bấm đi theo đúng hình đã nghiêng.
- **Nút hành động nổi ngay trên bàn** (góc dưới bên phải): **▶ BẮT ĐẦU ĐÁ** · **▶ BẮT ĐẦU KÉO** → **💪 KÉO!** · **▶ BẮT ĐẦU BƯỚC** → **👣 BƯỚC** · **🎯 NÉM CÒN** · **🎲 LẮC XÚC XẮC**. Nút nằm trong khung bàn nên **chơi được ngay trên điện thoại** mà không phải cuộn xuống bảng bên; nút nhấp nháy khi đang chờ bắt đầu.
- **Bấm vào giữa sân cũng chơi**: chạm/kích vào bàn = đá cầu, kéo co, bước sạp hoặc ném còn (phím **Space** cũng vậy). Bàn không còn "đứng im như ảnh": quả cầu **bồng bềnh** khi chờ, thanh lực **tự chạy** ở Ném Còn, ô còn quân của bạn ở Ô Ăn Quan **phát sáng**.
- Bàn được **canh giữa tuyệt đối** và **tự vừa khung** — không còn hiện tượng lệch phải hay cắt mất ô ngoài cùng.

## 3 độ khó
Mỗi bàn có thanh **Dễ · Vừa · Khó**. Độ khó thay đổi thật:
- **AI** mạnh dần (độ sâu tìm kiếm, tỉ lệ đi nước tối ưu, mức mạo hiểm…).
- **Bàn chơi** đổi theo ở Rắn & Thang (3 sơ đồ), Lật Thẻ (6/8/10 cặp), Dò Mìn (9×9 / 12×12 / 16×16), Rút Gỗ (10/14/18 tầng).
- **XP** nhân theo hệ số ×1.0 / ×1.8 / ×2.6.
- Đổi được **giữa ván**; lựa chọn lưu riêng cho từng game trong `localStorage`.

## 🧩 Tự sắp xếp quân (chiến thuật cá nhân)
Các bàn chơi chiến thuật cho phép bạn **tự bày đội hình** trước khi vào ván:
- **Cờ Vua** — nút *Tự sắp xếp quân*: dời/đổi chỗ 16 quân Trắng trong 3 hàng nhà rồi bấm *Bắt đầu ván* (nhập thành tự tắt).
- **Cờ Tướng** — tự xếp quân Đỏ trong nửa sân của bạn.
- **Cờ Gánh** — xếp lại 8 quân Đỏ trong 3 hàng sân nhà.
- **Đấu Tàu Chiến** — nút *Tự bố trí tàu*: chọn từng tàu, xoay ngang/dọc và bấm ô để đặt; bấm vào tàu đã đặt để tháo ra.
Cách thao tác chung: bấm một quân của bạn → bấm **ô trống** để dời, hoặc bấm **quân khác cùng màu** để đổi chỗ. Ở chế độ **2 người**, xếp được cả hai bên (mỗi bên trong nửa sân của mình).

## 🎧 Thanh nhạc nền + nút lên đầu trang (ghim cố định)
- **Nút ▲ lên đầu mục đang xem**: ghim cố định ở **góc dưới bên phải**, kích thước nhỏ gọn (34px), luôn hiển thị trên mọi màn hình và mọi giao diện. Bấm là cuộn mượt về **đầu mục bạn đang xem** (sảnh, hướng dẫn, bảng xếp hạng hay bàn đang chơi); ở sát đầu trang thì nút mờ đi cho đỡ vướng.
- **Thanh nhạc nền** ghim ở **đáy trang**: dán link vào ô rồi bấm **▶ Phát** — nhạc phát nền và **không bị gián đoạn** khi bạn chuyển bàn chơi, đổi theme, mở hướng dẫn hay bảng xếp hạng.
- **Chỉ nhận 2 nguồn**: **link YouTube** (`youtube.com/watch`, `youtu.be`, Shorts, Live, embed) và **file âm thanh tải lên từ máy** (nút 📁: `.mp3 .m4a .wav .ogg .flac .aac .opus`). Link của Spotify / SoundCloud / TikTok hay link `.mp3` dán trực tiếp sẽ bị từ chối kèm nhắc nhở.
- YouTube dùng iframe API nên điều khiển được **âm lượng, phát/tạm dừng, tua, tiến độ**; file tải lên thì điều khiển trực tiếp bằng thẻ audio.
- **Thanh nhạc 2 hàng** cho gọn gàng:
  - *Hàng 1*: 🎵 ô dán link · **▶ Phát / ❚❚ Tạm dừng** · **nút loa** (mở bảng âm lượng) · **✕ ẩn thanh** (nhạc vẫn phát, hiện lại bằng nút 🎵 ở góc phải).
  - *Hàng 2*: **⏪ tua lùi · bước tua · ⏩ tua tới**, **đồng hồ `đã phát / tổng thời lượng`**, **thanh tiến độ kéo–thả**, và dòng trạng thái (nhãn dịch vụ + đang phát/dừng + link).
- **Thanh tiến độ phát (kéo–thả tua)**: thanh mảnh nằm ngay trong thanh nhạc, phần đã phát tô màu cyan + núm tròn.
  - **Kéo/thả núm** tới đâu nhạc nhảy tới đó; trong lúc kéo, đồng hồ hiện **vị trí đang trỏ tới** (ví dụ `0:04 / 0:06`), thả tay là nhạc tiếp tục từ đúng chỗ đó.
  - **Bấm 1 cái** vào bất kỳ điểm nào trên thanh cũng tua tới điểm đó; trên điện thoại **chạm–giữ–kéo** bằng ngón tay.
  - Đồng hồ dạng `đã phát / tổng thời lượng` (ví dụ `1:23 / 3:45`), tự cập nhật liên tục; khi chưa biết thời lượng thì hiện `--:--`.
  - Với YouTube thanh hiện “đang chờ thời lượng” vài giây đầu (chờ trình phát gửi độ dài) rồi mới mở khoá; nếu video là live không có thời lượng thì thanh ở trạng thái khoá.
  - Trên điện thoại thanh tiến độ tự xuống **hàng riêng cho rộng tay kéo**.
- **Tua tiến / tua lùi theo bước tự chọn: 5 · 10 · 15 · 20 · 25 · 30 giây**: chọn bước tua ở ô giữa **⏪ và ⏩** (mặc định 10 giây — lựa chọn được ghi nhớ cho ván sau). Nút tua tự ghi số giây lên nhãn (`« 10s` / `10s »`) và áp dụng cho cả **YouTube** lẫn **file tải lên**.
- **Thanh âm lượng nằm ngay ở nút loa**: bấm **🔊** để mở popup nhỏ phía trên nút, gồm thanh trượt **0–100%**, phần trăm hiện tại và 5 nút nhanh **Tắt · 25 · 50 · 75 · 100**. Icon loa đổi theo mức âm lượng (**🔇 🔈 🔉 🔊**); bấm ra ngoài hoặc **Esc** để đóng. Áp dụng cho **YouTube & file tải lên**.
- **⚡ Khuếch đại âm lượng 100% → 500%** (nằm ngay dưới thanh âm lượng trong popup):
  - Thanh trượt **100% – 500%** + 4 nút nhanh **x1 · x2 · x3 · x5**. **Tổng âm lượng = âm lượng × khuếch đại**, hiện bằng số **màu vàng** ở đầu popup (ví dụ âm lượng 60% × x5 → **300%**; 100% × x5 → **500%**).
  - Khuếch đại bằng **Web Audio GainNode** nên vượt được giới hạn 100% của trình duyệt, có thêm **bộ hạn chế đỉnh (limiter)** để lên x3–x5 mà không bị rè/chói.
  - **Áp dụng cho file tải lên** (nguồn `blob:` cùng nguồn nên không vướng CORS) — khuếch đại đủ **tới 500%**.
  - Với **YouTube** thì **tối đa 100%** (trình nhúng của YouTube khoá âm lượng từ bên ngoài), phần khuếch đại tự mờ kèm ghi chú “muốn to hơn hãy bấm 📁”.
- **⏭ Bỏ qua quảng cáo (YouTube)**: khi đang phát video YouTube, nút **⏭ Bỏ qua QC** nổi lên ngay trên thanh nhạc; nếu phát hiện **đang chạy quảng cáo** (theo `video_id` trình phát gửi về) thì nút chuyển **đỏ, nhấp nháy** và đổi thành **“⏭ Bỏ qua quảng cáo”**, đồng thời **tự tắt tiếng quảng cáo** để không bị quảng cáo làm ồn.
  - Bấm nút: gửi lệnh `skipAd` tới trình phát, giữ im lặng cho quảng cáo, và nếu YouTube không nhả thì hiện hướng dẫn bấm nút **“Bỏ qua”** ngay trong khung video (YouTube chặn trang ngoài bấm hộ) — khi quảng cáo hết, âm lượng **tự khôi phục** và video phát tiếp đúng chỗ.
- **🗑 Xoá link nhạc (tắt ngay lập tức)**: nút thùng rác trên thanh nhạc — bấm là **ngắt nhạc ngay**, gỡ trình phát (audio/iframe), **xoá trắng ô dán link**, bỏ cả file đã chọn, đưa đồng hồ về `0:00 / --:--`, khoá thanh tiến độ và xoá link khỏi bộ nhớ (mở lại trang cũng không tự phát lại). Khác với nút **✕** chỉ *ẩn thanh nhạc* (nhạc vẫn phát, mở lại bằng nút 🎵).
- **📁 Chọn file nhạc trong máy**: bấm nút 📁 trên thanh nhạc, chọn file âm thanh bất kỳ — file được nạp dạng `blob:` nên phát offline được, **tua được** và **khuếch đại được tới 500%** mà không vướng CORS.
- **Tự lưu** link, âm lượng, mức khuếch đại, trạng thái phát và bước tua vào `localStorage` (`bga_music_v1`) — mở lại trang là có ngay; tab đang phát có tiêu đề bắt đầu bằng **♪**.

## 🎩 Cờ Tỷ Phú — bàn gộp 76 ô (Cờ Tỷ Phú Việt Nam × Business Tour)
Hai bàn cờ được **gộp thành một**: lấy nguyên bộ ô của **Cờ Tỷ Phú Việt Nam** (bàn giấy trong ảnh) và bổ sung toàn bộ ô – chức năng đặc trưng của **Business Tour – Board Game with Online Multiplayer**. Bàn dùng **lưới 20×20 → 76 ô**, tiền tệ **đồng (đ)**, mỗi người khởi đầu **1.500đ**, qua 🌈 Trạm khởi hành nhận **+200đ**.

**Ô của Cờ Tỷ Phú Việt Nam**
- 4 góc: 🌈 **Trạm khởi hành** · 🚔 **Thẩm tư** · ✈️ **Sân bay** · 👮 **Về tủ**, cộng thêm 🅿️ **Bãi đậu xe miễn phí** (bản kinh điển) — vào đây **nhận toàn bộ quỹ phạt** đã tích lại.
- **22 đất – 8 bộ màu**: Tím (Phú Lâm, Nhà bè Phú Xuân) · Xanh nhạt (Thị Nghè, Tân Định, Bến Chương Dương) · Hồng (Phan Đình Phùng, Trịnh Minh Thế, Lý Thái Tổ) · Cam (Đại lộ Hùng Vương, Gia Long, Bến Bạch Đằng) · Đỏ (Đường Công Lý, Đại lộ Thống Nhất, Đại lộ Cộng Hòa) · Vàng (Đại lộ Hồng Thập Tự, Đại lộ Hai Bà Trưng, Xa lộ Biên Hòa) · Lá (Phan Thanh Giản, Lê Văn Duyệt, Nguyễn Thái Học) · Xanh đậm (Nha Trang, Cố Đô Huế).
- **4 Bến xe** 🚌 (thuê 25/50/100/200đ), **2 Công ty** 💡 điện lực / 🚰 thủy cục (×4 / ×10 xúc xắc), **2 Thuế** 💸 lợi tức 200đ · 💎 lương bổng 100đ.

**Ô bổ sung từ Business Tour**
- 🏖 **4 Khu nghỉ dưỡng** (Đà Lạt, Phú Quốc, Sa Pa, Vũng Tàu): thay cho "resort city" của Business Tour — không xây nhà, thuê **× số khu** bạn có, **sở hữu cả 4 khu là thắng ngay**.
- 🏆 **Giải vô địch thế giới** (World Championship): chọn một ô đất của bạn để đăng cai → tiền thuê ô đó **×2 mỗi cấp** (tối đa ×8), có huy hiệu 🏆 trên ô.
- 🌍 **Du lịch thế giới** (World Tour): nộp 60đ rồi bay tới **một ô đất trống hoặc đất của bạn** bất kỳ.
- 🏛 **Sở thuế** (Tax Agency): nộp **10% tổng giá trị đất** đang sở hữu (tiền vào quỹ phạt).
- 🏝 **Đảo hoang** (Lost Island): bị giữ tới **3 lượt**, thoát bằng xúc xắc đôi, thẻ 🎫 hoặc nộp **150đ**.
- **24 thành phố – 8 bộ màu**: Ngọc (Singapore, Kuala Lumpur, Bangkok) · Lá mạ (Sydney, Melbourne, Auckland) · Nâu (Cairo, Istanbul, Athens) · Tím than (Paris, Rome, Madrid) · Đỏ thắm (London, Berlin, Moscow) · Chàm (New York, Chicago, Toronto) · Hổ phách (Tokyo, Seoul, Beijing) · Hồng đào (Dubai, Mumbai, Rio de Janeiro).
- **Điều kiện thắng kiểu Business Tour**: trọn **3 bộ màu** bất kỳ · **4 khu nghỉ dưỡng** · làm chủ **trọn một cạnh** bàn cờ · hoặc đối thủ phá sản hết.

**❓ Cơ hội & 🎁 Khí vận — xếp ngẫu nhiên mỗi ván**
Mỗi bộ **20 thẻ** (Cơ hội thiên về di chuyển/quyền năng, Khí vận thiên về đời sống – tiền bạc). **Vị trí 9 ô thẻ trên bàn được xáo ngẫu nhiên lại sau mỗi ván mới**, nên không ván nào giống ván nào. Ví dụ thẻ: *"Tiến về Trạm khởi hành +200đ"*, *"Được lắc xúc xắc thêm lượt"*, *"Tới bến xe gần nhất"*, *"Tới ô đất đắt nhất còn trống"*, *"Đối thủ dẫn đầu mất 1 nhà"*, *"Lấy 60đ từ người nhiều tiền nhất"*, *"Sinh nhật — mỗi người tặng 50đ"*, *"Thừa kế 200đ"*, *"Viện phí −100đ"*, *"Trúng gameshow +120đ"*, *"Bị đày ra Đảo hoang"*…

**Chức năng khác**
- ✈️ **Sân bay**: dừng ở đây được **chọn bay tới bất kỳ ô nào** trong 76 ô (bảng điểm đến có màu nhóm, giá, chủ sở hữu; ô nguy hiểm tô đỏ) hoặc nghỉ ngơi. Máy cũng biết dùng Sân bay để nhảy vào ô đất trống đắt nhất.
- 🏠 Xây **4 nhà → khách sạn**, thuê tăng theo bảng giá; đủ bộ màu thuê **×2**; bán nhà/đất lại cho ngân hàng.
- 🔍 **Phóng to / thu nhỏ bàn cờ**: nút **＋ －** (60%–300%), **Ctrl + lăn chuột**, **chụm 2 ngón** trên điện thoại, **⤢** về vừa khung, **nháy đúp** reset; khi đã phóng to thì **kéo để di chuyển** bàn (tự giới hạn trong khung).
- **2D ⇄ 3D**: bàn 3D nghiêng như sa bàn (kéo để xoay, nhà/khách sạn 3D, xúc xắc khối lập phương lăn thật), bàn 2D phẳng cổ điển chữ rõ. Bấm vào ô để xem **thẻ đất** chuẩn Monopoly và xây/bán; 📋 xem nhanh tài sản.
- Hết **20 vòng** mà chưa ai thắng → so **tổng tài sản** để tìm người thắng.

## 🧱 Rút Gỗ — mô hình 3D
Rút Gỗ không còn là bàn 2D: tháp được dựng bằng **CSS 3D thật** (`transform-style: preserve-3d`), mỗi thanh gỗ là một **khối hộp 6 mặt** được ghép từ 6 lớp phẳng, nên nhìn thấy đúng mặt trên, mặt bên và bóng đổ dưới tháp.
- **Xoay 360°**: giữ chuột (hoặc vuốt ngón tay) trên tháp rồi kéo — tháp xoay theo cả trục ngang và trục dọc. Ngoài ra có nút **⟲ / ⟳** xoay từng nấc 20° và nút **⟳ 90°** trả về góc nhìn chuẩn.
- **Rút thanh**: bấm vào thanh gỗ — thanh **bay ra ngoài** theo đúng hướng (trục X hoặc trục Z tuỳ tầng chẵn/lẻ) rồi được đặt lên đỉnh tháp như Jenga thật.
- **Độ vững**: mỗi tầng thiếu thanh trừ 7 điểm, mỗi lượt rút trừ 1.8 điểm; thanh **Độ vững của tháp** đổi màu xanh → vàng → đỏ.
- **Nguy cơ đổ**: rủi ro tăng theo số thanh thiếu của tầng, độ cao tầng và số lượt đã rút. Tháp đổ thì **nghiêng rồi đổ ngang** kèm rung màn hình, toast báo thắng/thua, cộng XP và ghi kỷ lục *rút nhiều thanh nhất*.
- **Độ khó**: 10 / 14 / 18 tầng. Máy chọn thanh theo rủi ro thấp nhất — mức Dễ rút ngẫu nhiên, mức Khó gần như luôn để lại tháp yếu cho bạn.
- **🔍 Phóng to / thu nhỏ khối gỗ**: thanh công cụ dưới tháp có **－ · % · ＋ · ⤢** cho phép phóng to tới **300%** (hoặc thu nhỏ 60%) để **bấm trúng đúng thanh gỗ muốn rút**.
  - **Ctrl/⌘ + lăn chuột** hoặc **chụm 2 ngón** trên điện thoại để zoom mượt; **Shift + kéo** (chuột giữa cũng được) để **dịch chuyển** tháp khi đã phóng to; **nháy đúp** hoặc nút **⤢** để về vừa khung.
  - Rê chuột lên thanh gỗ hiện **tooltip “Tầng N · thanh M”** để biết mình đang chọn thanh nào.
- Khung nhìn **tự co giãn** theo kích thước tháp và màn hình (điện thoại 420px không tràn ngang).

## Chế độ 2 người trên cùng máy
Nút **🤖 Vs Máy ⇄ 👥 2 Người** có ở mọi bàn chơi **trừ 2 trò chơi một người** (Bầu Cua – đặt cược, Kéo Co – đấu với máy). Hai bên luân phiên đi trên cùng thiết bị; ở chế độ này **không tính XP / thành tích / bảng xếp hạng** để bảng xếp hạng luôn công bằng.
- Tàu chiến có **màn che 🙈** để chuyền máy không lộ vị trí tàu.
- Dò Mìn 2 người là **đấu trí**: ai mở trúng mìn trước thì thua.

## Giao diện 3 theme
Nút ☀️ / 🌙 / ⚡ trên thanh tiêu đề: **Sáng – Tối – Neon**. Theme áp cho toàn bộ UI (sảnh, bàn cờ, bảng xếp hạng, hướng dẫn, modal) và được lưu lại cho lần mở sau.

## Bảng xếp hạng (🏆 Xếp hạng)
- 4 thẻ tổng quan: **cấp bậc**, tổng số ván, **tỉ lệ thắng**, số game đã thử.
- Bảng thành tích **theo từng bàn chơi**: ván / thắng / thua / hoà / tỉ lệ (thanh %).
- **Kỷ lục cá nhân**: Lật Thẻ ít lượt nhất & nhanh nhất, Rắn & Thang ít lượt lắc nhất, Dò Mìn thời gian nhanh nhất, Rút Gỗ rút được nhiều thanh nhất, **Đá Cầu nhiều cú đá nhất**.
- 5 cấp bậc: 🌱 Tân binh (0) → 🎯 Nghiệp dư (100) → ⚔️ Cao thủ (300) → 🥇 Kiện tướng (700) → 👑 Đại kiện tướng (1500).

## Hướng dẫn chơi
- **📖 Hướng dẫn** trên thanh tiêu đề: trang hướng dẫn đầy đủ cho cả 20 game (luật, điều khiển, mẹo, giải thích độ khó).
- **❓ Cách chơi** trong mỗi bàn: bảng tóm tắt luật ngay tại chỗ.

## Tính năng chung
- Giao diện chủ đề game: nền neon tối, bàn gỗ, xúc xắc bay, glassmorphism.
- Lọc bàn chơi theo thể loại: Đối kháng / Trí tuệ / May mắn / Giải trí / **🇻🇳 Dân gian**.
- Hệ thống XP + Thắng/Thua lưu bằng `localStorage` (tự động bỏ qua nếu trình duyệt chặn).
- Âm thanh tạo bằng Web Audio API (không cần file ngoài).
- Responsive: chơi tốt trên điện thoại (bàn cờ tự co giãn).

## Khoá lưu trữ
`bga_stats_v1` (thành tích) · `bga_diff_v1` (độ khó) · `bga_theme_v1` (theme) · `bga_mode_v1` (chế độ) · `bga_lb_v1` (kỷ lục)

## Cấu trúc file
```
boardgame/index.html
├── <style>   CSS: biến màu + 3 theme, layout, style riêng từng bàn cờ, độ khó, bảng xếp hạng, hướng dẫn
└── <script>  các khối JS:
    ├── Tiện ích: DOM, toast, âm thanh, lưu thành tích, danh mục game
    ├── Router (sảnh ↔ bàn chơi) + render thẻ game
    ├── Hạ tầng: theme, chế độ chơi, độ khó, bảng xếp hạng, hướng dẫn
    ├── 17 khối game cổ điển — mỗi khối là <script> riêng
    └── 1 khối trò chơi dân gian: khung nhìn 2D/3D + zoom dùng chung (`folkStage`) rồi 6 game (Ô Ăn Quan, Bầu Cua, Đá Cầu, Kéo Co, Nhảy Sạp, Ném Còn)
```

**Thêm game mới:** khai báo một entry trong mảng `GAMES` (kèm `GUIDES` nếu muốn có hướng dẫn) rồi viết `GAME_IMPL.<key> = { mount(board, side){ ... return teardown; } }`.
