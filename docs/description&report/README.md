# DESCRIPTION & REPORT — TÀI LIỆU MÔ TẢ VÀ BÁO CÁO

- **Motivation/Background**: Tài liệu mô tả dữ liệu, kiểm định và slide báo cáo trước đây nằm rải trong `lab1/` … `lab4/`; từ nay tách theo vai trò để slide thuyết trình topic không lẫn với báo cáo bài tập.
- **Purpose**: Chỉ ra thư mục nào chứa gì: `labs/` cho tài liệu và slide của từng Lab (bài tập), `presentations/` cho slide thuyết trình chủ đề.
- **Overview Pipeline**: `labs/labN/` giữ nguyên các tài liệu cũ và thêm slide HTML của Lab N dựng từ báo cáo; `presentations/presentationN/` chứa slide HTML của buổi thuyết trình chủ đề N.
- **Detailed Plan**: §1 Cấu trúc; §2 Cách mở slide; §3 Nguồn số liệu của slide.
- **References**: [`../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD`](../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD), [`../../src/presentation/presentation_1/README.md`](../../src/presentation/presentation_1/README.md).
- **Created**: 2026-12-14T23:30:00+07:00
- **Last Updated**: 2026-12-30T17:30:00+07:00

`[STATUS: ACTIVE]`

## 1. Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| [`labs/lab1/`](labs/lab1/) | [`DATA_DESCRIPTION.md`](labs/lab1/DATA_DESCRIPTION.md), [`ENV_SETUP_GUIDE.md`](labs/lab1/ENV_SETUP_GUIDE.md), [`CODE_BASE_AUDIT.md`](labs/lab1/CODE_BASE_AUDIT.md) và slide [`TIME_SERIES_LAB1_REPORT.html`](labs/lab1/TIME_SERIES_LAB1_REPORT.html) |
| [`labs/lab2/`](labs/lab2/) | [`CODE_BASE_AUDIT.md`](labs/lab2/CODE_BASE_AUDIT.md) và slide [`TIME_SERIES_LAB2_REPORT.html`](labs/lab2/TIME_SERIES_LAB2_REPORT.html) |
| [`labs/lab3/`](labs/lab3/), [`labs/lab4/`](labs/lab4/) | Chỗ giữ trống (`.gitkeep`), chưa có tài liệu |
| [`presentations/presentation1/`](presentations/presentation1/) | Slide [`TIME_SERIES_LSTM_TRANSFORMER_PRESENTATION.html`](presentations/presentation1/TIME_SERIES_LSTM_TRANSFORMER_PRESENTATION.html): chủ đề "Deep Learning cho dự báo chuỗi thời gian: LSTM và Transformer" |

## 2. Cách mở slide

Mở file `.html` bằng trình duyệt (không cần máy chủ). Phím mũi tên phải hoặc Space để tiến một bước, mũi tên trái để lùi, `O` xem tổng quan, `N` xem ghi chú diễn giả, `F` toàn màn hình, `H` ẩn/hiện thanh công cụ, `R` phát lại, `P` tạm dừng, `M` bật/tắt chuyển động, `Home`/`End` về slide đầu/cuối. `?` mở bảng trợ giúp (cũng có nút `?` trên thanh công cụ), `L` đổi ngôn ngữ Việt/Anh, `T` đổi giao diện sáng/tối; lựa chọn được lưu bằng localStorage của trình duyệt. Mỗi file là một trang độc lập, chứa sẵn CSS, script và biểu đồ SVG.

## 3. Nguồn số liệu của slide

- **Slide Lab 1** (18 slide): nội dung và số liệu lấy từ [`LAB1-REPORT.MD`](../../src/lab/lab_1/results/exercise_6_final_report/LAB1-REPORT.MD). Biểu đồ được vẽ lại thành SVG từ các CSV/JSON trong [`src/lab/lab_1/results/`](../../src/lab/lab_1/results/) và [`AirPassengers_clean.csv`](../../src/lab/lab_1/data/processed/AirPassengers_clean.csv), không nhúng ảnh PNG của báo cáo.
- **Slide Lab 2** (21 slide): nguồn là [`LAB2-REPORT.MD`](../../src/lab/lab_2/results/exercise_7_final_report/LAB2-REPORT.MD) và [`src/lab/lab_2/results/`](../../src/lab/lab_2/results/).
- **Slide Presentation 1** (13 slide): slide 1–10 và 13 giữ nguyên bản gốc do nhóm cung cấp; slide 11–12 (demo) điền từ [`results/part_1_lstm_transformer/`](../../src/presentation/presentation_1/results/part_1_lstm_transformer/) của Presentation 1: MAE trung bình ± độ lệch chuẩn qua 5 seed, một origin kiểm thử, có nêu giới hạn.
