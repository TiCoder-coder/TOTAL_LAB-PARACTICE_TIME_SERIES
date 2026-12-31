# Architecture Decision Records — Time Series Project

- **Motivation/Background**: Các quyết định kiến trúc của project (phân tầng config/src/notebook/results, sở hữu kiểm thử, bất biến dữ liệu thô) cần được ghi lại để không chỉ tồn tại trong lịch sử chat.
- **Purpose**: Ghi lại các quyết định kiến trúc kèm bối cảnh, lý do, hệ quả và bằng chứng nguồn để implementer và reviewer tra cứu độc lập.
- **Overview Pipeline**: Tổng hợp từ source thực tế `src/lab/lab_1/`, [architecture_rule.md](../../rule_for_human&AI/architecture_rule/architecture_rule.md) và [LAB1-PLAN.MD](../../plan/plan_overview/lab1/LAB1-PLAN.MD).
- **Detailed Plan**: §1 Phạm vi và quy ước; §2 Danh mục ADR; §3 Quy trình cập nhật; §4 Tài liệu tham khảo.
- **References**: [architecture_rule.md](../../rule_for_human&AI/architecture_rule/architecture_rule.md), [flow_to_code_architecture.md](../../rule_for_human&AI/architecture_rule/flow_to_code_architecture.md)
- **Created**: 2026-12-11T18:20:00+07:00
- **Last Updated**: 2026-12-11T18:20:00+07:00

---

[STATUS: ACTIVE]

## 1. PHẠM VI VÀ QUY ƯỚC

Mỗi ADR ghi nhận một quyết định kiến trúc có tác động lâu dài đến cấu trúc source, hướng phụ thuộc hoặc trách nhiệm sở hữu.

| Quy ước | Nội dung |
|---|---|
| **Bắt buộc** | Mỗi ADR có đủ: Context, Decision, Rationale, Consequences, Trade-offs, Source Evidence, Implementation Status. |
| **Số hiệu** | `ADR-NNN` liên tục, không tái sử dụng số đã dùng. |
| **Trạng thái** | `APPROVED`, `PENDING_OWNER_CONFIRMATION`, `SUPERSEDED`. Không tự ghi `APPROVED` cho quyết định chưa có Owner approval. |
| **Lịch sử** | ADR bị thay thế được giữ lại và chuyển sang `SUPERSEDED`, không bị xóa. |

## 2. DANH MỤC ADR

| ADR | Tiêu đề | Trạng thái |
|---|---|---|
| [ADR-001](ADR-001-centralized-yaml-config.md) | Centralized YAML Configuration | PENDING_OWNER_CONFIRMATION |
| [ADR-002](ADR-002-src-infrastructure-vs-notebook-presentation.md) | SRC Infrastructure vs Notebook Presentation | PENDING_OWNER_CONFIRMATION |
| [ADR-003](ADR-003-results-artifact-contract.md) | Results Artifact Contract | PENDING_OWNER_CONFIRMATION |
| [ADR-004](ADR-004-four-tier-test-ownership.md) | Four-Tier Test Ownership | PENDING_OWNER_CONFIRMATION |
| [ADR-005](ADR-005-cache-first-raw-data-immutability.md) | Cache-First Raw Data Immutability | PENDING_OWNER_CONFIRMATION |
| [ADR-006](ADR-006-governance-signature-preservation.md) | Governance Signature Preservation | PENDING_OWNER_CONFIRMATION |

## 3. QUY TRÌNH CẬP NHẬT

1. Đọc ADR hiện hành liên quan trước khi đề xuất thay đổi kiến trúc.
2. Ghi quyết định mới dưới số kế tiếp; không sửa nội dung ADR đã ban hành để phản ánh trạng thái mới.
3. Khi một quyết định bị thay thế, tạo ADR mới và đánh dấu ADR cũ là `SUPERSEDED` với liên kết trỏ tới ADR mới.
4. Mọi ADR phải có `Source Evidence` trỏ tới tài liệu hoặc source thực tế trong repository.

## 4. TÀI LIỆU THAM KHẢO

- [architecture_rule.md](../../rule_for_human&AI/architecture_rule/architecture_rule.md)
- [flow_to_code_architecture.md](../../rule_for_human&AI/architecture_rule/flow_to_code_architecture.md)
- [Architecture README](../README.md)
