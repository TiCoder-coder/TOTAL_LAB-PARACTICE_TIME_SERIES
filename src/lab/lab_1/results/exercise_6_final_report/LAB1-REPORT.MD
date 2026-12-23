# Báo cáo nội dung bài tập Lab 1

- **Motivation/Background**: Bài tập 6 của Lab 1 yêu cầu tổng hợp kết quả Bài 1–5 thành một báo cáo hoàn chỉnh trả lời câu hỏi nghiệp vụ về khả năng dự báo 12 tháng tiếp theo từ tập `AirPassengers`.
- **Purpose**: Trình bày đầy đủ 7 mục (mô tả dataset, ACF/PACF, white noise, phân rã, chất lượng dữ liệu, trực quan hóa, kết luận) với số liệu đã kiểm chứng từ `results/exercise_1..5/`.
- **Overview Pipeline**: Đọc artifact `REPORT.md`/`summary.json`/CSV của Bài 1–5 → đối chiếu chéo số liệu → viết báo cáo tổng hợp → rà soát mục lục và liên kết.
- **Detailed Plan**: §1 Mô tả dataset · §2 ACF/PACF · §3 White noise · §4 Phân rã · §5 Chất lượng dữ liệu · §6 Trực quan hóa · §7 Kết luận (7.1 trả lời câu hỏi nghiệp vụ, 7.2 lưu ý kỹ thuật khi triển khai dự báo).
- **References**: [MD_CONVENTION.md](../../../../../.agents/rules/MD_CONVENTION.md), [exercise_1 REPORT](../exercise_1_acf_pacf/REPORT.md), [exercise_2 REPORT](../exercise_2_white_noise/REPORT.md), [exercise_3 REPORT](../exercise_3_decomposition/REPORT.md), [exercise_4 REPORT](../exercise_4_data_quality/REPORT.md), [exercise_5 REPORT](../exercise_5_visualization/REPORT.md).
- **Created**: 2026-12-12T20:08:40+07:00
- **Last Updated**: 2026-12-23T21:14:00+07:00

---


Trong lĩnh vực hàng không, việc dự đoán số lượng hành khách theo thời gian có ý nghĩa quan trọng trong việc lập kế hoạch và phân bổ nguồn lực. Tuy nhiên, trước khi xây dựng mô hình dự báo, cần đánh giá liệu dữ liệu lịch sử có cung cấp đủ thông tin và thể hiện những đặc điểm phù hợp để dự đoán xu hướng trong tương lai hay không.

Bài thực hành sử dụng AirPassengers Dataset, ghi nhận tổng số hành khách hàng tháng trong giai đoạn 1949–1960, nhằm phân tích đặc điểm và đánh giá chất lượng dữ liệu. Từ đó, giải quyết câu hỏi nghiệp vụ: **Liệu tập dữ liệu này có phù hợp để sử dụng trong bài toán dự báo tổng số hành khách hàng tháng trong 12 tháng tiếp theo hay không?**

## Nội dung trình bày

