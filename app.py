from datetime import datetime
import streamlit as st

st.set_page_config(
    page_title="Kem Hoàng Gia - Artisanal Gelato & Sweets",
    page_icon="🍨",
    layout="wide",
)

# --- CSS NHẸ NHÀNG, KHÔNG PHÁ BỐ CỤC STREAMLIT ---
st.markdown(
    """
    <style>
        .stApp {
            background: linear-gradient(180deg, #fff8f9 0%, #ffffff 100%);
        }
        .brand-title {
            font-size: 26px;
            font-weight: 800;
            color: #d6336c;
            margin-bottom: 0px;
        }
        .brand-sub {
            font-size: 13px;
            color: #7a5c64;
            margin-top: -6px;
            margin-bottom: 8px;
        }
        .promo-bar {
            background: linear-gradient(90deg, #ff85a1 0%, #fbb1bd 55%, #ffe5b4 100%);
            color: #3b1824;
            font-weight: 700;
            text-align: center;
            padding: 10px 16px;
            border-radius: 12px;
            margin: 8px 0 18px 0;
            font-size: 14px;
        }
        .price-tag {
            font-size: 18px;
            font-weight: 800;
            color: #d6336c;
            margin-top: 4px;
        }
        .invoice-box {
            background: #fffdfd;
            border: 2px dashed #e6a1b5;
            border-radius: 12px;
            padding: 18px;
            font-family: 'Courier New', monospace;
            white-space: pre-wrap;
            color: #222;
            font-size: 13px;
            line-height: 1.5;
        }
        div.stButton > button[kind="primary"] {
            background: linear-gradient(90deg, #ff4d8d, #e63973);
            border: none;
            color: white;
            font-weight: 700;
            border-radius: 10px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- DỮ LIỆU 12 MÓN KEM ---
PRODUCTS = [
    {
        "id": "strawberry",
        "name": "Kem Dâu Tây Đà Lạt",
        "category": "Kem Trái Cây",
        "rating": "4.9",
        "price_1": 35000,
        "price_2": 62000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?auto=format&fit=crop&w=700&q=80",
        "desc": "Dâu tươi Đà Lạt xay mịn, chua ngọt dịu nhẹ.",
    },
    {
        "id": "matcha",
        "name": "Gelato Matcha Nhật Bản",
        "category": "Kem Gelato Ý",
        "rating": "4.8",
        "price_1": 38000,
        "price_2": 68000,
        "promo_29k": False,
        "image": "https://images.unsplash.com/photo-1505394033641-40c6ad1178d7?auto=format&fit=crop&w=700&q=80",
        "desc": "Trà xanh Uji nguyên chất, hậu vị chát thanh.",
    },
    {
        "id": "durian",
        "name": "Kem Bơ Sầu Riêng Đặc Biệt",
        "category": "Kem Ly Đặc Biệt",
        "rating": "5.0",
        "price_1": 45000,
        "price_2": 80000,
        "promo_29k": False,
        "image": "https://images.unsplash.com/photo-1497034825429-c343d7c6a68f?auto=format&fit=crop&w=700&q=80",
        "desc": "Bơ sáp béo ngậy kết hợp sầu riêng Ri6 thơm lừng.",
    },
    {
        "id": "choco",
        "name": "Chocolate Bỉ Phô Mai",
        "category": "Bánh Kem Lạnh",
        "rating": "4.9",
        "price_1": 39000,
        "price_2": 70000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1570197788417-0e82375c9371?auto=format&fit=crop&w=700&q=80",
        "desc": "Socola đen 70% kèm lớp kem phô mai mát lạnh.",
    },
    {
        "id": "mango",
        "name": "Sorbet Xoài Cát Hòa Lộc",
        "category": "Kem Trái Cây",
        "rating": "4.8",
        "price_1": 34000,
        "price_2": 60000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1501443762994-82bd47bb89a7?auto=format&fit=crop&w=700&q=80",
        "desc": "100% xoài chín tự nhiên, giải nhiệt nhanh.",
    },
    {
        "id": "vanilla",
        "name": "Gelato Vani Madagascar",
        "category": "Kem Gelato Ý",
        "rating": "4.7",
        "price_1": 35000,
        "price_2": 62000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1560008581-09826d1de69e?auto=format&fit=crop&w=700&q=80",
        "desc": "Hạt vani thật, thơm dịu và dẻo mịn chuẩn Ý.",
    },
    {
        "id": "pistachio",
        "name": "Gelato Hạt Dẻ Cười",
        "category": "Kem Gelato Ý",
        "rating": "4.9",
        "price_1": 42000,
        "price_2": 76000,
        "promo_29k": False,
        "image": "https://images.unsplash.com/photo-1557142046-c704a3adf364?auto=format&fit=crop&w=700&q=80",
        "desc": "Hạt dẻ cười rang bùi, vị béo thanh sang trọng.",
    },
    {
        "id": "coconut",
        "name": "Kem Dừa Non Bến Tre",
        "category": "Kem Ly Đặc Biệt",
        "rating": "4.9",
        "price_1": 39000,
        "price_2": 69000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1516559828984-fb3b99548b21?auto=format&fit=crop&w=700&q=80",
        "desc": "Nước cốt dừa tươi béo thơm kèm cơm dừa non.",
    },
    {
        "id": "blueberry",
        "name": "Kem Sữa Chua Việt Quất",
        "category": "Kem Trái Cây",
        "rating": "4.8",
        "price_1": 36000,
        "price_2": 64000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1488900128323-21503983a07e?auto=format&fit=crop&w=700&q=80",
        "desc": "Sữa chua Hy Lạp thanh mát hòa quyện mứt việt quất.",
    },
    {
        "id": "tiramisu",
        "name": "Bánh Kem Lạnh Tiramisu",
        "category": "Bánh Kem Lạnh",
        "rating": "4.9",
        "price_1": 44000,
        "price_2": 79000,
        "promo_29k": False,
        "image": "https://images.unsplash.com/photo-1567206563064-6f60f40a2b57?auto=format&fit=crop&w=700&q=80",
        "desc": "Hương espresso đậm đà cùng phô mai Mascarpone.",
    },
    {
        "id": "mint_choco",
        "name": "Kem Bạc Hà Socola Chip",
        "category": "Kem Ly Đặc Biệt",
        "rating": "4.7",
        "price_1": 37000,
        "price_2": 66000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1580915411954-282cb1b0d780?auto=format&fit=crop&w=700&q=80",
        "desc": "The mát sảng khoái kèm vụn socola đen giòn tan.",
    },
    {
        "id": "topping",
        "name": "Combo Topping & Bánh Ốc Quế",
        "category": "Topping",
        "rating": "4.9",
        "price_1": 29000,
        "price_2": 52000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1551024601-bec78aea704b?auto=format&fit=crop&w=700&q=80",
        "desc": "Waffle giòn, trân châu trắng, sốt dâu và hạnh nhân.",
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
    st.session_state.cart = []
if "coupon_applied" not in st.session_state:
    st.session_state.coupon_applied = False
if "last_invoice" not in st.session_state:
    st.session_state.last_invoice = None
if "orders" not in st.session_state:
    st.session_state.orders = []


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


def build_invoice_text(order_id: str, customer: str, phone: str, address: str, note: str,
                       items: list, subtotal: int, discount: int, shipping: int, total: int) -> str:
    now_str = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    lines = [
        "==========================================",
        "         KEM HOÀNG GIA - GELATO           ",
        "   128 Nguyễn Huệ, Quận 1, TP.HCM         ",
        "         Hotline: 1900 6789               ",
        "==========================================",
        f"Mã hóa đơn : {order_id}",
        f"Ngày giờ   : {now_str}",
        f"Khách hàng : {customer}",
        f"SĐT        : {phone}",
        f"Địa chỉ    : {address}",
    ]
    if note:
        lines.append(f"Ghi chú    : {note}")
    lines.append("------------------------------------------")
    lines.append("SẢN PHẨM")
    for idx, item in enumerate(items, 1):
        line_total = item["unit_price"] * item["qty"]
        lines.append(f"{idx}. {item['name']} ({item['size']})")
        lines.append(f"   {item['qty']} x {format_vnd(item['unit_price'])} = {format_vnd(line_total)}")
    lines.extend([
        "------------------------------------------",
        f"Tạm tính          : {format_vnd(subtotal)}",
        f"Giảm giá (KEM29K) : -{format_vnd(discount)}",
        f"Phí giao đá khô   : {format_vnd(shipping)}",
        "==========================================",
        f"TỔNG THANH TOÁN   : {format_vnd(total)}",
        "==========================================",
        "   Cảm ơn quý khách & chúc ngon miệng!    ",
    ])
    return "\n".join(lines)


# --- HEADER GỌN GÀNG ---
total_qty = sum(item["qty"] for item in st.session_state.cart)
h_left, h_right = st.columns([3, 1], vertical_alignment="center")
with h_left:
    st.markdown('<div class="brand-title">🍨 KEM HOÀNG GIA</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="brand-sub">Artisanal Gelato & Sweets • Giao đá khô giữ lạnh trong 15 phút • Hotline: 1900 6789</div>',
        unsafe_allow_html=True,
    )
with h_right:
    st.metric("Giỏ hàng hiện tại", f"{total_qty} món")

st.markdown(
    '<div class="promo-bar">🍨 ĐỒNG GIÁ 29K (khung giờ vàng 14:00 - 17:00) &nbsp;|&nbsp; Nhập mã <b>KEM29K</b> giảm ngay 15%</div>',
    unsafe_allow_html=True,
)

# --- TABS CHÍNH GIÚP MENU KHÔNG LỘN XỘN ---
tab_menu, tab_cart, tab_invoice = st.tabs([
    f"🍨 Thực Đơn ({len(PRODUCTS)} món)",
    f"🛒 Giỏ Hàng & Thanh Toán ({total_qty})",
    "🧾 Hóa Đơn Vừa In",
])

# ==================== TAB 1: THỰC ĐƠN ====================
with tab_menu:
    c_search, c_cat, c_promo = st.columns([2, 2.2, 1], vertical_alignment="center")
    with c_search:
        search_query = st.text_input("Tìm kiếm", placeholder="Tìm tên vị kem (VD: dâu, matcha, dừa...)", label_visibility="collapsed")
    with c_cat:
        selected_cat = st.selectbox("Danh mục", CATEGORIES, label_visibility="collapsed")
    with c_promo:
        promo_only = st.checkbox("Chỉ lọc vị 29K", value=False)

    filtered = [
        p for p in PRODUCTS
        if (selected_cat == "Tất cả" or p["category"] == selected_cat)
        and (not promo_only or p["promo_29k"])
        and (
            not search_query.strip()
            or search_query.lower() in p["name"].lower()
            or search_query.lower() in p["desc"].lower()
        )
    ]

    if not filtered:
        st.info("Không tìm thấy món kem phù hợp. Hãy thử đổi bộ lọc hoặc xóa từ khóa tìm kiếm.")
    else:
        # Xếp lưới 3 cột đều nhau
        for row_start in range(0, len(filtered), 3):
            cols = st.columns(3)
            for col_idx, product in enumerate(filtered[row_start:row_start + 3]):
                with cols[col_idx]:
                    with st.container(border=True):
                        st.image(product["image"], use_container_width=True)
                        st.markdown(f"**{product['name']}**  ·  ⭐ {product['rating']}")
                        st.caption(f"{product['category']} — {product['desc']}")

                        size_choice = st.radio(
                            "Chọn quy cách",
                            ["1 viên", "2 viên"],
                            horizontal=True,
                            key=f"size_{product['id']}",
                            label_visibility="collapsed",
                        )
                        unit_price = product["price_1"] if size_choice == "1 viên" else product["price_2"]
                        if promo_only and product["promo_29k"] and size_choice == "1 viên":
                            unit_price = 29000

                        p_col, b_col = st.columns([1, 1.3], vertical_alignment="center")
                        with p_col:
                            st.markdown(f"<div class='price-tag'>{format_vnd(unit_price)}</div>", unsafe_allow_html=True)
                        with b_col:
                            if st.button("Thêm vào giỏ", key=f"add_{product['id']}", type="primary", use_container_width=True):
                                add_to_cart(product, size_choice, unit_price)
                                st.toast(f"Đã thêm {product['name']} ({size_choice}) vào giỏ!")
                                st.rerun()

# ==================== TAB 2: GIỎ HÀNG & THANH TOÁN ====================
with tab_cart:
    if not st.session_state.cart:
        st.info("Giỏ hàng đang trống. Quay lại tab **Thực Đơn** để chọn món kem yêu thích nhé!")
    else:
        left_col, right_col = st.columns([1.4, 1], gap="large")

        with left_col:
            st.subheader("Danh sách món đã chọn")
            subtotal = 0
            for i, item in enumerate(st.session_state.cart):
                line_total = item["unit_price"] * item["qty"]
                subtotal += line_total
                with st.container(border=True):
                    c1, c2, c3, c4 = st.columns([3.5, 1.5, 1.8, 0.8], vertical_alignment="center")
                    c1.markdown(f"**{item['name']}**\n\n<small>{item['size']} • {format_vnd(item['unit_price'])}</small>", unsafe_allow_html=True)
                    new_qty = c2.number_input(
                        "Số lượng", min_value=0, max_value=50, value=item["qty"],
                        key=f"qty_{item['key']}", label_visibility="collapsed"
                    )
                    if new_qty != item["qty"]:
                        if new_qty == 0:
                            st.session_state.cart.pop(i)
                        else:
                            item["qty"] = new_qty
                        st.rerun()
                    c3.markdown(f"**{format_vnd(line_total)}**")
                    if c4.button("✕", key=f"rm_{item['key']}"):
                        st.session_state.cart.pop(i)
                        st.rerun()

            m1, m2 = st.columns([2, 1], vertical_alignment="bottom")
            with m1:
                coupon_input = st.text_input("Mã giảm giá (thử: KEM29K)", value="KEM29K" if st.session_state.coupon_applied else "")
            with m2:
                if st.button("Áp dụng mã", use_container_width=True):
                    if coupon_input.strip().upper() == "KEM29K":
                        st.session_state.coupon_applied = True
                        st.success("Đã giảm 15%!")
                    else:
                        st.session_state.coupon_applied = False
                        st.error("Mã không hợp lệ.")

        with right_col:
            st.subheader("Thông tin giao hàng & Thanh toán")
            discount = int(subtotal * 0.15) if st.session_state.coupon_applied else 0
            shipping = 0 if subtotal >= 100000 else 15000
            total = max(0, subtotal - discount + shipping)

            with st.form("checkout_form"):
                customer_name = st.text_input("Họ và tên khách hàng *", placeholder="VD: Nguyễn Minh Anh")
                customer_phone = st.text_input("Số điện thoại *", placeholder="VD: 0901234567")
                customer_address = st.text_area("Địa chỉ giao hàng chi tiết *", placeholder="Số nhà, tên đường, phường/xã, quận/huyện...")
                order_note = st.text_input("Ghi chú (tùy chọn)", placeholder="VD: Thêm đá khô, kèm 3 muỗng gỗ")

                st.divider()
                st.write(f"Tạm tính: **{format_vnd(subtotal)}**")
                st.write(f"Giảm giá: **-{format_vnd(discount)}**")
                st.write(f"Phí giao đá khô (miễn phí từ 100k): **{format_vnd(shipping)}**")
                st.markdown(f"### Tổng thanh toán: {format_vnd(total)}")

                submitted = st.form_submit_button("✅ Thanh toán & In hóa đơn", type="primary", use_container_width=True)
                if submitted:
                    if not customer_name.strip() or not customer_phone.strip() or not customer_address.strip():
                        st.warning("Vui lòng nhập đầy đủ Họ tên, Số điện thoại và Địa chỉ giao hàng.")
                    else:
                        order_id = f"KHG-{datetime.now().strftime('%H%M%S')}"
                        invoice_text = build_invoice_text(
                            order_id=order_id,
                            customer=customer_name.strip(),
                            phone=customer_phone.strip(),
                            address=customer_address.strip(),
                            note=order_note.strip(),
                            items=list(st.session_state.cart),
                            subtotal=subtotal,
                            discount=discount,
                            shipping=shipping,
                            total=total,
                        )
                        st.session_state.last_invoice = {
                            "order_id": order_id,
                            "text": invoice_text,
                        }
                        st.session_state.orders.append(st.session_state.last_invoice)
                        st.session_state.cart = []
                        st.session_state.coupon_applied = False
                        st.success(f"Thanh toán thành công! Mã đơn: **{order_id}**. Hãy mở tab **Hóa Đơn Vừa In** để xem và tải hóa đơn.")

# ==================== TAB 3: HÓA ĐƠN ====================
with tab_invoice:
    if not st.session_state.last_invoice:
        st.info("Chưa có hóa đơn nào được tạo. Hãy đặt món ở tab **Thực Đơn** và thanh toán ở tab **Giỏ Hàng & Thanh Toán**.")
    else:
        inv = st.session_state.last_invoice
        st.success(f"Hóa đơn **{inv['order_id']}** đã sẵn sàng!")
        st.markdown(f"<div class='invoice-box'>{inv['text']}</div>", unsafe_allow_html=True)
        st.download_button(
            label="🖨️ Tải hóa đơn để in (.txt)",
            data=inv["text"].encode("utf-8"),
            file_name=f"hoa_don_{inv['order_id']}.txt",
            mime="text/plain",
            type="primary",
        )

        if len(st.session_state.orders) > 1:
            with st.expander("Xem các hóa đơn trước đó"):
                for old_inv in reversed(st.session_state.orders[:-1]):
                    st.markdown(f"**Mã đơn: {old_inv['order_id']}**")
                    st.code(old_inv["text"], language=None)
