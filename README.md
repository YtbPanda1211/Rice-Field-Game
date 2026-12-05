# 🎲 RF Boardgame

Sảnh board game giải trí + **4 trò chơi dân gian Việt Nam** chạy hoàn toàn trong trình duyệt — **1 file HTML duy nhất**, không cần mạng, không cần cài đặt, không cần server.

## Cách dùng
Mở `index.html` bằng bất kỳ trình duyệt nào (Chrome / Safari / Firefox / Edge).

---

## 17 bàn chơi

### Cờ & bàn cờ chiến thuật
| # | Trò chơi | Chế độ | Ghi chú |
|---|----------|--------|---------|
| 1 | ♞ **Cờ Vua** | vs Máy / 2 người | Đủ luật: nhập thành, bắt tốt qua đường, phong cấp, chiếu bí. AI minimax + alpha-beta. **Quân 2 bên 2 màu tương phản**: Trắng ngà viền navy ⇄ Đen tuyền viền vàng kim |
| 2 | 🀄 **Cờ Tướng** | vs Máy / 2 người | Đủ luật phương Đông: cung, sông, cản chân Mã, mắt Tượng, Pháo cần ngòi, lộ tướng |
| 3 | 🪙 **Cờ Gánh** | vs Máy / 2 người | Cờ dân gian Việt trên **25 giao điểm**, 16 quân: đi 1 bước theo 8 hướng, **gánh – chém – vây** để lật màu quân địch |
| 4 | 🐴 **Cờ Cá Ngựa** | 1–4 người vs Máy / 2 người | **Bàn vuông 4 màu** (Xanh dương · Đỏ · Vàng · Xanh lá): 4 chuồng ở góc, **56 ô chạy** ngược chiều kim đồng hồ, dãy về đích 1→6; ra quân khi gieo 6 hoặc 1, **không nhảy qua quân cản**, đá quân địch |
| 5 | ⭕ **Cờ Caro** 15×15 | vs Máy / 2 người | AI chấm thế trận 4 hướng, chặn đôi, có nút Hoàn tác |
| 6 | ❌ **Cờ XO** | vs Máy / 2 người | Mức Khó dùng minimax → gần như chỉ có thể hoà |
| 7 | 🔴 **Nối Bốn** | vs Máy / 2 người | 7 cột × 6 hàng, minimax + alpha-beta |
| 8 | ⚫ **Cờ Lật** (Othello) | vs Máy / 2 người | Tự xử lý mất lượt, tính điểm cuối ván |
| 9 | 🎩 **Cờ Tỷ Phú 2D/3D** | 1–4 người vs Máy / 2 người | **Bàn chuẩn 40 ô** kiểu Monopoly với tên đường Việt Nam: 22 đất / 8 nhóm màu, 4 bến xe, 2 công ty, 2 thuế, 3 Cơ hội + 3 Khí vận, xây nhà → khách sạn, 2D ⇄ 3D, **phóng to/thu nhỏ** |

### Luật nhanh 3 trò cờ dân gian (đã làm lại theo tư liệu)

**🪙 Cờ Gánh (cờ chém)** — bàn **5×5 = 25 giao điểm**, mỗi bên **8 quân** (5 quân hàng cuối + 2 quân hai mép hàng kế + 1 quân mép hàng thứ ba), tổng **16 quân**, đánh theo kiểu **lật màu**:
- Mỗi lượt đi **1 quân, 1 bước** tới giao điểm **trống** kề bên, đi được **cả 8 hướng** (ngang, dọc, chéo).
- **Gánh**: đi quân vào **giữa 2 quân địch** liên tiếp trên cùng một đường → **lật cả 2**. Một nước gánh được nhiều cặp (*chầu 4*, *chầu 6*).
- **Chém (kẹp)**: tạo thế **2 quân mình kẹp 1 quân địch** ở giữa → lật quân đó.
- **Vây (chẹt)**: quân địch bị bịt kín **mọi điểm kề** → lật.
- Quân bị ăn **không bị loại** mà **đổi màu**; thắng khi đối phương **hết quân** hoặc **hết nước đi**.

