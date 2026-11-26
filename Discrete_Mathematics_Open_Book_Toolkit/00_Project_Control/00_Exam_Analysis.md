# Phân tích đề thi cũ (Exam Analysis) {#exam-analysis}

**Dữ liệu:** 2 đề (ảnh chụp người dùng cung cấp ngày 2026-11-26).

| Mã | Đề | Học phần | Thời gian | Ghi chú |
|---|---|---|---|---|
| S6 | Đề số 01, HK I 2017–2018, ĐH Sài Gòn, lớp DCT1171 | *Toán rời rạc*, mã 841102 | 90 phút | **"Sinh viên không được sử dụng tài liệu"** |
| S7 | Đề số 2, HK I 2023–2024, ĐH Sài Gòn, đại học chính quy | *Cấu trúc rời rạc*, mã 841403 | 90 phút | **"Sinh viên KHÔNG sử dụng tài liệu"** |

> **[CONFLICT] CON-07 — quan trọng:** cả hai đề là **thi đóng (không dùng tài liệu)**, trái với giả định open-book của spec S0. Nếu kỳ thi của bạn cũng như vậy, bộ tài liệu này dùng để **ôn tập** (học thuộc phần Tra cứu nhanh, luyện ví dụ), không mang vào phòng thi được. Cần xác nhận quy chế kỳ thi của bạn.

## Cấu trúc đề: cả hai đề cùng khung 5 câu

| Câu | S6 (2017–18) | Điểm | Dạng | S7 (2023–24) | Điểm | Dạng |
|---|---|---|---|---|---|---|
| 1 | a. Chứng minh tương đương logic | 1,0 | [LOG-03](#LOG-03) → [LOG-03-E03](#LOG-03-E03) | a. Mô hình hóa suy luận lời văn | 1,0 | [LOG-04](#LOG-04) → [LOG-04-E05](#LOG-04-E05) |
| | b. Chứng minh hằng đúng bằng quy tắc suy luận | 1,0 | [LOG-04](#LOG-04) → [LOG-04-E04](#LOG-04-E04) | b. Chứng minh kết luận | 1,0 | [LOG-04-E05](#LOG-04-E05) |
| 2 | a, b. Số tập con 6 phần tử; phần tử bé nhất là 4 | 1,5 | [CNT-04](#CNT-04) → [CNT-04-E02](#CNT-04-E02) | a, b. Số tập con 4 phần tử; phần tử bé nhất là 3 | 2,0 | [CNT-04](#CNT-04) → [CNT-04-E03](#CNT-04-E03) |
| | c. Chứng minh số tập con là $2^n$ | 1,0 | [SET-02](#SET-02) → [SET-02-E02](#SET-02-E02) | | | |
| 3 | a. Giải $a_n=a_{n-2}/4$ | 1,0 | [REC-02](#REC-02) → [REC-02-E04](#REC-02-E04) | a. Giải $a_n=2a_{n-1}$ | 1,0 | [REC-02](#REC-02) → [REC-02-E05](#REC-02-E05) |
| | b. Lập hệ thức: xâu nhị phân chứa "00" | 1,0 | [REC-01](#REC-01) → [REC-01-E04](#REC-01-E04) | b. Lập hệ thức: số tập con | 1,0 | [REC-01](#REC-01) → [REC-01-E05](#REC-01-E05) |
| 4 | a. Chứng minh "\|" là thứ tự trên $\mathbb Z^+$ | 1,0 | [POS-01](#POS-01) → [POS-01-E02](#POS-01-E02) | a. Chứng minh "$\subseteq$" là thứ tự trên $\wp(X)$ | 1,0 | [POS-01-E02](#POS-01-E02) |
| | b. min, max, inf, sup | 1,5 | [POS-04](#POS-04) → [POS-04-E02](#POS-04-E02) | b. nhỏ nhất, lớn nhất, inf, sup | 1,0 | [POS-04](#POS-04) → [POS-04-E03](#POS-04-E03) |
| 5 | Chứng minh trong đại số Bool từ tiên đề | 1,0 | [BOO-05](#BOO-05) → [BOO-05-E01](#BOO-05-E01) | Karnaugh tối tiểu | 2,0 | [BOO-03](#BOO-03) → [BOO-03-E06](#BOO-03-E06) |

## Điểm theo chương

| Chương | S6 | S7 | Nhận xét |
|---|---|---|---|
| I. Cơ sở logic | 2,0 (+1,0 tập hợp ở C2c) | 2,0 | Luôn có: tương đương và/hoặc suy luận |
| II. Phép đếm + hệ thức đệ qui | 2,5 + 2,0 | 2,0 + 2,0 | Luôn có: đếm tập con; giải hệ thức **thuần nhất**; lập hệ thức |
| III. Quan hệ (thứ tự) | 2,5 | 2,0 | Luôn có: chứng minh thứ tự + min/max/inf/sup |
| IV. Đại số Bool | 1,0 | 2,0 | Chứng minh tiên đề **hoặc** Karnaugh |
| V. Đồ thị | **0** | **0** | Không xuất hiện ở cả 2 đề |

## Kết luận ưu tiên ôn tập [INFERRED — chỉ dựa trên 2 đề]

1. **Gần như chắc chắn:** [LOG-03](#LOG-03)/[LOG-04](#LOG-04), [CNT-04](#CNT-04) (tập con có điều kiện phần tử bé nhất), [REC-01](#REC-01) + [REC-02](#REC-02), [POS-01](#POS-01) + [POS-04](#POS-04).
2. **Rất có thể:** [BOO-03](#BOO-03) Karnaugh hoặc [BOO-05](#BOO-05) chứng minh từ tiên đề; [SET-02](#SET-02) / [IND-01](#IND-01) (chứng minh $2^n$).
3. **Chưa thấy trong đề:** đồ thị (GRA-*), quan hệ tương đương (REL-03), ánh xạ (FUN-*), lượng từ (QNT-*), Dirichlet, bù trừ, tổ hợp lặp, hệ thức **không thuần nhất** (REC-03/04). Vẫn nên ôn vì chỉ có 2 đề, và S6 thuộc mã học phần cũ (841102) khác S7 (841403).

## Dạng mới phát hiện nhờ đề thi

- [BOO-05](#BOO-05) — chứng minh trong đại số Bool tổng quát (slide không có ví dụ) → thêm [F-BOO-06](#F-BOO-06), [M-28](#M-28), [T-32](#T-32).
- min/max **và** inf/sup trong cùng câu → thêm [T-33](#T-33).
- "Tập con $k$ phần tử có phần tử bé nhất là $m$" → công thức $C_{N-m}^{k-1}$ (ghi trong [CNT-04](#CNT-04)).
