import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import math

# 1. Cấu hình trang Web
st.set_page_config(page_title="HuyMath Pro 2026", layout="wide")

# 2. CSS tùy chỉnh giao diện (Sửa lỗi unsafe_allow_html)
st.markdown("""
    <style>
    .main { background-color: #f1f2f6; }
    .stButton>button { background-color: #10ac84; color: white; font-weight: bold; }
    .reportview-container .main .block-container { padding-top: 2rem; }
    </style>
    """, unsafe_allow_html=True)

st.title("📐 HuyMath Pro - HỆ THỐNG GIẢI TOÁN 10 (Web Version)")
st.write(f"**Giáo viên hướng dẫn:** Thầy Huy - Năm học 2026")

# 3. Danh mục các dạng toán
option = st.sidebar.selectbox("CHỌN DẠNG BÀI TẬP", [
    "1.1: Qua M và biết VTCP u = (a; b)",
    "1.2: Qua M và biết VTPT n = (A; B)",
    "1.3: Qua 2 điểm A và B",
    "2.1: Đường trung tuyến AM (Tam giác ABC)",
    "2.2: Đường cao AH (Tam giác ABC)",
    "2.3: Đường trung trực của đoạn BC",
    "3.1: Qua M và Song song với d",
    "3.2: Qua M và Vuông góc với d",
    "4.1: Khoảng cách từ điểm P đến d",
    "6.1: Giao điểm của d1 và d2"
])

def fmt(n):
    return int(n) if n == int(n) else round(n, 2)

# 4. Layout: Cột nhập liệu và Cột hiển thị
col_in, col_out = st.columns([1, 2])

with col_in:
    st.subheader("📝 Nhập thông số")
    with st.form("input_form"):
        # Phân loại đầu vào theo lựa chọn
        if option.startswith("1.1"):
            mx = st.number_input("Mx", value=1.0); my = st.number_input("My", value=2.0)
            ux = st.number_input("ux", value=3.0); uy = st.number_input("uy", value=4.0)
        elif option.startswith("1.2"):
            mx = st.number_input("Mx", value=1.0); my = st.number_input("My", value=2.0)
            nx = st.number_input("nx", value=3.0); ny = st.number_input("ny", value=4.0)
        elif option.startswith("1.3"):
            ax = st.number_input("Ax", value=1.0); ay = st.number_input("Ay", value=2.0)
            bx = st.number_input("Bx", value=3.0); by = st.number_input("By", value=4.0)
        elif option.startswith("2.1") or option.startswith("2.2"):
            ax = st.number_input("Ax", value=0.0); ay = st.number_input("Ay", value=3.0)
            bx = st.number_input("Bx", value=-2.0); by = st.number_input("By", value=0.0)
            cx = st.number_input("Cx", value=4.0); cy = st.number_input("Cy", value=0.0)
        elif option.startswith("3.1") or option.startswith("3.2") or option.startswith("4.1"):
            px = st.number_input("Điểm x", value=1.0); py = st.number_input("Điểm y", value=2.0)
            da = st.number_input("Hệ số A của d", value=3.0)
            db = st.number_input("Hệ số B của d", value=4.0)
            dc = st.number_input("Hệ số C của d", value=5.0)
        elif option.startswith("6.1"):
            a1 = st.number_input("a1", value=1.0); b1 = st.number_input("b1", value=1.0); c1 = st.number_input("c1", value=-2.0)
            a2 = st.number_input("a2", value=1.0); b2 = st.number_input("b2", value=-1.0); c2 = st.number_input("c2", value=0.0)
        
        btn_solve = st.form_submit_button("GIẢI CHI TIẾT & VẼ HÌNH")

with col_out:
    if btn_solve:
        st.subheader("✍️ Lời giải chi tiết")
        fig, ax_plt = plt.subplots(figsize=(7, 7))
        ax_plt.axhline(0, color='black', lw=1); ax_plt.axvline(0, color='black', lw=1)
        ax_plt.grid(True, linestyle=':', alpha=0.6)
        
        # Logic xử lý cụ thể
        if option.startswith("1.1"):
            a, b, c = uy, -ux, -(uy*mx - ux*my)
            st.latex(rf"\text{{VTCP }} \vec{{u}} = ({fmt(ux)}; {fmt(uy)}) \implies \text{{VTPT }} \vec{{n}} = ({fmt(uy)}; {fmt(-ux)})")
            st.write(f"PTTQ: ${fmt(a)}(x - {fmt(mx)}) + ({fmt(b)})(y - {fmt(my)}) = 0$")
            st.success(f"Kết quả: {fmt(a)}x + ({fmt(b)})y + ({fmt(c)}) = 0")
            
            # Vẽ hình
            x = np.linspace(-10, 10, 100)
            if b != 0: ax_plt.plot(x, (-a*x-c)/b, label="Đường thẳng d", color='green')
            ax_plt.scatter(mx, my, color='red', label="Điểm M")

        elif option.startswith("3.1"):
            c_new = -(da*px + db*py)
            st.write(f"Vì $d' \parallel d$ nên $d'$ có dạng: ${fmt(da)}x + {fmt(db)}y + C' = 0$")
            st.latex(rf"{fmt(da)}({fmt(px)}) + {fmt(db)}({fmt(py)}) + C' = 0 \implies C' = {fmt(c_new)}")
            st.success(f"PT d': {fmt(da)}x + {fmt(db)}y + {fmt(c_new)} = 0")
            
            x = np.linspace(-10, 10, 100)
            ax_plt.plot(x, (-da*x-dc)/db, ':', label="d gốc", color='gray')
            ax_plt.plot(x, (-da*x-c_new)/db, label="d' song song", color='red')
            ax_plt.scatter(px, py, color='blue', label="M")

        elif option.startswith("6.1"):
            det = a1*b2 - a2*b1
            if det == 0:
                st.error("Hai đường thẳng song song hoặc trùng nhau!")
            else:
                ix = (b1*c2 - b2*c1)/det; iy = (c1*a2 - c2*a1)/det
                st.write("Giải hệ phương trình bằng phương pháp Cramer:")
                st.latex(rf"x = \frac{{b_1c_2 - b_2c_1}}{{a_1b_2 - a_2b_1}}, y = \frac{{c_1a_2 - c_2a_1}}{{a_1b_2 - a_2b_1}}")
                st.success(f"Giao điểm I({fmt(ix)}; {fmt(iy)})")
                ax_plt.scatter(ix, iy, color='black', s=100, zorder=5, label="Giao điểm I")
                x = np.linspace(-10, 10, 100)
                ax_plt.plot(x, (-a1*x-c1)/b1, label="d1"); ax_plt.plot(x, (-a2*x-c2)/b2, label="d2")

        # Hoàn thiện đồ thị
        ax_plt.set_xlim(-10, 10); ax_plt.set_ylim(-10, 10)
        ax_plt.set_aspect('equal')
        ax_plt.legend(fontsize='small')
        st.pyplot(fig)
    else:
        st.info("Huy hãy nhập số bên trái và nhấn nút để bắt đầu nhé!")