**🐴 Cờ Cá Ngựa** — bàn vuông **4 màu** kiểu dân gian: 4 chuồng lớn ở 4 góc (Xanh dương · Đỏ · Vàng · Xanh lá), **56 ô chạy** quanh chữ thập và **4 dãy về đích 1→6** hướng vào giữa. Mỗi màu **4 quân**, chơi **2–4 người**:
- Xuất quân khi gieo **6** hoặc **1**; gieo **6** được lắc thêm lượt. Ô xuất phát còn quân mình → phải đưa quân đó đi trước.
- Đi **ngược chiều kim đồng hồ** (không đi lùi), **không được nhảy qua** quân khác đứng chắn.
- Dừng **đúng ô có quân địch** → **đá** quân đó về chuồng (không đá quân mình, không đá quân trong chuồng).
- Hết một vòng thì vào dãy **1 → 6**, phải **khớp đúng số** từng ô; quân về đích xếp ô **6, 5, 4, 3**. Đủ **4 quân** trong chuồng trước là thắng.

**🎩 Cờ Tỷ Phú** — xem mục riêng bên dưới (bàn chuẩn **40 ô**: mua đất, trọn bộ màu thuê ×2, xây 4 nhà → khách sạn, bến xe 25/50/100/200đ, công ty ×4/×10 xúc xắc, thuế vào quỹ phạt, vào tù / thẻ ra tù).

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

### 🇻🇳 Trò chơi dân gian Việt Nam (4 trò, phóng to/thu nhỏ)
| # | Trò chơi | Chế độ | Ghi chú |
|---|----------|--------|---------|
| 14 | 🌰 **Ô Ăn Quan** | vs Máy / 2 người | Bàn **chuẩn dân gian: 10 ô dân (5 quân/ô) + 2 ô quan bán nguyệt** (1 quan = 10 điểm). Bốc cả ô rải **mỗi ô 1 quân** (rải vào cả ô quan), ô kế còn quân thì **bốc tiếp**; ô quan chỉ bốc **1 dân**; ăn khi **ô kế trống + ô sau có quân**, **ăn liên hoàn** qua các ô trống; gặp **ô quan rỗng / 2 ô trống** thì **mất lượt**; **quan non** (< 5 quân) không được ăn; hết quan → **thu quân**, thiếu quân thì **chiếu / vay 5 dân**. Chọn chiều rải trái/phải, AI 3 mức |
| 15 | 🎲 **Bầu Cua Tôm Cá** | 1 người (đặt cược) | **3 xúc xắc 2D lăn tại chỗ** (mặt đổi liên tục rồi dừng ở kết quả thật): Bầu · Cua · Tôm · Cá · Gà · Nai. Chíp 50–500đ, vốn 2.000đ, 10 ván; con vật ra n lần trả **cược × n**. Mục tiêu lãi theo độ khó |
| 16 | 🪢 **Kéo Co** | vs Máy | Bấm **KÉO** liên tục kéo dây qua vạch **+100** trước khi **hết giờ**; máy kéo **0,9 / 2,0 / 3,1** đơn vị mỗi giây và thời gian **34 / 27 / 21 giây** theo độ khó. Có cột “thế trận” và đồng hồ đếm ngược |
| 17 | 🎋 **Nhảy Sạp** | vs Máy / 2 người | **Đúng mô hình dân gian**: **2 sạp cái** tre song song + các **cặp sạp con** gác ngang (5/7/9 cặp theo độ khó), mỗi cặp 2 người cầm gõ. Nhịp **4/4: 3 lần XÒE – 1 lần DẬP** (`tùng… cắc cắc tùng`), **nhanh dần** khi vào sâu. Đặt chân đúng nhịp **xòe**, **mỗi nhịp chỉ bước 1 lần**; sạp **dập** mà chân còn trong là **bị kẹp** (3 mạng). Dải đèn XÒE/DẬP + chữ “SẠP XÒE — BƯỚC NGAY” / “SẬP — ĐỪNG BƯỚC” |

