import streamlit as st

st.set_page_config(
    page_title="Kem Hoàng Gia - Artisanal Gelato & Sweets",
    page_icon="🍨",
    layout="wide",
)

# --- CSS TƯƠI SÁNG (HỒNG PASTEL - KEM SỮA - TRẮNG) ---
st.markdown(
    """
    <style>
        .stApp {
            background: linear-gradient(180deg, #fff7f8 0%, #fffdf9 45%, #ffffff 100%);
            color: #2c2326;
        }
        .topbar {
            background: #ffffff;
            border: 1px solid #f4dce2;
            border-radius: 16px;
            padding: 12px 20px;
            margin-bottom: 14px;
            box-shadow: 0 6px 24px rgba(232, 74, 127, 0.06);
        }
        .brand-title {
            font-size: 20px;
            font-weight: 800;
            color: #d6336c;
            margin: 0;
            line-height: 1.1;
        }
        .brand-sub {
            font-size: 11px;
            color: #8c6d75;
            letter-spacing: 0.6px;
        }
        .hero-box {
            background: linear-gradient(120deg, #fff0f4 0%, #fff9eb 55%, #ffffff 100%);
            border: 1px solid #f6dce3;
            border-radius: 22px;
            padding: 28px;
            margin-bottom: 14px;
            box-shadow: 0 10px 30px rgba(214, 51, 108, 0.07);
        }
        .pill-badge {
            display: inline-block;
            background: #ffe3ec;
            color: #c2255c;
            font-weight: 700;
            font-size: 12px;
            padding: 5px 12px;
            border-radius: 999px;
            margin-bottom: 10px;
        }
        .hero-h1 {
            font-size: 34px;
            font-weight: 900;
            color: #2b1d22;
            line-height: 1.15;
            margin: 4px 0 10px 0;
        }
        .promo-bar {
            background: linear-gradient(90deg, #ff85a1 0%, #fbb1bd 50%, #ffe5b4 100%);
            color: #3b1824;
            font-weight: 700;
            text-align: center;
            padding: 10px 16px;
            border-radius: 14px;
            margin: 10px 0 20px 0;
            font-size: 14px;
        }
        .card-box {
            background: #ffffff;
            border: 1px solid #f3dce2;
            border-radius: 18px;
            padding: 14px;
            margin-bottom: 14px;
            box-shadow: 0 6px 18px rgba(44, 35, 38, 0.04);
        }
        .price-tag {
            font-size: 18px;
            font-weight: 800;
            color: #d6336c;
        }
        .rating-tag {
            font-size: 12px;
            color: #7a6369;
            float: right;
        }
        .trust-strip {
            background: #fff5f7;
            border: 1px solid #f3dce2;
            border-radius: 14px;
            padding: 12px 16px;
            text-align: center;
            font-size: 13px;
            font-weight: 600;
            color: #5c3d46;
            margin-top: 12px;
        }
        div.stButton > button[kind="primary"] {
            background: linear-gradient(90deg, #ff4d8d, #e63973);
            border: none;
            color: white;
            font-weight: 700;
            border-radius: 12px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- DỮ LIỆU THỰC ĐƠN ---
PRODUCTS = [
    {
        "id": "strawberry",
        "name": "Kem Dâu Tây Đà Lạt",
        "category": "Kem Trái Cây",
        "rating": "4.9 (2.1k)",
        "price_1": 35000,
        "price_2": 62000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?auto=format&fit=crop&w=800&q=80",
        "desc": "Dâu tươi Đà Lạt xay mịn cùng sữa tươi thanh trùng, vị chua ngọt dịu nhẹ.",
    },
    {
        "id": "matcha",
        "name": "Gelato Matcha Nhật Bản",
        "category": "Kem Gelato Ý",
        "rating": "4.8 (1.5k)",
        "price_1": 38000,
        "price_2": 68000,
        "promo_29k": False,
        "image": "https://images.unsplash.com/photo-1505394033641-40c6ad1178d7?auto=format&fit=crop&w=800&q=80",
        "desc": "Trà xanh Uji nguyên chất, hậu vị chát thanh, kết cấu dẻo mịn chuẩn Ý.",
    },
    {
        "id": "durian",
        "name": "Kem Bơ Sầu Riêng Đặc Biệt",
        "category": "Kem Ly Đặc Biệt",
        "rating": "5.0 (3.4k)",
        "price_1": 45000,
        "price_2": 80000,
        "promo_29k": False,
        "image": "https://images.unsplash.com/photo-1497034825429-c343d7c6a68f?auto=format&fit=crop&w=800&q=80",
        "desc": "Bơ sáp béo ngậy hòa quyện cơm sầu riêng Ri6, rắc hạnh nhân lát rang thơm.",
    },
    {
        "id": "choco",
        "name": "Chocolate Bỉ Phô Mai",
        "category": "Bánh Kem Lạnh",
        "rating": "4.9 (1.8k)",
        "price_1": 39000,
        "price_2": 70000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1570197788417-0e82375c9371?auto=format&fit=crop&w=800&q=80",
        "desc": "Socola đen 70% kết hợp lớp kem phô mai mát lạnh, kèm bánh quế giòn rụm.",
    },
    {
        "id": "mango",
        "name": "Sorbet Xoài Cát Hòa Lộc",
        "category": "Kem Trái Cây",
        "rating": "4.8 (980)",
        "price_1": 34000,
        "price_2": 60000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1501443762994-82bd47bb89a7?auto=format&fit=crop&w=800&q=80",
        "desc": "Không sữa, 100% xoài chín tự nhiên, giải nhiệt nhanh cho những ngày nắng.",
    },
    {
        "id": "topping",
        "name": "Combo Topping & Bánh Ốc Quế",
        "category": "Topping",
        "rating": "4.9 (640)",
        "price_1": 29000,
        "price_2": 52000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1551024601-bec78aea704b?auto=format&fit=crop&w=800&q=80",
        "desc": "Waffle giòn, trân châu trắng, sốt dâu tây và cốm hạnh nhân cho tiệc kem.",
    },
]

CATEGORIES = [
    "Tất cả",
    "Kem Gelato Ý",
    "Kem Trái Cây",
    "Kem Ly Đặc Biệt",
    "Bánh Kem Lạnh",
    "Topping",
]

# --- KHỞI TẠO SESSION STATE ---
if "cart" not in st.session_state:
    st.session_state.cart = []  # list of dict: key, name, size, unit_price, qty
if "selected_category" not in st.session_state:
    st.session_state.selected_category = "Tất cả"
if "promo_only" not in st.session_state:
    st.session_state.promo_only = False
if "user" not in st.session_state:
    st.session_state.user = None
if "orders" not in st.session_state:
    st.session_state.orders = []
if "active_section" not in st.session_state:
    st.session_state.active_section = "Trang Chủ"
if "coupon_applied" not in st.session_state:
    st.session_state.coupon_applied = False


def format_vnd(amount: int) -> str:
    return f"{amount:,.0f}đ".replace(",", ".")


def add_to_cart(product: dict, size: str, unit_price: int):
    key = f"{product['id']}_{size}"
    for item in st.session_state.cart:
        if item["key"] == key:
            item["qty"] += 1
            return
    st.session_state.cart.append(
        {
            "key": key,
            "name": product["name"],
            "size": size,
            "unit_price": unit_price,
            "qty": 1,
        }
    )


# --- MODAL ĐĂNG NHẬP / TÀI KHOẢN ---
@st.dialog("Tài Khoản Kem Hoàng Gia")
def account_dialog():
    if st.session_state.user:
        u = st.session_state.user
        st.success(f"Xin chào, **{u['name']}** ({u['phone']})")
        st.write(f"Điểm tích lũy hiện có: **{u['points']} điểm**")
        st.divider()
        st.caption("Lịch sử đơn hàng")
        if not st.session_state.orders:
            st.info("Bạn chưa có đơn hàng nào.")
        else:
            for idx, order in enumerate(reversed(st.session_state.orders), 1):
                st.write(f"**#{idx}** - {order['address']} - {format_vnd(order['total'])}")
        if st.button("Đăng xuất", use_container_width=True):
            st.session_state.user = None
            st.rerun()
    else:
        tab1, tab2 = st.tabs(["Đăng nhập", "Đăng ký"])
        with tab1:
            phone = st.text_input("Số điện thoại", placeholder="0901234567", key="login_phone")
            password = st.text_input("Mật khẩu", type="password", key="login_pass")
            if st.button("Đăng nhập ngay", type="primary", use_container_width=True):
                if phone.strip():
                    st.session_state.user = {
                        "name": "Khách hàng thân thiết",
                        "phone": phone.strip(),
                        "points": 120,
                    }
                    st.rerun()
                else:
                    st.warning("Vui lòng nhập số điện thoại.")
        with tab2:
            name = st.text_input("Họ và tên", placeholder="Nguyễn Minh Anh")
            phone_r = st.text_input("Số điện thoại", key="reg_phone")
            if st.button("Tạo tài khoản (+100 điểm)", type="primary", use_container_width=True):
                if name.strip() and phone_r.strip():
                    st.session_state.user = {
                        "name": name.strip(),
                        "phone": phone_r.strip(),
                        "points": 100,
                    }
                    st.rerun()
                else:
                    st.warning("Vui lòng điền đủ thông tin.")


# --- MODAL GIỎ HÀNG & THANH TOÁN ---
@st.dialog("Giỏ Hàng & Đặt Kem")
def cart_dialog():
    if not st.session_state.cart:
        st.info("Giỏ hàng đang trống. Hãy chọn vị kem yêu thích nhé!")
        return

    subtotal = 0
    for i, item in enumerate(st.session_state.cart):
        line_total = item["unit_price"] * item["qty"]
        subtotal += line_total
        c1, c2, c3, c4 = st.columns([4, 2, 2, 1])
        c1.markdown(f"**{item['name']}**  \n<small>{item['size']}</small>", unsafe_allow_html=True)
        new_qty = c2.number_input(
            "SL", min_value=0, max_value=50, value=item["qty"], key=f"qty_{item['key']}", label_visibility="collapsed"
        )
        if new_qty != item["qty"]:
            if new_qty == 0:
                st.session_state.cart.pop(i)
            else:
                item["qty"] = new_qty
            st.rerun()
        c3.write(format_vnd(line_total))
        if c4.button("✕", key=f"rm_{item['key']}"):
            st.session_state.cart.pop(i)
            st.rerun()

    st.divider()
    code = st.text_input("Mã ưu đãi (thử: KEM29K)", value="KEM29K" if st.session_state.coupon_applied else "")
    if st.button("Áp dụng mã"):
        st.session_state.coupon_applied = code.strip().upper() == "KEM29K"
        if st.session_state.coupon_applied:
            st.success("Đã áp dụng mã KEM29K (-15%)!")
        else:
            st.error("Mã không hợp lệ.")

    discount = int(subtotal * 0.15) if st.session_state.coupon_applied else 0
    shipping = 0 if subtotal >= 100000 else 15000
    total = max(0, subtotal - discount + shipping)

    st.write(f"Tạm tính: **{format_vnd(subtotal)}**")
    st.write(f"Giảm giá: **-{format_vnd(discount)}**")
    st.write(f"Giao đá khô giữ lạnh: **{format_vnd(shipping)}**")
    st.markdown(f"### Tổng thanh toán: {format_vnd(total)}")

    address = st.text_input("Địa chỉ giao hàng", placeholder="Số nhà, đường, phường/quận...")
    note = st.text_input("Ghi chú (VD: nhiều đá khô, kèm muỗng)", placeholder="Tùy chọn")
    if st.button("Xác nhận đặt đơn", type="primary", use_container_width=True):
        if not address.strip():
            st.warning("Vui lòng nhập địa chỉ giao hàng.")
        else:
            st.session_state.orders.append(
                {
                    "address": address.strip(),
                    "note": note.strip(),
                    "total": total,
                    "items": list(st.session_state.cart),
                }
            )
            st.session_state.cart = []
            st.session_state.coupon_applied = False
            st.success("Đặt kem thành công! Shipper đang giữ lạnh đơn của bạn.")


# --- HEADER ĐIỀU HƯỚNG ---
total_qty = sum(item["qty"] for item in st.session_state.cart)
st.markdown('<div class="topbar">', unsafe_allow_html=True)
h1, h2, h3, h4, h5, h6 = st.columns([2.4, 1.1, 1.2, 1.2, 1.3, 1.3])
with h1:
    st.markdown(
        '<p class="brand-title">🍨 KEM HOÀNG GIA</p><div class="brand-sub">ARTISANAL GELATO & SWEETS</div>',
        unsafe_allow_html=True,
    )
with h2:
    if st.button("Trang Chủ", use_container_width=True):
        st.session_state.active_section = "Trang Chủ"
        st.session_state.promo_only = False
with h3:
    if st.button("Thực Đơn", use_container_width=True):
        st.session_state.active_section = "Thực Đơn"
with h4:
    if st.button("Khuyến Mãi", use_container_width=True):
        st.session_state.active_section = "Khuyến Mãi"
        st.session_state.promo_only = True
with h5:
    user_label = "Tài Khoản" if st.session_state.user else "Đăng Nhập"
    if st.button(f"👤 {user_label}", use_container_width=True):
        account_dialog()
with h6:
    if st.button(f"🛒 Giỏ ({total_qty})", type="primary", use_container_width=True):
        cart_dialog()
st.markdown("</div>", unsafe_allow_html=True)

# --- HERO SECTION ---
hero_l, hero_r = st.columns([1.25, 1], vertical_alignment="center")
with hero_l:
    st.markdown('<div class="hero-box">', unsafe_allow_html=True)
    st.markdown('<span class="pill-badge">✨ KEM Ý THỦ CÔNG • 100% TỰ NHIÊN</span>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-h1">NGỌT NGÀO TỪNG MUỖNG,<br>MÁT LẠNH TỪNG GIÂY!</div>',
        unsafe_allow_html=True,
    )
    st.write(
        "Gelato thủ công từ trái cây tươi nguyên chất, ít ngọt, không chất bảo quản. "
        "Đóng gói đá khô chuyên dụng, giao tận nơi chỉ 15 phút."
    )
    cta1, cta2 = st.columns(2)
    with cta1:
        if st.button("🍨 Đặt Kem Ngay", type="primary", use_container_width=True):
            add_to_cart(PRODUCTS[0], "1 viên", PRODUCTS[0]["price_1"])
            cart_dialog()
    with cta2:
        if st.button("Xem Thực Đơn", use_container_width=True):
            st.session_state.active_section = "Thực Đơn"
            st.session_state.promo_only = False
    st.markdown("</div>", unsafe_allow_html=True)

with hero_r:
    st.image(
        "https://images.unsplash.com/photo-1567206563064-6f60f40a2b57?auto=format&fit=crop&w=1000&q=80",
        caption="Kem tươi mỗi ngày • Hơn 24 vị độc đáo • Hotline: 1900 6789",
        use_container_width=True,
    )

# --- BANNER ĐỒNG GIÁ 29K ---
promo_col1, promo_col2 = st.columns([4, 1], vertical_alignment="center")
with promo_col1:
    st.markdown(
        '<div class="promo-bar">🍨 ĐỒNG GIÁ 29K — Khung giờ vàng 14:00 - 17:00 • Đếm ngược 01:22:45 • Mã giảm 15%: KEM29K</div>',
        unsafe_allow_html=True,
    )
with promo_col2:
    if st.button("Lọc vị 29K", use_container_width=True):
        st.session_state.promo_only = not st.session_state.promo_only

# --- BỘ LỌC & TÌM KIẾM ---
st.markdown("### Vị Kem Được Yêu Thích Nhất")
search_col, filter_col = st.columns([1.4, 2.6])
with search_col:
    search_query = st.text_input("Tìm kiếm vị kem", placeholder="VD: dâu, matcha, sầu riêng...", label_visibility="collapsed")
with filter_col:
    selected_cat = st.pills("Danh mục", CATEGORIES, default=st.session_state.selected_category, label_visibility="collapsed")
    if selected_cat:
        st.session_state.selected_category = selected_cat

# Lọc sản phẩm
filtered_products = [
    p
    for p in PRODUCTS
    if (st.session_state.selected_category == "Tất cả" or p["category"] == st.session_state.selected_category)
    and (not st.session_state.promo_only or p["promo_29k"])
    and (
        not search_query.strip()
        or search_query.lower() in p["name"].lower()
        or search_query.lower() in p["desc"].lower()
    )
]

if not filtered_products:
    st.warning("Không tìm thấy vị kem phù hợp. Thử bấm 'Tất cả' hoặc xóa từ khóa tìm kiếm nhé.")
else:
    cols = st.columns(3)
    for idx, product in enumerate(filtered_products):
        with cols[idx % 3]:
            st.markdown('<div class="card-box">', unsafe_allow_html=True)
            st.image(product["image"], use_container_width=True)
            st.markdown(f"**{product['name']}** <span class='rating-tag'>⭐ {product['rating']}</span>", unsafe_allow_html=True)
            st.caption(product["desc"])

            size_choice = st.radio(
                "Quy cách",
                ["1 viên", "2 viên"],
                horizontal=True,
                key=f"size_{product['id']}",
                label_visibility="collapsed",
            )
            unit_price = product["price_1"] if size_choice == "1 viên" else product["price_2"]
            if st.session_state.promo_only and product["promo_29k"] and size_choice == "1 viên":
                unit_price = 29000

            p_col, b_col = st.columns([1, 1.2], vertical_alignment="center")
            with p_col:
                st.markdown(f"<div class='price-tag'>{format_vnd(unit_price)}</div>", unsafe_allow_html=True)
            with b_col:
                if st.button("🛒 Thêm vào giỏ", key=f"add_{product['id']}", type="primary", use_container_width=True):
                    add_to_cart(product, size_choice, unit_price)
                    st.toast(f"Đã thêm {product['name']} ({size_choice})")
            st.markdown("</div>", unsafe_allow_html=True)

# --- CHÂN TRANG & CAM KẾT ---
st.markdown(
    '<div class="trust-strip">🛵 Giao hàng siêu tốc 15 phút &nbsp;|&nbsp; 🧊 Đóng gói đá khô chuyên dụng &nbsp;|&nbsp; 🌿 Nguyên liệu tự nhiên 100% &nbsp;|&nbsp; 🎉 Ưu đãi combo tiệc ngọt</div>',
    unsafe_allow_html=True,
)
with st.expander("📍 Hệ thống cửa hàng & Hướng dẫn bảo quản đá khô"):
    st.write("- **Chi nhánh 1:** 128 Nguyễn Huệ, Quận 1, TP.HCM (Mở cửa 09:00 – 22:30)")
    st.write("- **Chi nhánh 2:** 45 Võ Văn Ngân, TP. Thủ Đức, TP.HCM (Mở cửa 09:30 – 22:00)")
    st.write("- **Bảo quản:** Giữ hộp kem trong ngăn đá -18°C; nếu dùng ngay, đá khô giữ lạnh tối đa 45–60 phút.")

