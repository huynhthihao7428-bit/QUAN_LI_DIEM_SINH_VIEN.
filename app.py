
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Quan ly diem sinh vien",
    page_icon="📚",
    layout="wide"
)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    "Ho_ten": [
        "HUYNH VAN AN",
        "NGUYEN VAN MINH",
        "PHAM TAI",
        "NGUYEN THI PHUONG",
        "TA THI HOA",
        "HUYNH THI TRAM",
        "HUYNH THI HUYEN",
        "HUYNH THI LIEU",
        "TRUONG THI MY HIEN",
        "BUI VINH PHUC"
    ],

    "Chuyen_can": [8, 9, 7, 6, 7, 9, 9, 9, 8, 9],

    "Giua_ky": [8, 8, 9, 7, 9, 8, 9, 7, 8, 7],

    "Cuoi_ky": [8, 9, 7, 8, 9, 10, 8, 9, 7, 8]
}

df = pd.DataFrame(data)

df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5
)

def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7.0:
        return "kha"
    elif diem >= 5.0:
        return "trung binh"
    else:
        return "yeu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.subheader("1. Bảng điểm sinh viên")

st.dataframe(df, use_container_width=True)

st.subheader("2. Thống kê kết quả")

diem_tb = df["Tong_ket"].mean()

sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]

sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]

so_sv_dat = (df["Tong_ket"] >= 5).sum()

col1, col2, col3 = st.columns(3)

col1.metric("Điểm trung bình", round(diem_tb, 2))
col2.metric("Số sinh viên đạt", int(so_sv_dat))
col3.metric("Tổng số sinh viên", len(df))

st.write("Sinh viên có điểm cao nhất:",
         sv_cao_nhat["Ho_ten"],
         round(sv_cao_nhat["Tong_ket"], 2))

st.write("Sinh viên có điểm thấp nhất:",
         sv_thap_nhat["Ho_ten"],
         round(sv_thap_nhat["Tong_ket"], 2))

st.subheader("3. Tra cứu điểm sinh viên")

ten = st.selectbox("Chọn sinh viên", df["Ho_ten"])

sv = df[df["Ho_ten"] == ten].iloc[0]

st.write("Họ tên:", sv["Ho_ten"])
st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kỳ:", sv["Giua_ky"])
st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])
st.write("Điểm tổng kết:", round(sv["Tong_ket"], 2))
st.write("Xếp loại:", sv["Xep_loai"])

st.subheader("4. Biểu đồ điểm tổng kết")

chart_data = df.set_index("Ho_ten")[["Tong_ket"]]

st.bar_chart(chart_data)

st.markdown("---")

st.caption("Người tạo:Huỳnh Thị HẢO|MSSV: 049308006491")