1. [Mô tả dataset](#1-mô-tả-dataset)

    1.1. [Thông tin tổng quan của tập dữ liệu](#11-thông-tin-tổng-quan-của-tập-dữ-liệu)

    1.2. [Phân tích đơn biến số lượng hành khách](#12-phân-tích-đơn-biến-số-lượng-hành-khách)

    1.3. [Tiền xử lý dữ liệu và đối chiếu với dữ liệu gốc](#13-tiền-xử-lý-dữ-liệu-và-đối-chiếu-với-dữ-liệu-gốc)

2. [Kiểm tra ACF/PACF](#2-kiểm-tra-acfpacf)

    2.1. [Biểu đồ ACF – PACF và khoảng tin cậy 95%](#21-biểu-đồ-acf--pacf-và-khoảng-tin-cậy-95)

    2.2. [Phân tích tự tương quan, xu hướng và tính mùa vụ](#22-phân-tích-tự-tương-quan-xu-hướng-và-tính-mùa-vụ)

3. [Kiểm tra white noise](#3-kiểm-tra-white-noise)

    3.1. [Khởi tạo dữ liệu White Noise](#31-khởi-tạo-dữ-liệu-white-noise)

    3.2. [Kết quả kiểm tra ACF của White Noise với ngưỡng tin cậy 95%](#32-kết-quả-kiểm-tra-acf-của-white-noise-với-ngưỡng-tin-cậy-95)

    3.3. [So sánh ACF giữa White Noise và chuỗi AirPassengers](#33-so-sánh-acf-giữa-white-noise-và-chuỗi-airpassengers)

4. [Phân rã chuỗi](#4-phân-rã-chuỗi)

    4.1. [Phân rã 4 thành phần bằng STL và Classical Decomposition](#41-phân-rã-4-thành-phần-bằng-stl-và-classical-decomposition)

    4.2. [Đánh giá xu hướng, độ mạnh mùa vụ và kiểm tra phần dư](#42-đánh-giá-xu-hướng-độ-mạnh-mùa-vụ-và-kiểm-tra-phần-dư)

5. [Vấn đề chất lượng dữ liệu](#5-vấn-đề-chất-lượng-dữ-liệu)

    5.1. [Giả lập dữ liệu khuyết (NaN) và các phương pháp xử lý](#51-giả-lập-dữ-liệu-khuyết-nan-và-các-phương-pháp-xử-lý)

    5.2. [So sánh chuỗi thật với chuỗi sau xử lý và lựa chọn phương pháp phù hợp nhất](#52-so-sánh-chuỗi-thật-với-chuỗi-sau-xử-lý-và-lựa-chọn-phương-pháp-phù-hợp-nhất)

    5.3. [Phát hiện và xử lý điểm ngoại lệ](#53-phát-hiện-và-xử-lý-điểm-ngoại-lệ)

6. [Ý nghĩa trực quan hóa](#6-ý-nghĩa-trực-quan-hóa)

    6.1. [Các biểu đồ trực quan hóa và insight rút ra](#61-các-biểu-đồ-trực-quan-hóa-và-insight-rút-ra)

    6.2. [Kết luận tổng hợp từ trực quan hóa](#62-kết-luận-tổng-hợp-từ-trực-quan-hóa)

7. [Kết luận](#7-kết-luận)

    7.1. [Trả lời câu hỏi nghiệp vụ](#71-trả-lời-câu-hỏi-nghiệp-vụ)

    7.2. [Lưu ý kỹ thuật khi triển khai dự báo 12 tháng tiếp theo](#72-lưu-ý-kỹ-thuật-khi-triển-khai-dự-báo-12-tháng-tiếp-theo)

## 1. Mô tả dataset

Dataset được sử dụng: [AirPassengers Dataset](https://www.kaggle.com/datasets/chirag19/air-passengers), tập dữ liệu ghi nhận tổng số hành khách hàng không quốc tế mỗi tháng của một hãng bay Hoa Kỳ trong giai đoạn 12 năm từ tháng 01/1949 đến tháng 12/1960.

### 1.1. Thông tin tổng quan của tập dữ liệu

Khi tiếp nhận bộ dữ liệu gốc, bảng dữ liệu gồm **144 bản ghi** và **2 trường thông tin**, được đánh số thứ tự dòng từ 0 đến 143:

| Trường thông tin gốc | Dạng dữ liệu ban đầu | Số bản ghi hợp lệ | Ý nghĩa thực tế |
|---|---|---:|---|
| `Month` | Văn bản năm–tháng (`YYYY-MM`) | `144 / 144` | Thời điểm tháng ghi nhận số liệu (từ `1949-01` đến `1960-12`) |
| `#Passengers` | Số nguyên | `144 / 144` | Tổng số lượng hành khách trong tháng (đơn vị: lượt hành khách) |

5 bản ghi đầu tiên của tập dữ liệu gốc:

| Thứ tự dòng | `Month` | `#Passengers` |
|---:|---|---:|
| 0 | `1949-01` | 112 |
| 1 | `1949-02` | 118 |
| 2 | `1949-03` | 132 |
| 3 | `1949-04` | 129 |
| 4 | `1949-05` | 121 |

Thống kê mô tả tổng quát trên dữ liệu gốc:

| Chỉ tiêu | Số quan sát | Trung bình | Độ lệch chuẩn | Nhỏ nhất (`1949-11`) | Tứ phân vị 25% | Trung vị (50%) | Tứ phân vị 75% | Lớn nhất (`1960-07`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Số hành khách (lượt)** | 144 | 280.30 | 119.97 | 104.00 | 180.00 | 265.50 | 360.50 | 622.00 |

**Kết luận sơ bộ về hiện trạng tập dữ liệu gốc:**

- **Về tính đầy đủ và miền giá trị**: Bộ dữ liệu đầy đủ 144 bản ghi tương ứng 12 năm quan sát, không xuất hiện ô dữ liệu trống cũng như không có giá trị âm hoặc bất hợp lý.

- **Về hạn chế định dạng ban đầu**: Thời điểm quan sát mới dừng ở dạng văn bản rời rạc gắn với số thứ tự dòng chứ chưa được tổ chức thành một trục thời gian liên tục theo tháng, nên chưa thể kiểm chứng tự động liệu có tháng nào bị bỏ sót hoặc trùng lặp hay không; đồng thời nhãn trường `#Passengers` còn chứa ký tự đặc biệt chưa đồng nhất.

- **Về dấu hiệu phân bố**: Độ lệch chuẩn khá lớn (`119.97` so với trung bình `280.30`) và mức trung bình cao hơn trung vị (`280.30 > 265.50`), gợi ý dữ liệu không phân bố đối xứng quanh một mức cố định — cần làm rõ hơn qua phân tích đơn biến.

### 1.2. Phân tích đơn biến số lượng hành khách

Khảo sát sâu hơn phân phối đơn biến của lượng hành khách hàng tháng nhằm đánh giá hình thái tập trung, mức độ trải rộng và khả năng tồn tại điểm dị biệt trước khi quyết định phương án tiền xử lý:

| Chỉ tiêu phân phối đơn biến | Giá trị ghi nhận | Nhận định |
|---|---:|---|
| **Trung bình so với Trung vị** | `280.30` so với `265.50` | Trung bình lớn hơn trung vị, đuôi phân phối kéo về phía giá trị cao |
| **Khoảng tứ phân vị (IQR = Q75 − Q25)** | `180.50` (`180.00` – `360.50`) | 50% số tháng ở vùng giữa trải trên biên độ rộng 180.5 lượt |
| **Hệ số biến thiên (CV)** | `42.80%` | Mức độ biến động tổng thể lớn so với giá trị trung bình |
| **Hệ số bất đối xứng (Skewness)** | `+0.5832` | Phân phối lệch phải rõ rệt |
| **Độ nhọn (Kurtosis)** | `-0.3649` | Phân phối bẹt và trải rộng, không tập trung nhọn quanh một mức đơn lẻ |
| **Kiểm tra ngoại lệ theo ngưỡng 1.5 × IQR** | `0` điểm vượt `[-90.75, 631.25]` | Không có điểm dị biệt cực đoan tách rời khỏi tập dữ liệu |

![Phân phối đơn biến của số lượng hành khách](../exercise_1_acf_pacf/00_passengers_univariate_distribution.png)

**Kết luận từ phân tích đơn biến và cơ sở cho bước tiền xử lý:**
- Biểu đồ tần suất và đường mật độ cho thấy số lượng hành khách có **phân phối lệch phải và trải rộng**: mật độ quan sát tập trung dày hơn ở ngưỡng thấp–trung bình (`150–320` lượt) và vươn dài về nhóm các tháng cao điểm (`500–622` lượt).

- Trên biểu đồ hộp (Boxplot), toàn bộ 144 quan sát đều nằm gọn trong phạm vi hợp lệ theo quy tắc tứ phân vị (`0` ngoại lệ tách rời). Điều này xác nhận các giá trị lớn không phải nhiễu hay lỗi ghi chép đơn lẻ mà phản ánh sự dịch chuyển quy mô vận chuyển hành khách qua các năm.

### 1.3. Tiền xử lý dữ liệu và đối chiếu với dữ liệu gốc

Quy trình tiền xử lý được thực hiện gồm hai nhóm bước bổ trợ nhau:
1. **Làm sạch dữ liệu (Cleaning)**: Chuẩn hóa lại tên trường giá trị (bỏ ký tự đặc biệt `#` và khoảng trắng dư), xác thực kiểu số hợp lệ trên toàn bộ 144 quan sát, sắp xếp đúng trình tự thời gian và rà soát loại bỏ các bản ghi trùng mốc tháng.
2. **Chuẩn hóa cấu trúc thời gian (Normalization)**: Chuyển đổi chuỗi năm–tháng sang trục thời gian chuẩn hóa tại thời điểm đầu mỗi tháng, đồng thời áp lưới tần suất hàng tháng cố định xuyên suốt từ tháng 01/1949 đến tháng 12/1960 để kiểm chứng tính liên tục không đứt quãng của chuỗi.

**Đối chiếu trực tiếp giữa Tập dữ liệu gốc và Tập dữ liệu sau tiền xử lý:**

| Tiêu chí so sánh | Tập dữ liệu gốc (Raw) | Tập dữ liệu sau tiền xử lý (Cleaned & Normalized) |
|---|---|---|
| **Cách tổ chức chỉ mục** | Đánh số thứ tự dòng rời rạc (`0 .. 143`) | Trục thời gian liên tục (`1949-01-01` đến `1960-12-01`) |
| **Tần suất thời gian** | Chưa được xác lập (thời gian lưu dạng chữ) | Cố định đều đặn đầu mỗi tháng xuyên suốt 12 năm |
| **Trường thông tin** | `Month`, `#Passengers` | `Passengers` (gắn trực tiếp trên trục thời gian `Month`) |
| **Tổng số quan sát** | `144` bản ghi | `144` tháng liên tục (đủ `12 năm × 12 tháng`) |
| **Kiểm định khuyết & trùng mốc tháng** | `0` ô trống; chưa kiểm định trùng/thiếu trên trục thời gian | `0` tháng bị khuyết, `0` mốc tháng trùng lặp |
| **Độ bảo toàn thống kê (Trung bình / Độ lệch chuẩn / Biên độ)** | `280.30` / `119.97` / `104 – 622` | `280.30` / `119.97` / `104 – 622` |

![Diễn biến số lượng hành khách hàng tháng sau khi chuẩn hóa trục thời gian](../exercise_1_acf_pacf/01_airpassengers_timeseries.png)

Sau bước làm sạch và chuẩn hóa trục thời gian, khi biểu diễn chuỗi lên đồ thị theo tháng, lý do gây ra phân phối lệch phải ở phần phân tích đơn biến đã lộ diện rõ ràng: số lượng hành khách tăng lên qua từng năm kèm theo các nhịp dao động mùa vụ lặp lại đều đặn. Đây là tiền đề chuẩn xác để bước vào các kiểm định chuyên sâu về tự tương quan, nhiễu trắng, phân rã thành phần, chất lượng dữ liệu và trực quan hóa ở các mục tiếp theo.

## 2. Kiểm tra ACF/PACF

Để đánh giá xem số lượng hành khách ở thời điểm hiện tại có mối liên hệ phụ thuộc với các tháng trong quá khứ hay không, bộ dữ liệu được khảo sát thông qua hai thước đo tự tương quan đến **40 lags** (tương ứng hơn 3 chu kỳ năm):

- **Hàm tự tương quan (ACF)**: Đo lường mức độ tương quan tuyến tính tổng hợp giữa lượng hành khách tháng hiện tại với tháng cách đó $k$ tháng (bao gồm cả tác động trực tiếp lẫn tác động bắc cầu qua các tháng trung gian).

- **Hàm tự tương quan riêng phần (PACF)**: Đo lường tác động trực tiếp thuần túy của tháng cách đó $k$ tháng lên tháng hiện tại sau khi đã loại bỏ ảnh hưởng của các tháng nằm giữa từ $1$ đến $k - 1$.

### 2.1. Biểu đồ ACF – PACF và khoảng tin cậy 95%

Với quy mô mẫu $N = 144$ tháng, khoảng tin cậy **95%** dùng để kiểm định giả thuyết không có tự tương quan được xác định bởi ngưỡng:

$$\pm \frac{1.96}{\sqrt{144}} = \pm 0.1633$$

Mọi hệ số nằm trong dải nền hồng $[-0.1633, +0.1633]$ được xem là dao động ngẫu nhiên không có ý nghĩa thống kê ở mức tin cậy 95%; ngược lại, các cột vượt ra ngoài ngưỡng này chứng minh tồn tại mối phụ thuộc thực chất theo thời gian.

![Biểu đồ ACF và PACF đến 40 độ trễ với khoảng tin cậy 95%](../exercise_1_acf_pacf/02_acf_pacf_40lags.png)

Bảng tổng hợp giá trị ACF và PACF tại các độ trễ đại diện:

| Độ trễ (Lag — tháng) | Hệ số ACF | Vượt ngưỡng 95% (`±0.1633`) | Hệ số PACF | Vượt ngưỡng 95% (`±0.1633`) | Đặc điểm nhận diện trên đồ thị |
|---:|---:|---|---:|---|---|
| **1** | `+0.9480` | Có | `+0.9480` | Có | Cực đại tuyệt đối trên cả ACF và PACF |
| **2** | `+0.8756` | Có | `-0.2294` | Có | Tương quan tổng hợp cao thứ hai; PACF đảo dấu âm có ý nghĩa |
| **3** | `+0.8067` | Có | `+0.0381` | Không | Tác động riêng phần tắt nhanh vào trong vùng `±0.1633` |
| **8** | `+0.6556` | Có | `+0.0900` | Không | Đáy cục bộ đầu tiên trên đường suy giảm ACF |
| **12** | `+0.7604` | Có | `-0.1354` | Không | Đỉnh cục bộ chu kỳ 1 năm (`> Lag 11: 0.7432` và `> Lag 13: 0.7127`) |
| **13** | `+0.7127` | Có | `-0.5397` | Có | Tác động riêng phần âm nổi bật ngay sau mốc tròn 1 năm |
| **24** | `+0.5322` | Có | `+0.0480` | Không | Đỉnh cục bộ chu kỳ 2 năm (`> Lag 23: 0.5171` và `> Lag 25: 0.4940`) |
| **36** | `+0.3370` | Có | `+0.0462` | Không | Đỉnh cục bộ chu kỳ 3 năm (`> Lag 35: 0.3256` và `> Lag 37: 0.3033`) |
| **40** | `+0.1722` | Có | `-0.0883` | Không | Ở độ trễ 40 tháng, ACF vẫn dương và cao hơn ngưỡng `+0.1633` |

### 2.2. Phân tích tự tương quan, xu hướng và tính mùa vụ

Từ biểu đồ và bảng số liệu ở trên, ba đặc tính cốt lõi của chuỗi dữ liệu được xác lập rõ ràng:

1. **Chuỗi có tự tương quan mạnh không? — Có, tự tương quan rất mạnh và kéo dài**:
   - Ngay tại độ trễ đầu tiên, hệ số tự tương quan đạt tới **`+0.9480`**, lớn gấp gần **5.8 lần** biên độ khoảng tin cậy 95% (`±0.1633`).
   - Toàn bộ **40/40 độ trễ trên biểu đồ ACF** đều nằm ngoài vùng không có ý nghĩa thống kê; trên biểu đồ PACF cũng có **6/40 độ trễ** vượt ngưỡng tin cậy 95% (`Lag 1, 2, 9, 10, 11, 13`). Điều này khẳng định dữ liệu có tính phụ thuộc lịch sử cực cao, hoàn toàn không phải biến động ngẫu nhiên rời rạc.
2. **Chuỗi có xu hướng (Trend) không? — Có xu hướng tăng dài hạn rõ rệt**:
   - Trên biểu đồ ACF, các cột hệ số không suy giảm nhanh về 0 mà hạ thấp rất chậm rãi và đều đặn qua nhiều năm, cho thấy chuỗi không dừng quanh một mức trung bình cố định mà bị chi phối mạnh bởi xu hướng tăng trưởng dài hạn.

3. **Chuỗi có tính mùa vụ (Seasonality) không? — Có tính mùa vụ chu kỳ 12 tháng rất rõ**:
   - Quan sát dọc theo đường bao của biểu đồ ACF, thay vì giảm dần theo đường thẳng, các cột ACF uốn lượn theo hình gợn sóng đều đặn: sau khi chạm đáy cục bộ quanh `Lag 8` (`+0.6556`), `Lag 20` (`+0.4416`) và `Lag 32` (`+0.2643`), hệ số tự tương quan bật tăng trở lại tạo thành các **đỉnh cục bộ rõ nét** đúng tại các bội số của 12 tháng gồm **`Lag 12` (`+0.7604`)**, **`Lag 24` (`+0.5322`)** và **`Lag 36` (`+0.3370`)**.

   - Sự lặp lại chính xác sau mỗi 12 độ trễ chứng minh nhu cầu vận chuyển hành khách vận động theo chu kỳ mùa vụ hàng năm ổn định (tháng cao điểm hoặc thấp điểm của năm nay có sự tương đồng mạnh với đúng tháng đó của các năm trước).

4. **Lag nào quan trọng nhất? — Lag 1 và Lag 13**:
   - **`Lag 1`** là độ trễ quan trọng nhất (`ACF(1) = +0.9480`, `PACF(1) = +0.9480`), thể hiện quán tính trực tiếp mạnh nhất từ tháng liền trước lên tháng hiện tại.
   - **`Lag 13`** là độ trễ quan trọng nổi bật kế tiếp: trên PACF, sau khi loại bỏ ảnh hưởng bắc cầu của các tháng trung gian, `PACF(13) = -0.5397` đạt biên độ tuyệt đối lớn thứ hai toàn chuỗi (`|-0.5397| > 0.1633`), phản ánh tác động điều chỉnh trực tiếp mạnh ngay sau mốc chu kỳ 1 năm (`Lag 12`), đồng thời `ACF(13) = +0.7127` vẫn duy trì mức tương quan tổng hợp cao.

## 3. Kiểm tra white noise

### 3.1. Khởi tạo dữ liệu White Noise

Chuỗi **White Noise** đối chứng được tạo bằng cách lấy mẫu ngẫu nhiên độc lập **1.000 điểm** từ phân phối chuẩn tắc (trung bình lý thuyết bằng `0`, độ lệch chuẩn bằng `1`) với hạt giống ngẫu nhiên cố định để đảm bảo tính tái lập. Chuỗi sinh ra có giá trị thực nghiệm gần với lý thuyết (`Mean = -0.0289`, `std = 0.9892`).

![Chuỗi white noise 1000 điểm và phân bố giá trị](../exercise_2_white_noise/01_white_noise_series.png)

### 3.2. Kết quả kiểm tra ACF của White Noise với ngưỡng tin cậy 95%

Với độ dài mẫu $n = 1.000$, khoảng tin cậy 95% để kiểm tra giả thuyết không có tự tương quan là: $\pm \frac{1.96}{\sqrt{1000}} = \pm 0.0620$.

![ACF của white noise với ngưỡng tin cậy 95%](../exercise_2_white_noise/02_white_noise_acf_95ci.png)

Quan sát biểu đồ ACF của chuỗi White Noise qua 40 độ trễ:

- Các cột hệ số tự tương quan dao động nhỏ và ngẫu nhiên quanh đường `0`, không có quy luật tăng hay giảm rõ rệt.
- Có **39/40 độ trễ** nằm gọn trong dải ngưỡng tin cậy 95% (`±0.0620`), chỉ duy nhất **1 độ trễ** (`Lag 1 = +0.0871`) vượt nhẹ ra ngoài ngưỡng. Về mặt xác suất thống kê, ở mức ý nghĩa 5%, một chuỗi nhiễu trắng thuần túy vẫn kỳ vọng có khoảng 2/40 độ trễ vượt ngưỡng do ngẫu nhiên; kiểm định tổng hợp Ljung–Box tại các mốc trễ 10, 20 và 40 đều cho giá trị $p > 0.05$ (`0.33`, `0.14`, `0.56`), xác nhận chuỗi mô phỏng đạt chuẩn **White Noise**.

### 3.3. So sánh ACF giữa White Noise và chuỗi AirPassengers

![So sánh ACF của white noise và AirPassengers](../exercise_2_white_noise/03_acf_comparison_wn_vs_airpassengers.png)

| Tiêu chí đối chiếu | White Noise (`n = 1.000`) | AirPassengers (`n = 144`) |
|---|---:|---:|
| **Ngưỡng tin cậy 95% (±)** | `±0.0620` | `±0.1633` |
| **Số độ trễ vượt ngưỡng (trên 40)** | `1 / 40` | `40 / 40` |
| **Biên độ cực đại \|ACF\|** | `0.0871` (`Lag 1`) | `0.9480` (`Lag 1`) |
| **Giá trị tại các mốc xa (`Lag 12` / `Lag 40`)** | `-0.0074` / `-0.0022` | `+0.7604` / `+0.1722` |

**5 câu mô tả sự khác nhau giữa ACF của White Noise và ACF của chuỗi AirPassengers:**

1. **Về mức độ phụ thuộc lịch sử**: White Noise gần như không có liên kết giữa các quan sát theo thời gian (`max |ACF| = 0.0871`), trái ngược với AirPassengers có tính phụ thuộc rất mạnh từ quá khứ gần (`ACF(1) = 0.9480`).
2. **Về ý nghĩa thống kê tổng thể**: Sai lệch của White Noise chỉ là dao động ngẫu nhiên không có ý nghĩa (`1/40` độ trễ vượt nhẹ ngưỡng `±0.0620`), trong khi mọi độ trễ của AirPassengers đều mang tín hiệu thực chất (`40/40` vượt `±0.1633`).
3. **Về tính dừng và xu hướng**: White Noise giữ trạng thái dừng nên tự tương quan triệt tiêu ngay từ đầu, còn AirPassengers bị chi phối bởi xu hướng tăng dài hạn khiến tự tương quan suy giảm rất chậm (`ACF(40) = +0.1722`).
4. **Về quy luật chu kỳ**: White Noise biến động hỗn loạn không có cấu trúc lặp, trong khi AirPassengers thể hiện nhịp mùa vụ 12 tháng rõ nét qua các đỉnh bật lại đều đặn (`Lag 12 = +0.7604`, `Lag 24 = +0.5322`).
5. **Về giá trị dự báo**: Quá khứ của White Noise không chứa thông tin để dự đoán tương lai, còn AirPassengers sở hữu cấu trúc xu hướng và mùa vụ bền vững nên hoàn toàn phù hợp để xây dựng mô hình dự báo.

## 4. Phân rã chuỗi

Sử dụng chuỗi dữ liệu theo tháng `AirPassengers` (chu kỳ mùa vụ 12 tháng) để tách thành **4 thành phần**: chuỗi quan sát (**Observed**), xu hướng (**Trend**), mùa vụ (**Seasonal**) và phần dư (**Residual**). Do biểu đồ đường cho thấy biên độ mùa vụ phụ thuộc trực tiếp vào xu hướng chung của toàn chuỗi (`5.27` lần từ 1949 đến 1960), chuỗi được phân rã bằng hai phương pháp phù hợp với cấu trúc nhân: **STL trên thang log (`stl_log`)** và **Classical Decomposition** (mô hình nhân).

### 4.1. Phân rã 4 thành phần bằng STL (trên log) và Classical Decomposition (phép nhân)

![Phân rã 4 thành phần bằng phương pháp STL trên log(AirPassengers)](../exercise_3_decomposition/01_stl_decomposition.png)

![Phân rã 4 thành phần bằng phương pháp Classical Multiplicative Decomposition](../exercise_3_decomposition/02_classical_decomposition.png)

Cả hai biểu đồ đều tách rõ động lực nền của chuỗi: đường **Trend** đi lên mượt mà theo thời gian, thành phần **Seasonal** dao động lặp lại ổn định mỗi 12 tháng, còn **Residual** tập trung quanh mức cân bằng (`0` với STL trên log và `1.0` với Classical nhân). Điểm khác biệt trực quan là STL trên log đưa hiệu ứng nhân về dạng cộng để ổn định phương sai và giữ nguyên đủ 144 điểm ở hai đầu chuỗi, trong khi Classical nhân giữ đơn vị gốc nhưng cố định hệ số mùa vụ qua các năm và bị khuyết 12 điểm ở hai biên của Trend và Residual.

### 4.2. Đánh giá xu hướng, độ mạnh mùa vụ và kiểm tra phần dư

![Đối chiếu phần dư và ACF phần dư giữa STL (log) và Classical Decomposition](../exercise_3_decomposition/03_residual_diagnostics.png)

| Tiêu chí đánh giá | STL (log) | Classical (Multiplicative) |
|---|---:|---:|
| **Độ mạnh xu hướng** | `0.9961` | `0.9927` |
| **Độ mạnh mùa vụ** | `0.9593` | `0.9337` |
| **Số độ trễ ACF phần dư vượt ngưỡng 95% (trên 40)** | `4 / 40` | `15 / 40` |
| **Kiểm định Ljung–Box trên phần dư (`p`-value lag 40)** | `0.0017` (`< 0.05`) | `< 0.0001` (`< 0.05`) |

Từ các biểu đồ và chỉ số đối chiếu trên, ba câu hỏi trọng tâm được kết luận ngắn gọn như sau:

1. **Xu hướng tăng hay giảm? — Tăng mạnh, đơn điệu và bền vững**: Thành phần Trend ở cả hai phương pháp đều đi lên liên tục suốt 12 năm với độ mạnh gần mức tuyệt đối (`0.9961` trên STL log và `0.9927` trên Classical), tăng khoảng `3.75` đến `4.03` lần từ đầu đến cuối giai đoạn (`4.7985` lên `6.1925` trên thang log ở STL, và `126.79` lên `475.04` trên Classical).
2. **Mùa vụ mạnh hay yếu? — Rất mạnh và mang tính nhân theo xu hướng**: Độ mạnh mùa vụ đạt rất cao (`0.9593` ở STL log và `0.9337` ở Classical), với nhịp đỉnh cao điểm rơi cố định vào Tháng 7 (`+22.66%` so với xu hướng) và đáy vào Tháng 11 (`-19.88%`); biên độ dao động mùa vụ nội năm trên chuỗi gốc phình to `5.27` lần (`44.0` năm 1949 lên `232.0` năm 1960), khẳng định mùa vụ phụ thuộc trực tiếp vào mức xu hướng.
3. **Residual có giống white noise không? — Chưa hoàn toàn giống white noise**:
   - **STL (`log`)** ổn định được phương sai phần dư (`std = 0.0265`) và loại bỏ sạch thành phần mùa vụ (`ACF(12) = -0.1336`), chỉ còn `4/40` độ trễ vượt ngưỡng 95%, nhưng vẫn sót tự tương quan ngắn hạn (`ACF(1) = +0.3747`, Ljung–Box `p = 0.0017 < 0.05`).
   - **Classical (`multiplicative`)** cho phần dư khác xa white noise hơn hẳn (`15/40` độ trễ vượt ngưỡng, Ljung–Box `p < 0.0001`) do vẫn sót cấu trúc mùa vụ tại các bội số của 12 (`ACF(12) = +0.2939`, `ACF(24) = +0.2201`).
   - Như vậy, STL trên log sạch hơn Classical rõ rệt, song phần dư sau phân rã vẫn chứa một phần tương quan ngắn hạn nên **chưa đạt trạng thái white noise thuần túy**.

## 5. Vấn đề chất lượng dữ liệu

### 5.1. Giả lập dữ liệu khuyết (NaN) và các phương pháp xử lý

Do chuỗi `AirPassengers` gốc hoàn toàn sạch (`0` giá trị khuyết), để kiểm định khả năng phục hồi dữ liệu thiếu, ta tiến hành **giả lập dữ liệu khuyết có kiểm soát** trên bản sao của chuỗi:
- **Cách giả lập `NaN`**: Che ngẫu nhiên **12/144 quan sát (`8.33%`)** trải đều trên nhiều giai đoạn của chuỗi (từ 1950 đến 1960), đồng thời giữ nguyên điểm đầu tiên và điểm cuối cùng nhằm đảm bảo mọi phương pháp đều có điểm neo hợp lệ ở hai biên. Các vị trí bị che được lưu làm chuẩn đối chiếu (*ground truth*) để đo sai số khôi phục chính xác.

![Chuỗi gốc và 12 vị trí giả lập dữ liệu khuyết](../exercise_4_data_quality/01_original_and_missing_series.png)

Hai phương pháp điền khuyết được áp dụng và đối chiếu trên cùng 12 vị trí bị khuyết:
1. **Forward-fill**: Lấy giá trị hợp lệ liền trước gần nhất kéo sang để lấp đầy vị trí bị khuyết; chỉ sử dụng thông tin quá khứ.
2. **Interpolation (nội suy tuyến tính theo thời gian)**: Nối thẳng giữa hai giá trị hợp lệ liền kề trước và sau khoảng trống theo đúng khoảng cách thời gian.

### 5.2. So sánh chuỗi thật với chuỗi sau xử lý và lựa chọn phương pháp phù hợp nhất

![Đối chiếu chuỗi thật với chuỗi sau xử lý bằng Forward-fill và Interpolation](../exercise_4_data_quality/02_imputation_comparison.png)

![So sánh sai số MAE và RMSE giữa Forward-fill và Interpolation](../exercise_4_data_quality/03_imputation_error_comparison.png)

| Phương pháp xử lý `NaN` | Tỷ lệ khôi phục | Sai số tuyệt đối trung bình (`MAE`) | Sai số căn bậc hai trung bình (`RMSE`) | Đặc điểm khi đối chiếu với chuỗi thật |
|---|---:|---:|---:|---|
| **Forward-fill** | `12/12` (`100%`) | `19.50` | `27.32` | Tạo đoạn nằm ngang (bậc thang), trễ nhịp tại các tháng tăng/giảm mạnh (như năm 1960) |
| **Interpolation** | `12/12` (`100%`) | `16.56` | `21.09` | Bám sát độ dốc xu hướng và nhịp lên–xuống giữa hai tháng lân cận |

**Kết luận phương pháp phù hợp nhất trong xử lý `NaN`:**
- **Interpolation là phương pháp phù hợp nhất** để khôi phục dữ liệu khuyết trên chuỗi `AirPassengers` phục vụ phân tích lịch sử và chuẩn bị dữ liệu đầu vào: sai số giảm rõ rệt so với Forward-fill (**`MAE` thấp hơn `15.1%` và `RMSE` thấp hơn `22.8%`**), hạn chế hiện tượng gãy khúc bậc thang ở những vùng chuỗi có độ dốc xu hướng và biên độ mùa vụ lớn.
- Tuy nhiên, nếu áp dụng vào **hệ thống dự báo trực tuyến theo thời gian thực** (nơi chưa có dữ liệu tương lai ở phía sau khoảng trống), **Forward-fill** vẫn là lựa chọn an toàn hơn vì đảm bảo tính nhân quả và không gây rò rỉ thông tin tương lai.

### 5.3. Phát hiện và xử lý điểm ngoại lệ

Bên cạnh dữ liệu khuyết, chất lượng chuỗi còn được kiểm tra dưới góc độ điểm dị biệt thông qua **thống kê trượt 12 tháng** (*Rolling mean/variance*) và **Z-score** (ngưỡng `±2.5`):
- Trên chuỗi gốc sạch, phương sai trượt tăng mạnh từ `188.24` lên `6043.06` và `Z-score` toàn cục gắn cờ 2 điểm cao ở mùa hè năm 1960 (`1960-07`, `1960-08`); đây thực chất là đỉnh mùa vụ cộng hưởng xu hướng tăng chứ không phải lỗi dữ liệu.
- Khi thử nghiệm tiêm thêm **3 điểm dị biệt nhân tạo** biên độ `5.0` độ lệch chuẩn (tại `1953-10`, `1954-12`, `1956-09`), cả phương pháp trượt lẫn `Z-score` đều **phát hiện chính xác `3/3` điểm bất thường**; sau bước làm sạch các điểm bị gắn cờ bằng nội suy nội bộ, sai số `MAE` so với chuỗi gốc giảm từ **`12.50` xuống còn `0.82`**.

![Phát hiện điểm ngoại lệ bằng thống kê trượt và Z-score](../exercise_4_data_quality/05_outlier_detection.png)

![Đối chiếu chuỗi trước và sau khi xử lý điểm ngoại lệ](../exercise_4_data_quality/06_before_after_treatment.png)

## 6. Ý nghĩa trực quan hóa

### 6.1. Các biểu đồ trực quan hóa và insight rút ra

**1. Biểu đồ đường toàn bộ chuỗi (`Line Chart`)**

![Biểu đồ đường toàn bộ chuỗi AirPassengers](../exercise_5_visualization/01_full_timeseries_line.png)

- **Insight rút ra**: Đường biểu diễn đi lên đều đặn xuyên suốt giai đoạn 1949–1960 kèm các nhịp răng cưa lặp lại hằng năm (`104` tại `1949-11` lên `622` tại `1960-07`). Đáng chú ý, khoảng cách giữa đỉnh và đáy mỗi năm nới rộng dần theo thời gian, cho thấy độ biến động của lưu lượng hành khách tăng tỷ lệ thuận với quy mô tăng trưởng.

**2. Biểu đồ trung bình trượt và độ lệch chuẩn trượt (`window = 12`)**

![Rolling mean và rolling std với cửa sổ 12 tháng](../exercise_5_visualization/02_rolling_mean_std_w12.png)

- **Insight rút ra**:
  - Đường trung bình trượt 12 tháng loại bỏ hoàn toàn dao động mùa vụ và vạch ra xu hướng tăng trưởng gần như đơn điệu (`126.67` lên `476.17`, gấp `3.76` lần).
  - Đường độ lệch chuẩn trượt tăng mạnh từ `13.72` lên `77.74` (đỉnh `84.62`), cung cấp bằng chứng trực quan rõ ràng về hiện tượng **phương sai tăng theo mức xu hướng** (*heteroscedasticity*), khẳng định chuỗi mang cấu trúc nhân thay vì cộng tính thuần túy.

**3. Biểu đồ mùa vụ theo tháng (`Seasonal Plot`)**

![Biểu đồ mùa vụ theo tháng qua từng năm](../exercise_5_visualization/03_monthly_seasonal_plot.png)

- **Insight rút ra**: Các đường biểu diễn của 12 năm xếp lớp giữ nguyên cùng một hình dáng (pha mùa vụ ổn định) nhưng xòe rộng dần ra (fan out) theo thời gian: khoảng cách giữa đường năm sau và năm trước mở rộng dần vì phương sai tăng theo mức (tính chất nhân) của chuỗi. Nhu cầu bay bùng nổ vào **Tháng 6–Tháng 8** (đỉnh cao nhất Tháng 7) và chùng xuống rõ rệt vào **Tháng 11 và Tháng 2**.

**4. Bản đồ nhiệt mùa vụ (`Heatmap month × year`)**

![Bản đồ nhiệt mùa vụ theo tháng và năm](../exercise_5_visualization/04_seasonality_heatmap_month_year.png)

- **Insight rút ra**: Dải màu chuyển dần từ vàng nhạt sang đỏ sẫm theo chiều dọc (1949 → 1960) phản ánh đà tăng trưởng liên tục qua từng năm, đồng thời theo chiều ngang luôn nổi bật dải màu đậm nhất tập trung cố định tại cột **Tháng 7–Tháng 8** (đậm nhất ở `1960-07` và `1960-08`).

### 6.2. Kết luận tổng hợp từ trực quan hóa

- **Xu hướng chung**: Tăng trưởng mạnh, liên tục và ổn định suốt 12 năm; trung bình năm tăng `3.76` lần (`126.67` lên `476.17`), đi kèm độ biến động ngày càng mở rộng theo quy mô chuỗi.
- **Các mùa vụ nổi bật**: Chu kỳ 12 tháng rất nhất quán qua mọi năm với mùa cao điểm du lịch hè rơi vào **Tháng 7** (trung bình `351.33`) và **Tháng 8**, còn mùa thấp điểm rơi vào **Tháng 11** (trung bình `232.83`, biên độ đỉnh/đáy đạt `1.51` lần).
- **Bất thường (nếu có)**: Không ghi nhận điểm đứt gãy cấu trúc hay lỗi dữ liệu; 2 điểm vượt ngưỡng `Z-score` toàn cục (`1960-07` và `1960-08`) thực chất là kết quả tự nhiên khi đỉnh mùa vụ hè cộng hưởng với mức nền xu hướng cao nhất vào năm cuối.

## 7. Kết luận

### 7.1. Trả lời câu hỏi nghiệp vụ

Từ toàn bộ kết quả phân tích ở 6 phần trên, câu trả lời cho câu hỏi nghiệp vụ đặt ra ban đầu là: **CÓ — Tập dữ liệu `AirPassengers` hoàn toàn phù hợp và có nền tảng cấu trúc rất tốt để sử dụng cho bài toán dự báo tổng số hành khách hàng tháng trong 12 tháng tiếp theo.**

Kết luận này được bảo chứng đồng thời bởi 4 trụ cột bằng chứng thực nghiệm:

| Cơ sở đánh giá | Bằng chứng tổng hợp từ Báo cáo (Mục 1–6) | Ý nghĩa đối với bài toán dự báo 12 tháng |
|---|---|---|
| **Chất lượng & độ toàn vẹn dữ liệu** | `144` tháng liên tục (`1949-01` → `1960-12`), `0` giá trị khuyết, `0` mốc trùng lặp, `0` ngoại lệ lỗi dữ liệu (`IQR`); phương pháp `Interpolation` khôi phục khoảng trống tốt nhất (`MAE = 16.56`) nếu phát sinh thiếu hụt. | Dữ liệu sạch, đều đặn trên trục thời gian hàng tháng, không cần loại bỏ hay chỉnh sửa bất thường sai lệch nào trước khi mô hình hóa. |
| **Tín hiệu tự tương quan vượt trội** | `ACF(1) = PACF(1) = +0.9480`; `40/40` độ trễ ACF vượt ngưỡng tin cậy 95% (`±0.1633`), hai độ trễ trọng tâm `Lag 1` (`+0.9480`) và `Lag 13` (`PACF(13) = -0.5397`, `ACF(13) = +0.7127`) chi phối mạnh mẽ động lực liên tháng và điều chỉnh sau chu kỳ năm. | Quá khứ chứa lượng thông tin dự báo rất lớn cho giá trị tương lai trong ngắn hạn và trung hạn. |
| **Khác biệt bản chất với White Noise** | Khác biệt hoàn toàn so với chuỗi White Noise đối chứng (`1/40` vượt ngưỡng, Ljung–Box `p > 0.05`). | Loại bỏ rủi ro chuỗi biến động ngẫu nhiên không thể dự đoán; mô hình có cấu trúc thực chất để học và ngoại suy. |
| **Xu hướng & mùa vụ 12 tháng bền vững** | Xu hướng tăng đơn điệu (`Trend Strength = 0.9961` trên STL log, trung bình năm tăng `3.76` lần); mùa vụ chu kỳ 12 tháng cực mạnh (`Seasonal Strength = 0.9593`), đỉnh cố định Tháng 7–8 và đáy Tháng 11, Tháng 2. | Khung thời gian dự báo **12 tháng tiếp theo** trùng khớp đúng 1 chu kỳ mùa vụ hoàn chỉnh, giúp mô hình nắm bắt chính xác cả đà tăng trưởng lẫn nhịp lên–xuống theo từng tháng trong năm. |

### 7.2. Lưu ý kỹ thuật khi triển khai dự báo 12 tháng tiếp theo

- **Ổn định phương sai trước khi mô hình hóa**: chuỗi có phương sai tăng theo mức (nhân tính), nên biến đổi `log` trước khi fit mô hình để tránh phần dư phình to ở giai đoạn cuối (xem kết luận §4.2: phần dư STL loe rộng dần 1957–1960).
- **Mô hình đề xuất**: `SARIMA(log(y), order=(p,1,q), seasonal_order=(P,1,Q,12))` sau khi khử trend bằng sai phân và khử mùa vụ bằng sai phân mùa vụ 12; hoặc STL + mô hình phần dư nếu ưu tiên tính diễn giải.
- **Chọn (p,q,P,Q)**: đọc lại ACF/PACF sau khi sai phân (đừng đọc trên chuỗi gốc vì trend chi phối), và dùng tiêu chí AIC/BIC để so sánh.
- **Khoảng tin cậy**: ngưỡng `±0.1633` chỉ dùng cho chuỗi gốc 144 điểm; sau khi sai phân, ngưỡng 95% vẫn là `±1.96/√144` nhưng ACF cần được đọc lại trên chuỗi mới.
- **Phương sai của dự báo 12 bước**: sai số dự báo tích lũy qua các bước (đặc biệt khi có sai phân và sai phân mùa vụ), nên khoảng tin cậy ở tháng 12 sẽ rộng hơn đáng kể so với tháng 1.
- **Kiểm chứng ngoài mẫu**: giữ lại ít nhất 12 tháng cuối làm hold-out (backtesting) và đánh giá MAE/RMSE/MASE trước khi tin tưởng dự báo 12 tháng tiếp theo; không dùng Interpolation cho dữ liệu tương lai (rò rỉ thông tin).
- **Phần dư phải gần white noise**: nếu Ljung–Box trên phần dư vẫn có p < 0.05 (như hiện tại với STL), mô hình chưa khai thác hết cấu trúc và các khoảng tin cậy dự báo sẽ bị đánh giá thấp.