**Khung nhìn dùng chung cho cả 4 trò (`folkStage`)**
- Thanh dưới bàn có **－ · % · ＋**, **⤢** (về vừa khung) và dòng gợi ý thao tác. Cả 4 trò **chỉ 2D** nên nút 2D/3D đã được bỏ (`noToggle`).
- **Phóng to/thu nhỏ tuỳ ý 22% – 300%**: nút **＋ －**, **Ctrl/⌘ + lăn chuột**, **chụm 2 ngón** trên điện thoại; **kéo** (hoặc vuốt) để **dịch chuyển** bàn khi đã zoom; **⤢** hoặc **nháy đúp** để về vừa khung.
- Khung nhìn **tự canh vừa** nên bàn không bị cắt; trên điện thoại 420px không tràn ngang.
- **Nút hành động nổi ngay trên bàn** (góc dưới bên phải): **▶ BẮT ĐẦU KÉO** → **💪 KÉO!** · **▶ VÀO SẠP** → **👣 BƯỚC** · **🎲 LẮC XÚC XẮC**. Nút nằm trong khung bàn nên **chơi được ngay trên điện thoại** mà không phải cuộn xuống bảng bên; nút nhấp nháy khi đang chờ bắt đầu.
- **Bấm vào giữa sân cũng chơi**: chạm/kích vào bàn = kéo co hoặc bước sạp (phím **Space** cũng vậy). Bàn không “đứng im như ảnh”: sạp **gõ nhịp liên tục** ở Nhảy Sạp, xúc xắc **lăn liên tục** khi lắc ở Bầu Cua, ô còn quân của bạn ở Ô Ăn Quan **phát sáng**.
- Bàn được **canh giữa tuyệt đối** và **tự vừa khung** (thu nhỏ tới 22%).
- **Trên điện thoại**, bàn Ô Ăn Quan xếp **2 hàng 6 ô** (hàng dưới đảo chiều để vẫn đúng **vòng khép kín**, 2 ô quan nằm cùng một đầu) — ô rộng ~46px, dễ chạm; Nhảy Sạp được nới khung cao 398px để dàn sạp không bị thu nhỏ.
- **Mọi cú chạm đều có phản hồi**: một **gợn sóng cyan** lan ra ngay tại điểm chạm, nên không bao giờ rơi vào trạng thái “bấm mà im lặng”.
- **Nếu trình duyệt gặp lỗi JS**, một **thanh đỏ ở đầu trang** hiện nguyên thông báo lỗi (thay vì im lặng) để báo lại.
- Nhãn **“bản v2”** ở dòng mô tả sảnh giúp kiểm tra bạn đang mở đúng bản mới.

## 3 độ khó
Mỗi bàn có thanh **Dễ · Vừa · Khó**. Độ khó thay đổi thật:
- **AI** mạnh dần (độ sâu tìm kiếm, tỉ lệ đi nước tối ưu, mức mạo hiểm…).
- **Bàn chơi** đổi theo ở Lật Thẻ (6/8/10 cặp), Dò Mìn (9×9 / 12×12 / 16×16), Rút Gỗ (10/14/18 tầng), Nhảy Sạp (5/7/9 cặp sạp).
- **XP** nhân theo hệ số ×1.0 / ×1.8 / ×2.6.
- Đổi được **giữa ván**; lựa chọn lưu riêng cho từng game trong `localStorage`.

## 🧩 Tự sắp xếp quân (chiến thuật cá nhân)
Các bàn chơi chiến thuật cho phép bạn **tự bày đội hình** trước khi vào ván:
- **Cờ Vua** — nút *Tự sắp xếp quân*: dời/đổi chỗ 16 quân Trắng trong 3 hàng nhà rồi bấm *Bắt đầu ván* (nhập thành tự tắt).
- **Cờ Tướng** — tự xếp quân Đỏ trong nửa sân của bạn.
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

## 🎩 Cờ Tỷ Phú — bàn chuẩn 40 ô (Monopoly kiểu Việt Nam)
Bàn cờ đã được **làm lại theo bàn Monopoly gốc**: **40 ô** = 4 góc + **9 ô mỗi cạnh**, tiền tệ **đồng (đ)**, mỗi người khởi đầu **1.500đ**, qua 🌈 Trạm khởi hành nhận **+200đ**. Tên ô dùng **đường – địa danh Việt Nam**, bảng giá và bảng thuê giữ đúng tỉ lệ bàn cờ thật.

