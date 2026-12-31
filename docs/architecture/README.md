# Architecture — Time Series Coursework & Lab Practice

- **Motivation/Background**: Bộ tài liệu kiến trúc cũ được thừa kế từ `UAV_DATA_PIPELINE` và mô tả một pipeline gán nhãn drone không tồn tại trong repo này; cần bản as-built đúng với project time-series để reviewer và maintainer tra cứu độc lập.
- **Purpose**: Mô tả kiến trúc đang thực sự tồn tại trong source tại thời điểm hiện tại, kèm quy tắc phụ thuộc và liên kết tới tài liệu quản trị.
- **Overview Pipeline**: Đọc source thực tế của `src/lab/lab_1/`, đối chiếu [architecture_rule.md](../rule_for_human&AI/architecture_rule/architecture_rule.md), sau đó mô tả trạng thái as-built.
- **Detailed Plan**: §1 Phạm vi; §2 Tài liệu trong thư mục này; §3 Tổng quan ranh giới; §4 Quy tắc phụ thuộc; §5 Tài liệu liên quan.
- **References**: [ADR index](adr/README.md), [architecture_rule.md](../rule_for_human&AI/architecture_rule/architecture_rule.md), [flow_to_code_architecture.md](../rule_for_human&AI/architecture_rule/flow_to_code_architecture.md)
- **Created**: 2026-12-11T18:20:00+07:00
- **Last Updated**: 2026-12-11T18:20:00+07:00

---

[STATUS: ACTIVE]

## 1. PHẠM VI

Tài liệu trong thư mục này mô tả **kiến trúc đang được xây dựng** của project `TOTAL_LAB-PARACTICE_TIME_SERIES`. Đây là tài liệu động: được cập nhật khi source thay đổi.

Tài liệu lịch sử và thiết kế không nằm ở đây:

| Tài liệu | Vị trí | Vai trò |
|---|---|---|
| Quy tắc kiến trúc | [architecture_rule.md](../rule_for_human&AI/architecture_rule/architecture_rule.md) | Governance bắt buộc |
| Bản đồ flow → code | [flow_to_code_architecture.md](../rule_for_human&AI/architecture_rule/flow_to_code_architecture.md) | Traceability |
| Quy tắc thực thi | [rule_code.md](../rule_for_human&AI/rule_code/rule_code.md) | 136 rules |
| Quy tắc cộng tác | [working_rule.md](../rule_for_human&AI/working_rule_between_human&Agent/working_rule.md) | Human × AI governance |

## 2. TÀI LIỆU TRONG THƯ MỤC NÀY

| Tài liệu | Nội dung |
|---|---|
| [README.md](README.md) | Trang này — phạm vi, ranh giới, quy tắc phụ thuộc |
| [adr/README.md](adr/README.md) | Architecture Decision Records index |

## 3. TỔNG QUAN RANH GIỚI

Workstream gồm các thư mục nghiệp vụ:

```text
src/coursework/     Tài liệu & bài tập môn học
src/lab/            Thực hành lab (lab_1 .. lab_4)
src/presentation/   Tài liệu trình bày
libs/shared/        Component tái sử dụng giữa các project
docs/               Bộ nhớ dự án đang tiến hóa
tests/              Nơi discovery test tập trung
```

`src/lab/lab_1/` là lab tham chiếu đầy đủ:

```text
config/    Nguồn tham số duy nhất
src/       Thư viện hạ tầng tái sử dụng
notebook/  Lớp trình bày mỏng từng bài tập
results/   Artifact chuẩn hóa
__tests__/ Kiểm thử 4 tầng
```

## 4. QUY TẮC PHỤ THUỘC

```text
config  ->  src  ->  notebook  ->  results
                                  |
                          __tests__ (kiểm chứng 4 tầng)
```

Quy tắc chi tiết nằm tại [architecture_rule.md §2.2](../rule_for_human&AI/architecture_rule/architecture_rule.md).

## 5. TÀI LIỆU LIÊN QUAN

- [ADR index](adr/README.md)
- [architecture_rule.md](../rule_for_human&AI/architecture_rule/architecture_rule.md)
- [flow_to_code_architecture.md](../rule_for_human&AI/architecture_rule/flow_to_code_architecture.md)
- [src/lab/lab_1/README.md](../../src/lab/lab_1/README.md)
