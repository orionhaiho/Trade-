# Lời giải đề thi cũ (S6, S7) {#ex-exams}

> **S6** = Đề số 01, *Toán rời rạc* (mã HP 841102), HK I 2017–2018, ĐH Sài Gòn. **S7** = Đề số 2, *Cấu trúc rời rạc* (mã HP 841403), HK I 2023–2024, ĐH Sài Gòn. Cả hai đề ghi **"Sinh viên không được sử dụng tài liệu"** (xem CON-07). Đề được chép lại từ ảnh chụp; mọi đáp số đã kiểm bằng `10_Verification/verify_exams.py` **[CC]**. Mã ví dụ gắn vào dạng bài tương ứng.

### LOG-03-E03 · Đề S6 Câu 1a — Chứng minh tương đương có luật hấp thụ {#LOG-03-E03}
**D2 · V0 · Đề [SV] S6-C1a (1,0 đ) · Lời giải [CC]**

- **Đề.** Chứng minh $\neg(p\vee q)\vee\big((\neg p\wedge q)\vee\neg q\big)\Leftrightarrow\neg(q\wedge p)$.
- **Nhận diện.** "chứng minh tương đương logic" → [LOG-03](#LOG-03).
- **Kiến thức.** Phân phối, phần tử bù, trung hòa, De Morgan, hấp thụ, giao hoán ([F-LOG-03](#F-LOG-03)).
- **Phương pháp.** [M-02](#M-02): rút gọn ngoặc trong trước, rồi hấp thụ.
- **Lời giải.**
\[
\begin{aligned}
(\neg p\wedge q)\vee\neg q&\Leftrightarrow(\neg p\vee\neg q)\wedge(q\vee\neg q) &&\text{(phân phối)}\\
&\Leftrightarrow(\neg p\vee\neg q)\wedge1\Leftrightarrow\neg p\vee\neg q &&\text{(phần tử bù, trung hòa)}\\
\text{VT}&\Leftrightarrow(\neg p\wedge\neg q)\vee\neg p\vee\neg q &&\text{(De Morgan)}\\
&\Leftrightarrow\big[\neg p\vee(\neg p\wedge\neg q)\big]\vee\neg q\Leftrightarrow\neg p\vee\neg q &&\text{(giao hoán, kết hợp, hấp thụ)}\\
&\Leftrightarrow\neg(p\wedge q)\Leftrightarrow\neg(q\wedge p) &&\text{(De Morgan, giao hoán)}
\end{aligned}
\]

- **Kết luận.** Hai vế tương đương logic.
- **Kiểm tra.** Bảng 4 dòng: hai vế cùng bằng 0 duy nhất tại $p=q=1$ [CC].
- **Biến thể (V1).** $\neg(p\wedge q)\wedge\big((\neg p\vee q)\wedge\neg q\big)\Leftrightarrow\neg(p\vee q)$ (đối ngẫu: đổi $\wedge\leftrightarrow\vee$).
- **Lỗi thường gặp.** Phân phối $(\neg p\wedge q)\vee\neg q$ thành $(\neg p\vee\neg q)\wedge q$ — [T-02](#T-02).
- **Liên kết.** [LOG-03-E01](#LOG-03-E01).

### LOG-04-E04 · Đề S6 Câu 1b — Chứng minh hằng đúng bằng quy tắc suy diễn {#LOG-04-E04}
**D2 · V2 · Đề [SV] S6-C1b (1,0 đ) · Lời giải [CC]**

- **Đề.** Áp dụng các quy tắc suy luận chứng minh mệnh đề $\big[q\wedge(t\to p)\wedge((p\wedge q)\to s)\big]\to(t\to s)$ (hằng đúng).
- **Nhận diện.** Dạng $(p_1\wedge p_2\wedge p_3)\to h$ = suy luận "tiền đề $q$, $t\to p$, $(p\wedge q)\to s$; kết luận $t\to s$" → [LOG-04](#LOG-04).
- **Kiến thức.** [F-LOG-04](#F-LOG-04) (Modus Ponens, nối liền, mâu thuẫn).
- **Phương pháp.** [M-04](#M-04) (kết luận dạng kéo theo).
- **Lời giải.**

| Bước | Mệnh đề | Lý do |
|---|---|---|
| 1 | $\neg(t\to s)\Leftrightarrow t\wedge\neg s$ | giả thiết phản chứng |
| 2 | $t$, $\neg s$ | 1: quy tắc đơn giản |
| 3 | $t\to p$ | tiền đề |
| 4 | $p$ | 2, 3: Modus Ponens |
| 5 | $q$ | tiền đề |
| 6 | $p\wedge q$ | 4, 5: nối liền |
| 7 | $(p\wedge q)\to s$ | tiền đề |
| 8 | $s$ | 6, 7: Modus Ponens |
| 9 | $s\wedge\neg s\Leftrightarrow0$ | 2, 8: mâu thuẫn |

- **Kết luận.** Suy luận đúng, tức mệnh đề đã cho là hằng đúng.
- **Kiểm tra.** Vét cạn 16 bộ $(p,q,s,t)$: biểu thức luôn bằng 1 [CC].
- **Biến thể (V1).** Bỏ tiền đề $q$: không còn hằng đúng (phản ví dụ $t=p=1$, $q=0$, $s=0$).
- **Lỗi thường gặp.** Lập bảng chân trị thay vì dùng quy tắc suy luận như đề yêu cầu (mất điểm phương pháp).
- **Liên kết.** [LOG-04-E03](#LOG-04-E03).

### LOG-04-E05 · Đề S7 Câu 1 — Mô hình hóa và chứng minh suy luận lời văn {#LOG-04-E05}
**D2 · V2 · Đề [SV] S7-C1 (2,0 đ) · Lời giải [CC]**

- **Đề.** "Nếu An được lên chức và làm việc nhiều thì An sẽ được tăng lương. Nếu được tăng lương thì An sẽ mua xe mới. An không mua xe mới. Vì vậy, An không được lên chức hoặc An không làm việc nhiều." (a) Mô hình hóa bằng logic mệnh đề. (b) Chứng minh kết luận.
- **Nhận diện.** Lời văn "nếu… thì…, vì vậy…" và đề **khẳng định** suy luận đúng → [LOG-04](#LOG-04) (nếu đề hỏi "có đúng không" → [LOG-05](#LOG-05)).
- **Kiến thức.** [F-LOG-04](#F-LOG-04) (Modus Tollens), De Morgan ([F-LOG-03](#F-LOG-03)).
- **Phương pháp.** Đặt biến → [M-03](#M-03).
- **Lời giải.** (a) $p$: An được lên chức; $q$: An làm việc nhiều; $r$: An được tăng lương; $s$: An mua xe mới. Suy luận: $(p\wedge q)\to r$, $\ r\to s$, $\ \neg s\ \ \therefore\ \neg p\vee\neg q$.
  (b) (1) $r\to s$, $\neg s$ ⇒ $\neg r$ (quy tắc phủ định). (2) $(p\wedge q)\to r$, $\neg r$ ⇒ $\neg(p\wedge q)$ (quy tắc phủ định). (3) $\neg(p\wedge q)\Leftrightarrow\neg p\vee\neg q$ (De Morgan).
- **Kết luận.** Suy luận đúng.
- **Kiểm tra.** Vét cạn 16 bộ [CC].
- **Biến thể (V4).** Đổi kết luận thành "An không được lên chức" ($\neg p$): **sai** — phản ví dụ $p=1$, $q=0$, $r=0$, $s=0$.
- **Lỗi thường gặp.** Viết kết luận là $\neg p\wedge\neg q$ (đề nói "hoặc"); đặt biến cho câu phủ định.
- **Liên kết.** [LOG-05-E01](#LOG-05-E01).

### CNT-04-E02 · Đề S6 Câu 2a, 2b — Tập con 6 phần tử; tập con có phần tử bé nhất cho trước {#CNT-04-E02}
**D2 · V0 · Đề [SV] S6-C2a,b (1,5 đ) · Lời giải [CC]**

- **Đề.** $E=\{1,2,\dots,12\}$. Có bao nhiêu tập con $A\subseteq E$ thỏa (a) $|A|=6$; (b) $|A|=6$ và phần tử bé nhất của $A$ là 4?
- **Nhận diện.** "tập hợp con" = chọn không thứ tự, không lặp → [CNT-04](#CNT-04).
- **Kiến thức.** $C_n^k$ ([F-CNT-04](#F-CNT-04)).
- **Phương pháp.** [M-14](#M-14); với (b): **cố định** phần tử bé nhất rồi chọn phần còn lại từ các số **lớn hơn** nó.
- **Lời giải.** (a) $C_{12}^6=924$. (b) $4\in A$; 5 phần tử còn lại phải thuộc $\{5,6,\dots,12\}$ (8 số) ⇒ $C_8^5=56$.
- **Kết luận.** (a) 924; (b) 56.
- **Kiểm tra.** Liệt kê bằng máy cả $C_{12}^6$ tập con, đếm tập có $\min=4$: 56 [CC].
- **Biến thể (V2).** "Phần tử **lớn nhất** là 9": chọn 5 phần tử từ $\{1,\dots,8\}$ ⇒ $C_8^5=56$; "phần tử bé nhất **ít nhất** là 4": chọn 6 từ $\{4,\dots,12\}$ ⇒ $C_9^6=84$.
- **Lỗi thường gặp.** Chọn 5 phần tử từ 11 số còn lại ($C_{11}^5$) — quên điều kiện "bé nhất" — [T-11](#T-11).
- **Liên kết.** [CNT-04-E03](#CNT-04-E03).

### CNT-04-E03 · Đề S7 Câu 2 — Tập con 4 phần tử, phần tử bé nhất là 3 {#CNT-04-E03}
**D1 · V1 · Đề [SV] S7-C2 (2,0 đ) · Lời giải [CC]**

- **Đề.** $X=\{1,2,\dots,10\}$. (a) Có bao nhiêu tập con 4 phần tử? (b) Bao nhiêu tập con 4 phần tử có phần tử bé nhất là 3?
- **Nhận diện / Kiến thức / Phương pháp.** [CNT-04](#CNT-04), [F-CNT-04](#F-CNT-04), [M-14](#M-14).
- **Lời giải.** (a) $C_{10}^4=210$. (b) $3\in A$, 3 phần tử còn lại thuộc $\{4,\dots,10\}$ (7 số) ⇒ $C_7^3=35$.
- **Kết luận.** (a) 210; (b) 35.
- **Kiểm tra.** Đếm vét cạn [CC]. Tổng theo phần tử bé nhất $m$: $\sum_{m=1}^{7}C_{10-m}^{3}=84+56+35+20+10+4+1=210$ ✓.
- **Biến thể (V1).** Phần tử bé nhất **lớn hơn** 3: chọn 4 từ $\{4,\dots,10\}$ ⇒ $C_7^4=35$.
- **Lỗi thường gặp.** Tính $C_9^3$ (cho phép chọn cả 1, 2).
- **Liên kết.** [CNT-04-E02](#CNT-04-E02).

### SET-02-E02 · Đề S6 Câu 2c — Chứng minh tập $n$ phần tử có $2^n$ tập con {#SET-02-E02}
**D2 · V3 · Đề [SV] S6-C2c (1,0 đ) · Lời giải [CC]**

- **Đề.** Cho $S$ có $n$ phần tử, chứng minh số tập con của $S$ là $2^n$.
- **Nhận diện.** "chứng minh số tập con là $2^n$" → [SET-02](#SET-02) (kết hợp [IND-01](#IND-01) hoặc [CNT-01](#CNT-01)).
- **Kiến thức.** [F-SET-02](#F-SET-02), [F-IND-01](#F-IND-01), [F-CNT-01](#F-CNT-01).
- **Phương pháp.** Cách 1 quy nạp ([M-10](#M-10)); cách 2 nguyên lý nhân.
- **Lời giải.** *Cách 1 (quy nạp theo $n$).* $P(n)$: "mọi tập $n$ phần tử có $2^n$ tập con". $n=0$: $S=\emptyset$ có đúng 1 tập con ($\emptyset$) $=2^0$ ✓. Giả sử $P(k)$ đúng; xét $|S|=k+1$, chọn $a\in S$, $S'=S\setminus\{a\}$ ($|S'|=k$). Mỗi tập con của $S$ hoặc **không chứa** $a$ (là tập con của $S'$: $2^k$ tập) hoặc **chứa** $a$ (có dạng $B\cup\{a\}$, $B\subseteq S'$: $2^k$ tập); hai loại rời nhau ⇒ $2^k+2^k=2^{k+1}$.
  *Cách 2 (nguyên lý nhân).* $S=\{a_1,\dots,a_n\}$; xây tập con bằng $n$ bước, bước $i$ quyết định $a_i$ thuộc hay không (2 cách) ⇒ $2^n$; mỗi chuỗi quyết định cho đúng một tập con (song ánh với chuỗi bit độ dài $n$).
- **Kết luận.** $|P(S)|=2^n$.
- **Kiểm tra.** $\sum_{k=0}^{n}C_n^k=2^n$; vét cạn $n\le10$ [CC].
- **Biến thể (V3).** Số tập con có **số phần tử chẵn** của tập $n\ge1$ phần tử là $2^{n-1}$ (ghép cặp $B\leftrightarrow B\triangle\{a\}$).
- **Lỗi thường gặp.** Bước cơ sở bỏ $\emptyset$; quy nạp nhưng không giải thích vì sao hai loại tập con rời nhau và đủ.
- **Liên kết.** [REC-01-E05](#REC-01-E05) (cùng ý tưởng, dạng hệ thức).

### REC-02-E04 · Đề S6 Câu 3a — Hệ thức $a_n=a_{n-2}/4$ {#REC-02-E04}
**D2 · V4 · Đề [SV] S6-C3a (1,0 đ) · Lời giải [CC]**

- **Đề.** Giải $a_n=\dfrac{a_{n-2}}{4}$, $n\ge2$, $a_0=1$, $a_1=0$.
- **Nhận diện.** Thuần nhất cấp 2, **khuyết** $a_{n-1}$ → [REC-02](#REC-02).
- **Kiến thức.** [F-REC-02](#F-REC-02) (nghiệm thực phân biệt).
- **Phương pháp.** [M-17](#M-17): viết lại $4a_n+0\cdot a_{n-1}-a_{n-2}=0$.
- **Lời giải.** PTĐT $4\lambda^2-1=0\Rightarrow\lambda=\pm\frac12$ ⇒ $a_n=C_1\left(\frac12\right)^n+C_2\left(-\frac12\right)^n$. $a_0$: $C_1+C_2=1$; $a_1$: $\frac{C_1-C_2}{2}=0$ ⇒ $C_1=C_2=\frac12$.
- **Kết luận.** $a_n=\dfrac12\left[\left(\dfrac12\right)^n+\left(-\dfrac12\right)^n\right]$, tức $a_n=\dfrac{1}{2^n}$ khi $n$ chẵn, $a_n=0$ khi $n$ lẻ.
- **Kiểm tra.** $a_2=\frac{a_0}{4}=\frac14$, công thức $\frac12\cdot\frac24=\frac14$ ✓; $a_3=0$ ✓; máy kiểm $n\le11$ [CC].
- **Biến thể (V1).** Cùng hệ thức, $a_0=1$, $a_1=\frac12$: $C_1+C_2=1$, $C_1-C_2=1$ ⇒ $C_1=1,C_2=0$ ⇒ $a_n=(1/2)^n$; với $a_1=1$: $C_1=\frac32$, $C_2=-\frac12$.
- **Lỗi thường gặp.** Viết PTĐT là $\lambda-\frac14=0$ (coi như cấp 1); quên nghiệm âm $-\frac12$.
- **Liên kết.** [REC-02-E02](#REC-02-E02).

### REC-02-E05 · Đề S7 Câu 3a — Cấp 1 cơ bản {#REC-02-E05}
**D1 · V1 · Đề [SV] S7-C3a (1,0 đ) · Lời giải [CC]**

- **Đề.** Giải $a_n=2a_{n-1}$, $n\ge1$, $a_0=3$.
- **Nhận diện / Kiến thức / Phương pháp.** [REC-02](#REC-02), [F-REC-01](#F-REC-01), [M-17](#M-17).
- **Lời giải.** PTĐT $\lambda-2=0\Rightarrow\lambda=2$ ⇒ $a_n=C2^n$; $a_0=C=3$.
- **Kết luận.** $a_n=3\cdot2^n$.
- **Kiểm tra.** *Truy hồi trực tiếp:* $a_n=2a_{n-1}=2^2a_{n-2}=\dots=2^na_0=3\cdot2^n$ ✓.
- **Biến thể (V3).** $a_n=2a_{n-1}+1$, $a_0=3$ ⇒ nghiệm riêng $-1$, $a_n=4\cdot2^n-1$.
- **Lỗi thường gặp.** Viết $a_n=3\cdot2^{n-1}$ (lệch chỉ số khi điều kiện đầu là $a_0$).
- **Liên kết.** [REC-01-E02](#REC-01-E02).

### REC-01-E04 · Đề S6 Câu 3b — Xâu nhị phân chứa hai số 0 liên tiếp {#REC-01-E04}
**D3 · V3 · Đề [SV] S6-C3b (1,0 đ) · Lời giải [CC]**

- **Đề.** Tìm hệ thức truy hồi và điều kiện đầu để tính số xâu nhị phân độ dài $n$ ($n$ nguyên dương) **có chứa** hai số 0 liên tiếp.
- **Nhận diện.** "tìm hệ thức truy hồi… xâu nhị phân" → [REC-01](#REC-01).
- **Kiến thức.** Nguyên lý cộng ([F-CNT-01](#F-CNT-01)); số xâu độ dài $m$ là $2^m$.
- **Phương pháp.** [M-16](#M-16): chia theo **đầu xâu** thành 3 trường hợp rời nhau.
- **Lời giải.** Gọi $b_n$ là số xâu cần đếm. $b_1=0$; $b_2=1$ (00). Với $n\ge3$:
  • bắt đầu bằng **1**: phần còn lại (độ dài $n-1$) phải chứa "00": $b_{n-1}$ xâu;
  • bắt đầu bằng **01**: phần còn lại (độ dài $n-2$) phải chứa "00": $b_{n-2}$ xâu;
  • bắt đầu bằng **00**: đã thỏa, $n-2$ bit còn lại tùy ý: $2^{n-2}$ xâu.
- **Kết luận.** $b_n=b_{n-1}+b_{n-2}+2^{n-2}$ ($n\ge3$), $b_1=0$, $b_2=1$.
- **Kiểm tra.** $b_3=1+0+2=3$ (000, 001, 100) ✓; $b_4=3+1+4=8$; vét cạn $n\le14$ [CC]. Đối chiếu: $b_n=2^n-x_n$ với $x_n$ của [REC-01-E03](#REC-01-E03) ($2^4-8=8$ ✓).
- **Biến thể (V2).** Xâu **không** chứa hai số 0 liên tiếp: [REC-01-E03](#REC-01-E03) ($x_n=x_{n-1}+x_{n-2}$, $x_1=2$, $x_2=3$).
- **Lỗi thường gặp.** Chia theo bit đầu nhưng chỉ có 2 trường hợp ($b_{n-1}+b_{n-2}$) — bỏ trường hợp "00" làm thỏa ngay; điều kiện đầu $b_1=1$.
- **Liên kết.** [REC-01-E03](#REC-01-E03).

### REC-01-E05 · Đề S7 Câu 3b — Số tập con của tập $n$ phần tử bằng hệ thức {#REC-01-E05}
**D1 · V2 · Đề [SV] S7-C3b (1,0 đ) · Lời giải [CC]**

- **Đề.** Tìm hệ thức truy hồi và điều kiện đầu để tính số tập con của một tập hợp $n$ phần tử.
- **Nhận diện / Kiến thức / Phương pháp.** [REC-01](#REC-01), [F-CNT-01](#F-CNT-01), [M-16](#M-16).
- **Lời giải.** Gọi $s_n$ là số tập con của tập $n$ phần tử. $s_0=1$ (chỉ có $\emptyset$). Với $n\ge1$, cố định phần tử $a_n$: tập con không chứa $a_n$: $s_{n-1}$; chứa $a_n$: $s_{n-1}$ (thêm $a_n$ vào một tập con của $n-1$ phần tử kia).
- **Kết luận.** $s_n=2s_{n-1}$ ($n\ge1$), $s_0=1$; giải được $s_n=2^n$ (PTĐT $\lambda=2$).
- **Kiểm tra.** $s_1=2$ ($\emptyset,\{a\}$), $s_2=4$ ✓.
- **Biến thể (V1).** Số tập con **khác rỗng**: $t_n=2t_{n-1}+1$, $t_1=1$ ⇒ $t_n=2^n-1$.
- **Lỗi thường gặp.** Điều kiện đầu $s_0=0$ (quên $\emptyset$).
- **Liên kết.** [SET-02-E02](#SET-02-E02).

### POS-01-E02 · Đề S6 Câu 4a, S7 Câu 4a — Chứng minh quan hệ thứ tự {#POS-01-E02}
**D1 · V0 · Đề [SV] S6-C4a, S7-C4a (2 × 1,0 đ) · Lời giải [SV] S3-p31–33**

- **Đề.** (S6) Trên $\mathbb Z^+$: $aRb\Leftrightarrow a\mid b$. (S7) Trên $\wp(X)$, $X\ne\emptyset$: $ARB\Leftrightarrow A\subseteq B$. Chứng minh $R$ là quan hệ thứ tự.
- **Nhận diện.** [POS-01](#POS-01). **Kiến thức.** [F-POS-01](#F-POS-01). **Phương pháp.** [M-18](#M-18).
- **Lời giải.** *(S6, chia hết)* Phản xạ: $a=1\cdot a$ ⇒ $a\mid a$. Phản xứng: $b=ka$, $a=jb$ ($k,j\in\mathbb Z^+$) ⇒ $a=jka$ ⇒ $jk=1$ ⇒ $j=k=1$ ⇒ $a=b$. Bắc cầu: $b=ka$, $c=jb$ ⇒ $c=(jk)a$ ⇒ $a\mid c$.
  *(S7, bao hàm)* Phản xạ: mọi $x\in A$ thì $x\in A$ ⇒ $A\subseteq A$. Phản xứng: $A\subseteq B$, $B\subseteq A$ ⇒ $A=B$ (định nghĩa hai tập bằng nhau). Bắc cầu: $x\in A\Rightarrow x\in B\Rightarrow x\in C$.
- **Kết luận.** Cả hai là quan hệ thứ tự (không toàn phần).
- **Kiểm tra.** Không toàn phần: $2\nmid3$, $3\nmid2$; $\{a\}\not\subseteq\{b\}$, $\{b\}\not\subseteq\{a\}$.
- **Biến thể (V4).** Trên $\mathbb Z$ (có số âm) "$\mid$" **không** phản xứng ⇒ không là thứ tự ([POS-01-E01](#POS-01-E01)).
- **Lỗi thường gặp.** Chỉ kiểm tra vài số cụ thể; quên nói $j,k$ **nguyên dương** khi suy ra $j=k=1$ — [T-17](#T-17).
- **Liên kết.** [POS-01-E01](#POS-01-E01).

### POS-04-E02 · Đề S6 Câu 4b — min, max, inf, sup trong $(\mathbb Z^+,\mid)$ {#POS-04-E02}
**D2 · V4 · Đề [SV] S6-C4b (1,5 đ) · Lời giải [CC]**

- **Đề.** Trong poset $(\mathbb Z^+,\mid)$, tìm min, max, inf và sup của $A=\{2,6,10,14,18\}$.
- **Nhận diện.** "min, max, inf, sup của tập $A$" → [POS-04](#POS-04) (+ [POS-03](#POS-03)).
- **Kiến thức.** [F-POS-03](#F-POS-03): min/max là phần tử nhỏ nhất/lớn nhất **thuộc $A$**; inf/sup là chặn dưới lớn nhất/chặn trên nhỏ nhất **trong cả $\mathbb Z^+$**. Trong $(\mathbb Z^+,\mid)$: chặn dưới chung = ước chung, chặn trên chung = bội chung ⇒ $\inf=\gcd$, $\sup=\operatorname{lcm}$ **[INFERRED]** (hệ quả trực tiếp của định nghĩa).
- **Phương pháp.** [M-20](#M-20).
- **Lời giải.** *min:* $2$ chia hết mọi phần tử của $A$ và $2\in A$ ⇒ $\min A=2$. *max:* cần phần tử của $A$ chia hết cho tất cả; $18$ không chia hết cho $10$, $14$; không phần tử nào thỏa ⇒ **không có** $\max A$ (các phần tử tối đại của $A$: $10,14,18$ — **không** có 6 vì $6\mid18$).
  *inf:* chặn dưới = ước chung của $A$ trong $\mathbb Z^+$: $\{1,2\}$; lớn nhất (theo "|"): 2 ⇒ $\inf A=\gcd=2$.
  *sup:* chặn trên = bội chung: các bội của $\operatorname{lcm}(2,6,10,14,18)=2\cdot3^2\cdot5\cdot7=630$; nhỏ nhất: 630 ⇒ $\sup A=630$.
- **Kết luận.** $\min A=2$; $\max A$ không tồn tại; $\inf A=2$; $\sup A=630$.
- **Kiểm tra.** $630/18=35$, $630/14=45$, $630/10=63$, $630/6=105$ ✓; mọi bội chung nhỏ hơn đều không có [CC].
- **Biến thể (V2).** Nếu đề hiểu min/max là **tối tiểu/tối đại**: tối tiểu $\{2\}$, tối đại $\{10,14,18\}$ ($6\mid18$ nên 6 không tối đại) — nên ghi cả hai cách hiểu khi đề không rõ.
- **Lỗi thường gặp.** Lấy $\max A=18$ theo thứ tự $\le$ thông thường; tìm sup **trong** $A$ thay vì trong $\mathbb Z^+$ — [T-19](#T-19), [T-33](#T-33).
- **Liên kết.** [POS-04-E01](#POS-04-E01).

### POS-04-E03 · Đề S7 Câu 4b — Phần tử nhỏ nhất, lớn nhất, inf, sup trong $(\wp(X),\subseteq)$ {#POS-04-E03}
**D2 · V1 · Đề [SV] S7-C4b (1,0 đ) · Lời giải [CC]**

- **Đề.** $X=\{a,b,c\}$, quan hệ $\subseteq$ trên $\wp(X)$. Tìm phần tử nhỏ nhất, lớn nhất, inf, sup của $M=\{\{b\},\{c\},\{b,c\}\}$.
- **Nhận diện.** [POS-04](#POS-04). **Kiến thức.** [F-POS-03](#F-POS-03); trong $(\wp(X),\subseteq)$: $\sup=$ hợp, $\inf=$ giao **[INFERRED]**.
- **Phương pháp.** [M-20](#M-20).
- **Lời giải.** *Nhỏ nhất của $M$:* cần phần tử của $M$ chứa trong mọi phần tử khác; $\{b\}\not\subseteq\{c\}$ và $\{c\}\not\subseteq\{b\}$ ⇒ **không có**. *Lớn nhất:* $\{b\}\subseteq\{b,c\}$, $\{c\}\subseteq\{b,c\}$ ⇒ $\{b,c\}$.
  *Chặn dưới* của $M$ trong $\wp(X)$: tập con của $\{b\}\cap\{c\}\cap\{b,c\}=\emptyset$ ⇒ chỉ có $\emptyset$ ⇒ $\inf M=\emptyset$. *Chặn trên*: tập chứa $\{b,c\}$: $\{b,c\}$, $\{a,b,c\}$; nhỏ nhất $\{b,c\}$ ⇒ $\sup M=\{b,c\}$.
- **Kết luận.** Nhỏ nhất: không có; lớn nhất: $\{b,c\}$; $\inf M=\emptyset$; $\sup M=\{b,c\}$.
- **Kiểm tra.** Vét cạn 8 tập con của $X$ theo định nghĩa chặn [CC]. Lớn nhất tồn tại ⇒ $\sup$ = lớn nhất ✓; $\inf=\emptyset\notin M$ — hợp lệ.
- **Biến thể (V1).** $M'=\{\{a,b\},\{b,c\}\}$: không nhỏ nhất, không lớn nhất; $\inf=\{b\}$, $\sup=\{a,b,c\}$.
- **Lỗi thường gặp.** Kết luận "không có inf" vì $\emptyset\notin M$ — [T-19](#T-19), [T-33](#T-33).
- **Liên kết.** [POS-04-E02](#POS-04-E02).

### BOO-05-E01 · Đề S6 Câu 5 — Chứng minh trong đại số Bool từ tiên đề {#BOO-05-E01}
**D3 · V0 · Đề [SV] S6-C5 (1,0 đ) · Lời giải [CC] (kiểm trên $B=\{0,1\}$ và $P(\{1,2,3\})$)**

- **Đề.** Giả sử $\mathcal A$ là một đại số Bool, chứng minh rằng nếu $x\vee y=0$ thì $x=0$ và $y=0$.
- **Nhận diện.** "Giả sử … là đại số Bool, chứng minh…" → [BOO-05](#BOO-05): chỉ được dùng 5 tiên đề (S4-p6–7) và các luật đã chứng minh từ chúng.
- **Kiến thức.** [F-BOO-01](#F-BOO-01), [F-BOO-06](#F-BOO-06).
- **Phương pháp.** [M-28](#M-28): chứng minh trước bổ đề thống trị và hấp thụ, rồi áp dụng.
- **Lời giải.**
  *Bổ đề 1 (thống trị):* $x\wedge0=0$. Thật vậy $x\wedge0=(x\wedge0)\vee0=(x\wedge0)\vee(x\wedge\bar x)=x\wedge(0\vee\bar x)=x\wedge\bar x=0$ (trung hòa, bù, phân phối, trung hòa, bù). Theo giao hoán: $0\wedge y=0$.
  *Bổ đề 2 (hấp thụ):* $x\wedge(x\vee y)=x$. Thật vậy $x\wedge(x\vee y)=(x\vee0)\wedge(x\vee y)=x\vee(0\wedge y)=x\vee0=x$ (trung hòa, phân phối, bổ đề 1, trung hòa).
  *Chứng minh:* giả sử $x\vee y=0$. Khi đó $x=x\wedge(x\vee y)=x\wedge0=0$ (bổ đề 2, giả thiết, bổ đề 1). Tương tự $y=y\wedge(y\vee x)=y\wedge(x\vee y)=y\wedge0=0$ (giao hoán).
- **Kết luận.** $x=0$ và $y=0$.
- **Kiểm tra.** Đúng trên $B=\{0,1\}$ (bảng 4 dòng) và trên đại số Bool $(P(\{1,2,3\}),\cap,\cup)$: $A\cup B=\emptyset\Rightarrow A=B=\emptyset$ [CC].
- **Biến thể (V1).** (đối ngẫu) Nếu $x\wedge y=1$ thì $x=1$ và $y=1$: dùng $x\vee1=1$ và $x\vee(x\wedge y)=x$.
- **Lỗi thường gặp.** Dùng ngay "$x\le x\vee y$" hay luật hấp thụ mà không chứng minh từ tiên đề; chứng minh bằng bảng chân trị trên $\{0,1\}$ (chỉ là **một** đại số Bool) — [T-32](#T-32).
- **Liên kết.** [F-BOO-06](#F-BOO-06).

### BOO-03-E06 · Đề S7 Câu 5 — Karnaugh, hai công thức tối tiểu {#BOO-03-E06}
**D2 · V0 · Đề [SV] S7-C5 (2,0 đ) · Lời giải [CC]**

- **Đề.** Dùng biểu đồ Karnaugh tìm (các) công thức đa thức tối tiểu của $f=\bar z(x\bar y\vee yt)\vee y(x\bar z\vee\bar xz)$.
- **Nhận diện.** [BOO-03](#BOO-03). **Kiến thức.** [F-BOO-03](#F-BOO-03), [F-BOO-04](#F-BOO-04). **Phương pháp.** [M-22](#M-22).
- **Lời giải.** Khai triển: $f=x\bar y\bar z\vee y\bar zt\vee xy\bar z\vee\bar xyz$. Kar(f) (7 ô):

| | $x\bar y$ | $xy$ | $\bar xy$ | $\bar x\bar y$ |
|---|:-:|:-:|:-:|:-:|
| $z\bar t$ | 0 | 0 | 1 | 0 |
| $zt$ | 0 | 0 | 1 | 0 |
| $\bar zt$ | 1 | 1 | 1 | 0 |
| $\bar z\bar t$ | 1 | 1 | 0 | 0 |

  Tế bào lớn: $x\bar z$ (cột $x\bar y,xy$ × hàng $\bar zt,\bar z\bar t$), $\bar xyz$ (cột $\bar xy$, hàng $z\bar t,zt$), $\bar xyt$ (cột $\bar xy$, hàng $zt,\bar zt$), $y\bar zt$ (hàng $\bar zt$, cột $xy,\bar xy$). Bắt buộc: $x\bar z$ (ô $x\bar y\bar z\bar t$), $\bar xyz$ (ô $\bar xyz\bar t$). Còn ô $\bar xy\bar zt$: thuộc $\bar xyt$ hoặc $y\bar zt$ (cùng 3 từ đơn).

- **Kết luận.** Hai công thức tối tiểu: $f=x\bar z\vee\bar xyz\vee\bar xyt$ và $f=x\bar z\vee\bar xyz\vee y\bar zt$.
- **Kiểm tra.** Vét cạn: đúng 4 tế bào lớn, 2 bắt buộc, 2 phủ tối tiểu [CC].
- **Biến thể (V1).** Nếu đề bỏ hạng tử $y\bar zt$ (tức $f=x\bar z\vee\bar xyz$): đã tối tiểu, duy nhất.
- **Lỗi thường gặp.** Khai triển $\bar z(x\bar y\vee yt)$ thiếu $\bar z$ ở hạng tử thứ hai; chỉ đưa một công thức trong khi đề hỏi "hàm Bool tối tiểu" — nên ghi cả hai — [T-21](#T-21).
- **Liên kết.** [BOO-03-E02](#BOO-03-E02).