**Cấu trúc 40 ô**
- **4 góc**: 🌈 **Trạm khởi hành** (ô 0) · 🚔 **Thẩm tư / chỉ ghé thăm** (ô 10) · 🅿️ **Bãi đậu xe miễn phí** (ô 20 — nhận toàn bộ quỹ phạt) · 👮 **Vào tù** (ô 30).
- **22 đất – 8 bộ màu**: Tím (Phú Lâm 60đ, Nhà Bè 60đ) · Xanh nhạt (Thị Nghè, Tân Định 100đ, Bến Chương Dương 120đ) · Hồng (Phan Đình Phùng 140đ, Lý Thái Tổ 140đ, Đại lộ Hùng Vương 160đ) · Cam (Gia Long 180đ, Bến Bạch Đằng 180đ, Đường Công Lý 200đ) · Đỏ (Đại lộ Thống Nhất 220đ, Đại lộ Cộng Hòa 220đ, Đại lộ Hồng Thập Tự 240đ) · Vàng (Hai Bà Trưng 260đ, Xa lộ Biên Hòa 260đ, Đại lộ Nguyễn Huệ 280đ) · Lá (Phan Thanh Giản 300đ, Lê Văn Duyệt 300đ, Nguyễn Thái Học 320đ) · Xanh đậm (Nha Trang 350đ, Cố Đô Huế 400đ).
- **4 Bến xe** 🚌 (Miền Tây, Chợ Lớn, An Đông, Sài Gòn — 200đ/bến) · **2 Công ty** 💡 điện lực + 🚰 thủy cục (150đ) · **2 Thuế** 💸 thu nhập 200đ và xa xỉ 100đ — tiền thuế dồn vào **quỹ phạt**.
- **3 ô ❓ Cơ hội** (ô 7, 22, 36) + **3 ô 🎁 Khí vận** (ô 2, 17, 33) — vị trí **cố định như bàn thật**, thẻ rút ngẫu nhiên trong bộ.

**Luật chơi (theo bàn gốc)**
- Đất trống → **mua theo giá in trên ô**; đất của người khác → **trả tiền thuê** in trên thẻ đất.
- **Trọn bộ màu** (2–3 ô cùng màu) → thuê **×2** khi chưa xây, và được **xây nhà**: tối đa **4 nhà → 1 khách sạn** mỗi ô, phải xây **đều** (ô ít nhà nhất trước), giá xây in trên thẻ đất.
- 🚌 **Bến xe**: 25 / 50 / 100 / 200đ theo số bến sở hữu. 💡 **Công ty**: thuê = **4× xúc xắc** (1 công ty) hoặc **10× xúc xắc** (cả 2).
- Gieo **đôi** → đi thêm lượt; **ba lần đôi liên tiếp → vào tù**. Trong tù: gieo đôi, nộp **50đ** hoặc dùng thẻ 🎫 **ra tù miễn phí**.
- **Thắng** khi đối thủ **phá sản** hết; hết **20 vòng** thì so **tổng tài sản**.

**Chức năng khác**
- 🏠 Xây/bán nhà ngay trên **thẻ đất** (bấm vào ô): bảng thuê 6 mức, giá nhà, chủ sở hữu, nút xây – bán.
- 🔍 **Phóng to / thu nhỏ bàn cờ**: nút **＋ －** (60%–300%), **Ctrl + lăn chuột**, **chụm 2 ngón** trên điện thoại, **⤢** về vừa khung, **nháy đúp** reset; khi đã phóng to thì **kéo để di chuyển** bàn.
- **2D ⇄ 3D**: bàn 3D nghiêng như sa bàn (kéo để xoay, nhà/khách sạn 3D, xúc xắc khối lập phương lăn thật), bàn 2D phẳng cổ điển chữ rõ.
- Chơi **1–4 người**: chế độ Vs Máy (2–4 người chơi) hoặc **2 người** trên cùng máy.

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
- **Kỷ lục cá nhân**: Lật Thẻ ít lượt nhất & nhanh nhất, Dò Mìn thời gian nhanh nhất, Rút Gỗ rút được nhiều thanh nhất, **Nhảy Sạp qua nhiều cặp sạp nhất**.
- 5 cấp bậc: 🌱 Tân binh (0) → 🎯 Nghiệp dư (100) → ⚔️ Cao thủ (300) → 🥇 Kiện tướng (700) → 👑 Đại kiện tướng (1500).

## Hướng dẫn chơi
- **📖 Hướng dẫn** trên thanh tiêu đề: trang hướng dẫn đầy đủ cho cả 19 game (luật, điều khiển, mẹo, giải thích độ khó).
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
    └── 1 khối trò chơi dân gian: khung nhìn 2D/3D + zoom dùng chung (`folkStage`) rồi 4 game (Ô Ăn Quan, Bầu Cua, Kéo Co, Nhảy Sạp)
```

**Thêm game mới:** khai báo một entry trong mảng `GAMES` (kèm `GUIDES` nếu muốn có hướng dẫn) rồi viết `GAME_IMPL.<key> = { mount(board, side){ ... return teardown; } }`.
