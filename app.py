
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Tạo dữ liệu sinh viên
STT = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
Ho_ten = ["An", "Bình", "Chi", "Dũng", "Hà",
          "Lan", "Minh", "Nam", "Phúc", "Trang"]
Chuyen_can = [8, 9, 7, 8, 9, 6, 8, 7, 8, 9]
Giua_ky = [7, 8, 6, 9, 8, 6, 8, 7, 7, 9]
Cuoi_ky = [8, 9, 7, 9, 8, 6, 9, 8, 8, 10]

data = {
    "STT": STT,
    "Họ tên": Ho_ten,
    "Chuyên cần": Chuyen_can,
    "Giữa kỳ": Giua_ky,
    "Cuối kỳ": Cuoi_ky
}

df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df["Tổng kết"] = (
    0.2 * df["Chuyên cần"]
    + 0.3 * df["Giữa kỳ"]
    + 0.5 * df["Cuối kỳ"]
)

# 3. Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)


# 4. Tạo giao diện Web App
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Hiển thị bảng điểm
st.subheader("BẢNG ĐIỂM 10 SINH VIÊN")
st.dataframe(df, hide_index=True)

# 5. Thống kê
st.subheader("THỐNG KÊ KẾT QUẢ")

st.write("Điểm trung bình lớp:",
         round(df["Tổng kết"].mean(), 2))

sv_cao = df.loc[df["Tổng kết"].idxmax()]
st.write("Sinh viên điểm cao nhất:",
         sv_cao["Họ tên"], "-", sv_cao["Tổng kết"])

sv_thap = df.loc[df["Tổng kết"].idxmin()]
st.write("Sinh viên điểm thấp nhất:",
         sv_thap["Họ tên"], "-", sv_thap["Tổng kết"])

so_sinh_vien_dat = len(df[df["Tổng kết"] >= 5])
st.write("Số sinh viên đạt:", so_sinh_vien_dat)


# 6. Chọn sinh viên
st.subheader("CHI TIẾT SINH VIÊN")

ten = st.selectbox("Chọn sinh viên:", df["Họ tên"])

sv = df[df["Họ tên"] == ten].iloc[0]

st.write("Họ tên:", sv["Họ tên"])
st.write("Điểm chuyên cần:", sv["Chuyên cần"])
st.write("Điểm giữa kỳ:", sv["Giữa kỳ"])
st.write("Điểm cuối kỳ:", sv["Cuối kỳ"])
st.write("Điểm tổng kết:", round(sv["Tổng kết"], 2))
st.write("Xếp loại:", sv["Xếp loại"])


# 7. Biểu đồ cột
st.subheader("BIỂU ĐỒ ĐIỂM TỔNG KẾT")

fig, ax = plt.subplots()
ax.bar(Ho_ten, df["Tổng kết"])

ax.set_title("ĐIỂM TỔNG KẾT 10 SINH VIÊN")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)

st.pyplot(fig)


# 8. Thông tin người tạo
st.caption("Người tạo: Nguyễn Thị Ngọc An - MSSV: 082308011916")
