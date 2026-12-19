Python
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. Tạo DataFrame
data = {
    "Ho_ten": [
        "Nguyễn Văn An", "Trần Thị Bình", "Lê Minh Chi", "Phạm Quốc Dũng",
        "Hoàng Thu Hà", "Vũ Ngọc Lan", "Đặng Hoàng Minh", "Bùi Thanh Nam",
        "Đỗ Hữu Phúc", "Ngô Thùy Trang"
    ],
    "Chuyen_can": [9.0, 8.0, 10.0, 5.0, 9.0, 7.0, 9.0, 5.0, 8.0, 7.0],
    "Giua_ky":    [8.5, 7.5,  9.0, 4.5, 8.0, 6.5, 9.0, 4.0, 7.5, 6.0],
    "Cuoi_ky":    [9.0, 7.0,  9.0, 5.0, 8.0, 7.0, 8.5, 4.5, 8.0, 6.5]
}

df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df["Tong_ket"] = (
    0.20 * df["Chuyen_can"] +
    0.30 * df["Giua_ky"] +
    0.50 * df["Cuoi_ky"]
).round(2)

# 3. Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 4. Thống kê
diem_tb = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5.0).sum()

st.subheader("1. Bảng điểm 10 sinh viên")
st.dataframe(df, hide_index=True)

st.subheader("2. Thống kê lớp")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
col2.metric("Cao nhất", f"{sv_cao_nhat['Tong_ket']:.2f}")
col3.metric("Thấp nhất", f"{sv_thap_nhat['Tong_ket']:.2f}")
col4.metric("Số SV đạt", f"{so_sv_dat}/{len(df)}")

st.write(f"- **Sinh viên điểm cao nhất:** {sv_cao_nhat['Ho_ten']} ({sv_cao_nhat['Tong_ket']})")
st.write(f"- **Sinh viên điểm thấp nhất:** {sv_thap_nhat['Ho_ten']} ({sv_thap_nhat['Tong_ket']})")
st.write(f"- **Số sinh viên đạt (điểm >= 5.0):** {so_sv_dat}/{len(df)}")

# Tra cứu từng sinh viên
st.subheader("3. Tra cứu điểm theo sinh viên")
ten_chon = st.selectbox("Chọn sinh viên:", df["Ho_ten"])
sv = df[df["Ho_ten"] == ten_chon].iloc[0]
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", sv["Chuyen_can"])
c2.metric("Giữa kỳ", sv["Giua_ky"])
c3.metric("Cuối kỳ", sv["Cuoi_ky"])
c4.metric("Tổng kết", f"{sv['Tong_ket']:.2f}")
c5.metric("Xếp loại", sv["Xep_loai"])

# 5. Trực quan hóa
st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 5.5))
ten_ngan = [ten.split()[-1] for ten in df["Ho_ten"]]
mau_sac = [
    "#2b7fa3" if d >= 8.5 else "#45a29e" if d >= 7.0
    else "#e0aa53" if d >= 5.0 else "#dc6f53"
    for d in df["Tong_ket"]
]

bars = ax.bar(ten_ngan, df["Tong_ket"], color=mau_sac, edgecolor="#1e293b", width=0.58)
ax.axhline(diem_tb, color="#d62728", linestyle="--", linewidth=1.6,
           label=f"Trung bình lớp ({diem_tb:.2f})")
ax.axhline(5.0, color="#64748b", linestyle=":", linewidth=1.4, label="Mức đạt (5.0)")

for bar in bars:
    h = bar.get_height()
    ax.text(bar.get_x() + bar.get_width() / 2, h + 0.2, f"{h:.2f}",
            ha="center", va="bottom", fontsize=9.5)

ax.set_ylim(0, 10.5)
ax.set_xlabel("Sinh viên")
ax.set_ylabel("Điểm tổng kết (thang 10)")
ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.legend()
fig.tight_layout()

st.pyplot(fig)
plt.close(fig)

st.divider()
st.caption("Sinh viên thực hiện: Nguyễn Thị Mỹ Dung - STT 05 | MSSV: []")
