from datetime import datetime
from datetime import datetime
import os
import streamlit as st

try:
    from google import genai
    GENAI_AVAILABLE = True
except ImportError:
    genai = None
    GENAI_AVAILABLE = False

GEMINI_MODEL = "gemini-3.5-flash-lite"

st.set_page_config(
    page_title="Cây cà-lem của 2 anh zai",
    page_icon="🍨",
    layout="wide",
)

# --- CSS TƯƠNG PHẢN CAO & ĐỒNG NHẤT KÍCH THƯỚC CARD ---
st.markdown(
    """
    <style>
        .stApp {
            background: #fff7f9 !important;
            color: #1f171a !important;
        }
        .stApp p, .stApp span, .stApp label, .stApp li, .stApp div[data-testid="stMarkdownContainer"] {
            color: #1f171a;
        }
        .stApp [data-testid="stMetricLabel"], .stApp [data-testid="stMetricValue"] {
            color: #1f171a !important;
        }
        .stApp .stTextInput input,
        .stApp .stTextArea textarea,
        .stApp .stNumberInput input,
        .stApp .stSelectbox div[data-baseweb="select"] > div {
            background-color: #ffffff !important;
            color: #1f171a !important;
            border: 1.5px solid #e5b8c5 !important;
            border-radius: 10px !important;
        }
        .stApp .stRadio label, .stApp .stCheckbox label {
            color: #1f171a !important;
            font-weight: 600 !important;
        }
        .stApp button[data-baseweb="tab"] {
            color: #4a353c !important;
            font-weight: 700 !important;
        }
        .stApp button[data-baseweb="tab"][aria-selected="true"] {
            color: #c9185b !important;
        }

        .shop-banner {
            position: relative;
            border-radius: 20px;
            overflow: hidden;
            border: 2px solid #f2c4d1;
            margin-bottom: 14px;
            box-shadow: 0 10px 28px rgba(201, 24, 91, 0.12);
        }
        .shop-banner img {
            width: 100%;
            height: 300px;
            object-fit: cover;
            display: block;
        }
        .banner-overlay {
            position: absolute;
            inset: 0;
            background: linear-gradient(90deg, rgba(25, 13, 18, 0.85) 0%, rgba(25, 13, 18, 0.55) 55%, rgba(25, 13, 18, 0.15) 100%);
            display: flex;
            flex-direction: column;
            justify-content: center;
            padding: 28px 34px;
        }
        .banner-badge {
            display: inline-block;
            width: fit-content;
            background: #ff4d8d;
            color: #ffffff !important;
            font-size: 12px;
            font-weight: 800;
            padding: 5px 12px;
            border-radius: 999px;
            margin-bottom: 10px;
        }
        .banner-title {
            color: #ffffff !important;
            font-size: 36px;
            font-weight: 900;
            line-height: 1.15;
            margin: 0 0 8px 0;
        }
        .banner-sub {
            color: #ffeef3 !important;
            font-size: 15px;
            max-width: 620px;
            margin: 0;
        }

        .promo-bar {
            background: linear-gradient(90deg, #ff75a0 0%, #ffa6c1 55%, #ffe0a3 100%);
            color: #241016 !important;
            font-weight: 800;
            text-align: center;
            padding: 11px 16px;
            border-radius: 12px;
            margin: 8px 0 18px 0;
            font-size: 14px;
            border: 1px solid #f09bb4;
        }

        .menu-card {
            background: #ffffff;
            border: 1.5px solid #ecc6d1;
            border-radius: 16px;
            padding: 12px;
            margin-bottom: 6px;
            box-shadow: 0 6px 18px rgba(31, 23, 26, 0.05);
        }
        .menu-img {
            width: 100%;
            height: 190px;
            object-fit: cover;
            border-radius: 12px;
            display: block;
            background: #fde8ef;
        }
        .menu-title {
            color: #1f171a !important;
            font-size: 17px;
            font-weight: 800;
            margin: 10px 0 2px 0;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }
        .menu-meta {
            color: #8c2d50 !important;
            font-size: 12px;
            font-weight: 700;
            margin-bottom: 4px;
        }
        .menu-desc {
            color: #4a3b40 !important;
            font-size: 13px;
            line-height: 1.4;
            height: 36px;
            overflow: hidden;
            display: -webkit-box;
            -webkit-line-clamp: 2;
            -webkit-box-orient: vertical;
            margin-bottom: 8px;
        }
        .price-tag {
            color: #c9185b !important;
            font-size: 19px;
            font-weight: 900;
        }

        .invoice-box {
            background: #ffffff;
            border: 2px dashed #d6336c;
            border-radius: 12px;
            padding: 18px;
            font-family: 'Courier New', monospace;
            white-space: pre-wrap;
            color: #1a1a1a !important;
            font-size: 13px;
            line-height: 1.5;
        }

        div.stButton > button[kind="primary"],
        div[data-testid="stFormSubmitButton"] > button {
            background: linear-gradient(90deg, #e62e6d, #c9185b) !important;
            border: none !important;
            color: #ffffff !important;
            font-weight: 700 !important;
            border-radius: 10px !important;
        }
        div.stButton > button[kind="secondary"] {
            background: #ffffff !important;
            color: #1f171a !important;
            border: 1.5px solid #d9a7b6 !important;
            border-radius: 10px !important;
            font-weight: 700 !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

BANNER_IMG = "https://images.unsplash.com/photo-1567206563064-6f60f40a2b57?auto=format&fit=crop&w=1400&q=80"
FALLBACK_IMG = "https://images.unsplash.com/photo-1497034825429-c343d7c6a68f?auto=format&fit=crop&w=800&q=80"

# --- DỮ LIỆU 9 MÓN KEM ---
PRODUCTS = [
    {
        "id": "strawberry",
        "name": "Kem Dâu Tây Đà Lạt",
        "category": "Kem Trái Cây",
        "rating": "4.9",
        "price_1": 35000,
        "price_2": 62000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?auto=format&fit=crop&w=800&q=80",
        "desc": "Dâu tươi Đà Lạt xay mịn, vị chua ngọt dịu nhẹ.",
    },
    {
        "id": "matcha",
        "name": "Gelato Matcha Nhật Bản",
        "category": "Kem Gelato Ý",
        "rating": "4.8",
        "price_1": 38000,
        "price_2": 68000,
        "promo_29k": False,
        "image": "https://images.unsplash.com/photo-1505394033641-40c6ad1178d7?auto=format&fit=crop&w=800&q=80",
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
        "image": "https://images.unsplash.com/photo-1497034825429-c343d7c6a68f?auto=format&fit=crop&w=800&q=80",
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
        "image": "https://images.unsplash.com/photo-1570197788417-0e82375c9371?auto=format&fit=crop&w=800&q=80",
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
        "image": "https://images.unsplash.com/photo-1501443762994-82bd47bb89a7?auto=format&fit=crop&w=800&q=80",
        "desc": "100% xoài chín tự nhiên, giải nhiệt cực nhanh.",
    },
    {
        "id": "vanilla",
        "name": "Gelato Vani Madagascar",
        "category": "Kem Gelato Ý",
        "rating": "4.7",
        "price_1": 35000,
        "price_2": 62000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1560008581-09826d1de69e?auto=format&fit=crop&w=800&q=80",
        "desc": "Hạt vani thật, thơm dịu và dẻo mịn chuẩn Ý.",
    },
    {
        "id": "coconut",
        "name": "Kem Dừa Non Bến Tre",
        "category": "Kem Ly Đặc Biệt",
        "rating": "4.9",
        "price_1": 39000,
        "price_2": 69000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1516559828984-fb3b99548b21?auto=format&fit=crop&w=800&q=80",
        "desc": "Nước cốt dừa tươi béo thơm kèm cơm dừa non.",
    },
    {
        "id": "tiramisu",
        "name": "Bánh Kem Lạnh Tiramisu",
        "category": "Bánh Kem Lạnh",
        "rating": "4.9",
        "price_1": 44000,
        "price_2": 79000,
        "promo_29k": False,
        "image": "https://images.unsplash.com/photo-1567206563064-6f60f40a2b57?auto=format&fit=crop&w=800&q=80",
        "desc": "Hương espresso đậm đà cùng phô mai Mascarpone.",
    },
    {
        "id": "topping",
        "name": "Combo Topping & Bánh Ốc Quế",
        "category": "Topping",
        "rating": "4.9",
        "price_1": 29000,
        "price_2": 52000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1551024601-bec78aea704b?auto=format&fit=crop&w=800&q=80",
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


def load_gemini_api_key() -> str:
    try:
        if "GEMINI_API_KEY" in st.secrets and str(st.secrets["GEMINI_API_KEY"]).strip():
            return str(st.secrets["GEMINI_API_KEY"]).strip()
    except Exception:
        pass
    return os.getenv("GEMINI_API_KEY", "").strip()


# --- SESSION STATE ---
if "cart" not in st.session_state:
    st.session_state.cart = []
if "coupon_applied" not in st.session_state:
    st.session_state.coupon_applied = False
if "last_invoice" not in st.session_state:
    st.session_state.last_invoice = None
if "orders" not in st.session_state:
    st.session_state.orders = []
if "GEMINI_API_KEY" not in st.session_state:
    st.session_state.GEMINI_API_KEY = load_gemini_api_key()
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        {
            "role": "assistant",
            "content": "Chào bạn! Mình là trợ lý của **Cây cà-lem của 2 anh zai**. Bạn muốn gợi ý vị kem, giá, combo hay mã **KEM29K** thì nhập câu hỏi rồi bấm **Hỏi** nhé!",
        }
    ]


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


def build_menu_context() -> str:
    lines = []
    for p in PRODUCTS:
        tag = " (có ưu đãi 29K cho 1 viên)" if p["promo_29k"] else ""
        lines.append(
            f"- {p['name']} [{p['category']}]: 1 viên {format_vnd(p['price_1'])}, "
            f"2 viên {format_vnd(p['price_2'])}{tag}. Mô tả: {p['desc']}"
        )
    return "\n".join(lines)


def ask_gemini_chatbot(question: str, api_key: str) -> str:
    if not GENAI_AVAILABLE or genai is None:
        return (
            "Thiếu thư viện `google-genai`. Hãy push `requirements.txt` lên GitHub "
            "rồi bấm **Manage app → Reboot app**."
        )

    key = (api_key or "").strip()
    if not key:
        return "Chưa có `GEMINI_API_KEY` trong Secrets hoặc sidebar."

    system_instruction = (
        "Bạn là nhân viên tư vấn thân thiện của quán 'Cây cà-lem của 2 anh zai'. "
        "Hãy trả lời ngắn gọn, rõ ràng bằng tiếng Việt dựa trên thực đơn sau:\n"
        f"{build_menu_context()}\n"
        "Khuyến mãi: Đồng giá 29K (14:00-17:00), mã KEM29K giảm 15%, miễn phí giao đá khô từ 100.000đ (dưới 100k phí 15.000đ). "
        "Hotline: 1900 6789."
    )

    contents = []
    for msg in st.session_state.chat_history[-6:]:
        role = "user" if msg["role"] == "user" else "model"
        contents.append({"role": role, "parts": [{"text": msg["content"]}]})
    contents.append({"role": "user", "parts": [{"text": question}]})

    use_vertex = key.startswith("AQ.")
    try:
        client = genai.Client(vertexai=True, api_key=key) if use_vertex else genai.Client(api_key=key)
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=contents,
            config={"system_instruction": system_instruction},
        )
        return (response.text or "Mình chưa nhận được phản hồi, bạn thử hỏi lại nhé.").strip()
    except Exception as exc:
        return f"Lỗi gọi Gemini ({GEMINI_MODEL}): {exc}"


def submit_chat_question(question: str):
    q = (question or "").strip()
    if not q:
        st.warning("Vui lòng nhập câu hỏi trước khi bấm **Hỏi**.")
        return
    st.session_state.chat_history.append({"role": "user", "content": q})
    answer = ask_gemini_chatbot(q, st.session_state.GEMINI_API_KEY)
    st.session_state.chat_history.append({"role": "assistant", "content": answer})


def build_invoice_text(
    order_id: str,
    customer: str,
    phone: str,
    address: str,
    note: str,
    items: list,
    subtotal: int,
    discount: int,
    shipping: int,
    total: int,
) -> str:
    now_str = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    lines = [
        "==========================================",
        "      CÂY CÀ-LEM CỦA 2 ANH ZAI            ",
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
    lines.extend([
        "------------------------------------------",
        "SẢN PHẨM",
    ])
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
        "   Cảm ơn bạn đã ủng hộ 2 anh zai!        ",
    ])
    return "\n".join(lines)


# --- SIDEBAR ---
with st.sidebar:
    st.markdown("### ⚙️ Cấu hình Gemini")
    st.caption(f"Model: `{GEMINI_MODEL}`")
    if not GENAI_AVAILABLE:
        st.error("Chưa cài `google-genai`. Hãy kiểm tra `requirements.txt` và Reboot app.")
    st.session_state.GEMINI_API_KEY = st.text_input(
        "GEMINI_API_KEY",
        value=st.session_state.GEMINI_API_KEY,
        type="password",
    ).strip()
    if st.button("Xóa lịch sử chat", use_container_width=True):
        st.session_state.chat_history = st.session_state.chat_history[:1]
        st.rerun()

# --- HEADER ---
total_qty = sum(item["qty"] for item in st.session_state.cart)
h1, h2 = st.columns([4, 1], vertical_alignment="center")
with h1:
    st.markdown("## 🍨 Cây cà-lem của 2 anh zai")
    st.caption("Gelato & kem tươi thủ công • Giao đá khô giữ lạnh 15 phút • Hotline: 1900 6789")
with h2:
    st.metric("Giỏ hàng", f"{total_qty} món")

# --- BANNER CHÍNH ---
st.markdown(
    f"""
    <div class="shop-banner">
        <img src="{BANNER_IMG}" onerror="this.src='{FALLBACK_IMG}';" alt="Banner Cây cà-lem của 2 anh zai">
        <div class="banner-overlay">
            <span class="banner-badge">🍨 MÁT LẠNH TỪNG MUỖNG • THỦ CÔNG MỖI NGÀY</span>
            <h1 class="banner-title">Cây cà-lem của 2 anh zai</h1>
            <p class="banner-sub">9 vị kem gelato, trái cây tươi, bánh kem lạnh &amp; topping. Đóng gói đá khô giữ lạnh giao tận nơi.</p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="promo-bar">🔥 ĐỒNG GIÁ 29K (14:00 - 17:00) &nbsp;|&nbsp; Mã <u>KEM29K</u> giảm 15% &nbsp;|&nbsp; Freeship đá khô từ 100.000đ</div>',
    unsafe_allow_html=True,
)

# --- TABS CHÍNH ---
tab_menu, tab_cart, tab_invoice, tab_chat = st.tabs([
    f"🍨 Thực Đơn ({len(PRODUCTS)} món)",
    f"🛒 Giỏ Hàng & Thanh Toán ({total_qty})",
    "🧾 Hóa Đơn",
    "🤖 Chatbot Gemini",
])

# ==================== TAB 1: THỰC ĐƠN ====================
with tab_menu:
    c_search, c_cat, c_promo = st.columns([2.2, 2.0, 1.0], vertical_alignment="center")
    with c_search:
        search_query = st.text_input("Tìm kiếm", placeholder="Tìm tên vị kem (VD: dâu, matcha, dừa...)", label_visibility="collapsed")
    with c_cat:
        selected_cat = st.selectbox("Danh mục", CATEGORIES, label_visibility="collapsed")
    with c_promo:
        promo_only = st.checkbox("Chỉ lọc vị 29K", value=False)

    filtered = [
        p
        for p in PRODUCTS
        if (selected_cat == "Tất cả" or p["category"] == selected_cat)
        and (not promo_only or p["promo_29k"])
        and (
            not search_query.strip()
            or search_query.lower() in p["name"].lower()
            or search_query.lower() in p["desc"].lower()
        )
    ]

    if not filtered:
        st.info("Không tìm thấy món kem phù hợp. Hãy thử đổi bộ lọc hoặc xóa từ khóa.")
    else:
        for row_start in range(0, len(filtered), 3):
            cols = st.columns(3)
            for col_idx, product in enumerate(filtered[row_start : row_start + 3]):
                with cols[col_idx]:
                    size_choice = st.radio(
                        "Quy cách",
                        ["1 viên", "2 viên"],
                        horizontal=True,
                        key=f"size_{product['id']}",
                        label_visibility="collapsed",
                    )
                    unit_price = product["price_1"] if size_choice == "1 viên" else product["price_2"]
                    if promo_only and product["promo_29k"] and size_choice == "1 viên":
                        unit_price = 29000

                    st.markdown(
                        f"""
                        <div class="menu-card">
                            <img class="menu-img" src="{product['image']}" onerror="this.src='{FALLBACK_IMG}';" alt="{product['name']}">
                            <div class="menu-meta">{product['category']} · ⭐ {product['rating']}</div>
                            <div class="menu-title">{product['name']}</div>
                            <div class="menu-desc">{product['desc']}</div>
                            <div class="price-tag">{format_vnd(unit_price)}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                    if st.button("Thêm vào giỏ", key=f"add_{product['id']}", type="primary", use_container_width=True):
                        add_to_cart(product, size_choice, unit_price)
                        st.toast(f"Đã thêm {product['name']} ({size_choice})")
                        st.rerun()

# ==================== TAB 2: GIỎ HÀNG & THANH TOÁN ====================
with tab_cart:
    if not st.session_state.cart:
        st.info("Giỏ hàng đang trống. Hãy chọn món ở tab **Thực Đơn**.")
    else:
        left_col, right_col = st.columns([1.35, 1], gap="large")

        with left_col:
            st.subheader("Danh sách món đã chọn")
            subtotal = 0
            for i, item in enumerate(st.session_state.cart):
                line_total = item["unit_price"] * item["qty"]
                subtotal += line_total
                with st.container(border=True):
                    c1, c2, c3, c4 = st.columns([3.3, 1.5, 1.7, 0.8], vertical_alignment="center")
                    c1.markdown(f"**{item['name']}**  \n{item['size']} • {format_vnd(item['unit_price'])}")
                    new_qty = c2.number_input(
                        "Số lượng",
                        min_value=0,
                        max_value=50,
                        value=item["qty"],
                        key=f"qty_{item['key']}",
                        label_visibility="collapsed",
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

            m1, m2 = st.columns([2.2, 1], vertical_alignment="bottom")
            with m1:
                coupon_input = st.text_input(
                    "Mã giảm giá (thử: KEM29K)",
                    value="KEM29K" if st.session_state.coupon_applied else "",
                )
            with m2:
                if st.button("Áp dụng mã", use_container_width=True):
                    if coupon_input.strip().upper() == "KEM29K":
                        st.session_state.coupon_applied = True
                        st.success("Đã áp dụng mã KEM29K (-15%).")
                    else:
                        st.session_state.coupon_applied = False
                        st.error("Mã không hợp lệ.")

        with right_col:
            st.subheader("Địa chỉ giao hàng & Thanh toán")
            discount = int(subtotal * 0.15) if st.session_state.coupon_applied else 0
            shipping = 0 if subtotal >= 100000 else 15000
            total = max(0, subtotal - discount + shipping)

            with st.form("checkout_form"):
                customer_name = st.text_input("Họ và tên *", placeholder="VD: Nguyễn Minh Anh")
                customer_phone = st.text_input("Số điện thoại *", placeholder="VD: 0901234567")
                customer_address = st.text_area("Địa chỉ giao hàng chi tiết *", placeholder="Số nhà, đường, phường/xã, quận/huyện...")
                order_note = st.text_input("Ghi chú", placeholder="VD: Thêm đá khô, kèm muỗng")

                st.divider()
                st.write(f"Tạm tính: **{format_vnd(subtotal)}**")
                st.write(f"Giảm giá: **-{format_vnd(discount)}**")
                st.write(f"Phí giao đá khô: **{format_vnd(shipping)}**")
                st.markdown(f"### Tổng thanh toán: {format_vnd(total)}")

                submitted = st.form_submit_button("Thanh toán & In hóa đơn", use_container_width=True)
                if submitted:
                    if not customer_name.strip() or not customer_phone.strip() or not customer_address.strip():
                        st.warning("Vui lòng nhập đầy đủ Họ tên, Số điện thoại và Địa chỉ giao hàng.")
                    else:
                        order_id = f"CL2A-{datetime.now().strftime('%H%M%S')}"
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
                        st.session_state.last_invoice = {"order_id": order_id, "text": invoice_text}
                        st.session_state.orders.append(st.session_state.last_invoice)
                        st.session_state.cart = []
                        st.session_state.coupon_applied = False
                        st.success(f"Đã tạo hóa đơn **{order_id}**. Mở tab **Hóa Đơn** để xem và tải in.")

# ==================== TAB 3: HÓA ĐƠN ====================
with tab_invoice:
    if not st.session_state.last_invoice:
        st.info("Chưa có hóa đơn nào. Hãy thanh toán ở tab **Giỏ Hàng & Thanh Toán**.")
    else:
        inv = st.session_state.last_invoice
        st.success(f"Hóa đơn **{inv['order_id']}**")
        st.markdown(f"<div class='invoice-box'>{inv['text']}</div>", unsafe_allow_html=True)
        st.download_button(
            label="🖨️ Tải hóa đơn để in (.txt)",
            data=inv["text"].encode("utf-8"),
            file_name=f"hoa_don_{inv['order_id']}.txt",
            mime="text/plain",
            type="primary",
        )

# ==================== TAB 4: CHATBOT GEMINI (1 CHỖ DUY NHẤT) ====================
with tab_chat:
    st.subheader(f"Tư vấn cùng Gemini (`{GEMINI_MODEL}`)")
    if not GENAI_AVAILABLE:
        st.warning("Môi trường hiện tại thiếu `google-genai`. Hãy push `requirements.txt` lên GitHub rồi bấm **Manage app → Reboot app**.")
    q_col, b_col = st.columns([5, 1], vertical_alignment="bottom")
    with q_col:
        chat_question = st.text_input(
            "Nhập câu hỏi",
            placeholder="VD: Gợi ý 2 vị kem cho người thích chua ngọt, tổng khoảng 80k...",
            label_visibility="collapsed",
            key="tab_chat_input",
        )
    with b_col:
        if st.button("Hỏi", type="primary", use_container_width=True, key="tab_chat_ask_btn"):
            submit_chat_question(chat_question)
            st.rerun()

    st.divider()
    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
import streamlit as st

try:
    from google import genai
    GENAI_AVAILABLE = True
except ImportError:
    genai = None
    GENAI_AVAILABLE = False

GEMINI_MODEL = "gemini-3.5-flash-lite"

st.set_page_config(
    page_title="Cây cà-lem của 2 anh zai",
    page_icon="🍨",
    layout="wide",
)

# --- CSS TƯƠNG PHẢN CAO & ĐỒNG NHẤT KÍCH THƯỚC CARD ---
st.markdown(
    """
    <style>
        .stApp {
            background: #fff7f9 !important;
            color: #1f171a !important;
        }
        .stApp p, .stApp span, .stApp label, .stApp li, .stApp div[data-testid="stMarkdownContainer"] {
            color: #1f171a;
        }
        .stApp [data-testid="stMetricLabel"], .stApp [data-testid="stMetricValue"] {
            color: #1f171a !important;
        }
        .stApp .stTextInput input,
        .stApp .stTextArea textarea,
        .stApp .stNumberInput input,
        .stApp .stSelectbox div[data-baseweb="select"] > div {
            background-color: #ffffff !important;
            color: #1f171a !important;
            border: 1.5px solid #e5b8c5 !important;
            border-radius: 10px !important;
        }
        .stApp .stRadio label, .stApp .stCheckbox label {
            color: #1f171a !important;
            font-weight: 600 !important;
        }
        .stApp button[data-baseweb="tab"] {
            color: #4a353c !important;
            font-weight: 700 !important;
        }
        .stApp button[data-baseweb="tab"][aria-selected="true"] {
            color: #c9185b !important;
        }

        .shop-banner {
            position: relative;
            border-radius: 20px;
            overflow: hidden;
            border: 2px solid #f2c4d1;
            margin-bottom: 14px;
            box-shadow: 0 10px 28px rgba(201, 24, 91, 0.12);
        }
        .shop-banner img {
            width: 100%;
            height: 300px;
            object-fit: cover;
            display: block;
        }
        .banner-overlay {
            position: absolute;
            inset: 0;
            background: linear-gradient(90deg, rgba(25, 13, 18, 0.85) 0%, rgba(25, 13, 18, 0.55) 55%, rgba(25, 13, 18, 0.15) 100%);
            display: flex;
            flex-direction: column;
            justify-content: center;
            padding: 28px 34px;
        }
        .banner-badge {
            display: inline-block;
            width: fit-content;
            background: #ff4d8d;
            color: #ffffff !important;
            font-size: 12px;
            font-weight: 800;
            padding: 5px 12px;
            border-radius: 999px;
            margin-bottom: 10px;
        }
        .banner-title {
            color: #ffffff !important;
            font-size: 36px;
            font-weight: 900;
            line-height: 1.15;
            margin: 0 0 8px 0;
        }
        .banner-sub {
            color: #ffeef3 !important;
            font-size: 15px;
            max-width: 620px;
            margin: 0;
        }

        .promo-bar {
            background: linear-gradient(90deg, #ff75a0 0%, #ffa6c1 55%, #ffe0a3 100%);
            color: #241016 !important;
            font-weight: 800;
            text-align: center;
            padding: 11px 16px;
            border-radius: 12px;
            margin: 8px 0 18px 0;
            font-size: 14px;
            border: 1px solid #f09bb4;
        }

        .menu-card {
            background: #ffffff;
            border: 1.5px solid #ecc6d1;
            border-radius: 16px;
            padding: 12px;
            margin-bottom: 6px;
            box-shadow: 0 6px 18px rgba(31, 23, 26, 0.05);
        }
        .menu-img {
            width: 100%;
            height: 190px;
            object-fit: cover;
            border-radius: 12px;
            display: block;
            background: #fde8ef;
        }
        .menu-title {
            color: #1f171a !important;
            font-size: 17px;
            font-weight: 800;
            margin: 10px 0 2px 0;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }
        .menu-meta {
            color: #8c2d50 !important;
            font-size: 12px;
            font-weight: 700;
            margin-bottom: 4px;
        }
        .menu-desc {
            color: #4a3b40 !important;
            font-size: 13px;
            line-height: 1.4;
            height: 36px;
            overflow: hidden;
            display: -webkit-box;
            -webkit-line-clamp: 2;
            -webkit-box-orient: vertical;
            margin-bottom: 8px;
        }
        .price-tag {
            color: #c9185b !important;
            font-size: 19px;
            font-weight: 900;
        }

        .invoice-box {
            background: #ffffff;
            border: 2px dashed #d6336c;
            border-radius: 12px;
            padding: 18px;
            font-family: 'Courier New', monospace;
            white-space: pre-wrap;
            color: #1a1a1a !important;
            font-size: 13px;
            line-height: 1.5;
        }

        div.stButton > button[kind="primary"],
        div[data-testid="stFormSubmitButton"] > button {
            background: linear-gradient(90deg, #e62e6d, #c9185b) !important;
            border: none !important;
            color: #ffffff !important;
            font-weight: 700 !important;
            border-radius: 10px !important;
        }
        div.stButton > button[kind="secondary"] {
            background: #ffffff !important;
            color: #1f171a !important;
            border: 1.5px solid #d9a7b6 !important;
            border-radius: 10px !important;
            font-weight: 700 !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

BANNER_IMG = "https://images.unsplash.com/photo-1567206563064-6f60f40a2b57?auto=format&fit=crop&w=1400&q=80"
FALLBACK_IMG = "https://images.unsplash.com/photo-1497034825429-c343d7c6a68f?auto=format&fit=crop&w=800&q=80"

# --- DỮ LIỆU 9 MÓN KEM ---
PRODUCTS = [
    {
        "id": "strawberry",
        "name": "Kem Dâu Tây Đà Lạt",
        "category": "Kem Trái Cây",
        "rating": "4.9",
        "price_1": 35000,
        "price_2": 62000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?auto=format&fit=crop&w=800&q=80",
        "desc": "Dâu tươi Đà Lạt xay mịn, vị chua ngọt dịu nhẹ.",
    },
    {
        "id": "matcha",
        "name": "Gelato Matcha Nhật Bản",
        "category": "Kem Gelato Ý",
        "rating": "4.8",
        "price_1": 38000,
        "price_2": 68000,
        "promo_29k": False,
        "image": "https://images.unsplash.com/photo-1505394033641-40c6ad1178d7?auto=format&fit=crop&w=800&q=80",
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
        "image": "https://images.unsplash.com/photo-1497034825429-c343d7c6a68f?auto=format&fit=crop&w=800&q=80",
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
        "image": "https://images.unsplash.com/photo-1570197788417-0e82375c9371?auto=format&fit=crop&w=800&q=80",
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
        "image": "https://images.unsplash.com/photo-1501443762994-82bd47bb89a7?auto=format&fit=crop&w=800&q=80",
        "desc": "100% xoài chín tự nhiên, giải nhiệt cực nhanh.",
    },
    {
        "id": "vanilla",
        "name": "Gelato Vani Madagascar",
        "category": "Kem Gelato Ý",
        "rating": "4.7",
        "price_1": 35000,
        "price_2": 62000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1560008581-09826d1de69e?auto=format&fit=crop&w=800&q=80",
        "desc": "Hạt vani thật, thơm dịu và dẻo mịn chuẩn Ý.",
    },
    {
        "id": "coconut",
        "name": "Kem Dừa Non Bến Tre",
        "category": "Kem Ly Đặc Biệt",
        "rating": "4.9",
        "price_1": 39000,
        "price_2": 69000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1516559828984-fb3b99548b21?auto=format&fit=crop&w=800&q=80",
        "desc": "Nước cốt dừa tươi béo thơm kèm cơm dừa non.",
    },
    {
        "id": "tiramisu",
        "name": "Bánh Kem Lạnh Tiramisu",
        "category": "Bánh Kem Lạnh",
        "rating": "4.9",
        "price_1": 44000,
        "price_2": 79000,
        "promo_29k": False,
        "image": "https://images.unsplash.com/photo-1567206563064-6f60f40a2b57?auto=format&fit=crop&w=800&q=80",
        "desc": "Hương espresso đậm đà cùng phô mai Mascarpone.",
    },
    {
        "id": "topping",
        "name": "Combo Topping & Bánh Ốc Quế",
        "category": "Topping",
        "rating": "4.9",
        "price_1": 29000,
        "price_2": 52000,
        "promo_29k": True,
        "image": "https://images.unsplash.com/photo-1551024601-bec78aea704b?auto=format&fit=crop&w=800&q=80",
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


def load_gemini_api_key() -> str:
    try:
        if "GEMINI_API_KEY" in st.secrets and str(st.secrets["GEMINI_API_KEY"]).strip():
            return str(st.secrets["GEMINI_API_KEY"]).strip()
    except Exception:
        pass
    return os.getenv("GEMINI_API_KEY", "").strip()


# --- SESSION STATE ---
if "cart" not in st.session_state:
    st.session_state.cart = []
if "coupon_applied" not in st.session_state:
    st.session_state.coupon_applied = False
if "last_invoice" not in st.session_state:
    st.session_state.last_invoice = None
if "orders" not in st.session_state:
    st.session_state.orders = []
if "GEMINI_API_KEY" not in st.session_state:
    st.session_state.GEMINI_API_KEY = load_gemini_api_key()
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        {
            "role": "assistant",
            "content": "Chào bạn! Mình là trợ lý của **Cây cà-lem của 2 anh zai**. Bạn muốn gợi ý vị kem, giá, combo hay mã **KEM29K** thì nhập câu hỏi rồi bấm **Hỏi** nhé!",
        }
    ]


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


def build_menu_context() -> str:
    lines = []
    for p in PRODUCTS:
        tag = " (có ưu đãi 29K cho 1 viên)" if p["promo_29k"] else ""
        lines.append(
            f"- {p['name']} [{p['category']}]: 1 viên {format_vnd(p['price_1'])}, "
            f"2 viên {format_vnd(p['price_2'])}{tag}. Mô tả: {p['desc']}"
        )
    return "\n".join(lines)


def ask_gemini_chatbot(question: str, api_key: str) -> str:
    if not GENAI_AVAILABLE or genai is None:
        return (
            "Thiếu thư viện `google-genai`. Hãy push `requirements.txt` lên GitHub "
            "rồi bấm **Manage app → Reboot app**."
        )

    key = (api_key or "").strip()
    if not key:
        return "Chưa có `GEMINI_API_KEY` trong Secrets hoặc sidebar."

    system_instruction = (
        "Bạn là nhân viên tư vấn thân thiện của quán 'Cây cà-lem của 2 anh zai'. "
        "Hãy trả lời ngắn gọn, rõ ràng bằng tiếng Việt dựa trên thực đơn sau:\n"
        f"{build_menu_context()}\n"
        "Khuyến mãi: Đồng giá 29K (14:00-17:00), mã KEM29K giảm 15%, miễn phí giao đá khô từ 100.000đ (dưới 100k phí 15.000đ). "
        "Hotline: 1900 6789."
    )

    contents = []
    for msg in st.session_state.chat_history[-6:]:
        role = "user" if msg["role"] == "user" else "model"
        contents.append({"role": role, "parts": [{"text": msg["content"]}]})
    contents.append({"role": "user", "parts": [{"text": question}]})

    use_vertex = key.startswith("AQ.")
    try:
        client = genai.Client(vertexai=True, api_key=key) if use_vertex else genai.Client(api_key=key)
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=contents,
            config={"system_instruction": system_instruction},
        )
        return (response.text or "Mình chưa nhận được phản hồi, bạn thử hỏi lại nhé.").strip()
    except Exception as exc:
        return f"Lỗi gọi Gemini ({GEMINI_MODEL}): {exc}"


def submit_chat_question(question: str):
    q = (question or "").strip()
    if not q:
        st.warning("Vui lòng nhập câu hỏi trước khi bấm **Hỏi**.")
        return
    st.session_state.chat_history.append({"role": "user", "content": q})
    answer = ask_gemini_chatbot(q, st.session_state.GEMINI_API_KEY)
    st.session_state.chat_history.append({"role": "assistant", "content": answer})


def build_invoice_text(
    order_id: str,
    customer: str,
    phone: str,
    address: str,
    note: str,
    items: list,
    subtotal: int,
    discount: int,
    shipping: int,
    total: int,
) -> str:
    now_str = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    lines = [
        "==========================================",
        "      CÂY CÀ-LEM CỦA 2 ANH ZAI            ",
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
    lines.extend([
        "------------------------------------------",
        "SẢN PHẨM",
    ])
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
        "   Cảm ơn bạn đã ủng hộ 2 anh zai!        ",
    ])
    return "\n".join(lines)


# --- SIDEBAR ---
with st.sidebar:
    st.markdown("### ⚙️ Cấu hình Gemini")
    st.caption(f"Model: `{GEMINI_MODEL}`")
    if not GENAI_AVAILABLE:
        st.error("Chưa cài `google-genai`. Hãy kiểm tra `requirements.txt` và Reboot app.")
    st.session_state.GEMINI_API_KEY = st.text_input(
        "GEMINI_API_KEY",
        value=st.session_state.GEMINI_API_KEY,
        type="password",
    ).strip()
    if st.button("Xóa lịch sử chat", use_container_width=True):
        st.session_state.chat_history = st.session_state.chat_history[:1]
        st.rerun()

# --- HEADER ---
total_qty = sum(item["qty"] for item in st.session_state.cart)
h1, h2 = st.columns([4, 1], vertical_alignment="center")
with h1:
    st.markdown("## 🍨 Cây cà-lem của 2 anh zai")
    st.caption("Gelato & kem tươi thủ công • Giao đá khô giữ lạnh 15 phút • Hotline: 1900 6789")
with h2:
    st.metric("Giỏ hàng", f"{total_qty} món")

# --- BANNER CHÍNH ---
st.markdown(
    f"""
    <div class="shop-banner">
        <img src="{BANNER_IMG}" onerror="this.src='{FALLBACK_IMG}';" alt="Banner Cây cà-lem của 2 anh zai">
        <div class="banner-overlay">
            <span class="banner-badge">🍨 MÁT LẠNH TỪNG MUỖNG • THỦ CÔNG MỖI NGÀY</span>
            <h1 class="banner-title">Cây cà-lem của 2 anh zai</h1>
            <p class="banner-sub">9 vị kem gelato, trái cây tươi, bánh kem lạnh &amp; topping. Đóng gói đá khô giữ lạnh giao tận nơi.</p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="promo-bar">🔥 ĐỒNG GIÁ 29K (14:00 - 17:00) &nbsp;|&nbsp; Mã <u>KEM29K</u> giảm 15% &nbsp;|&nbsp; Freeship đá khô từ 100.000đ</div>',
    unsafe_allow_html=True,
)

# --- TABS CHÍNH ---
tab_menu, tab_cart, tab_invoice, tab_chat = st.tabs([
    f"🍨 Thực Đơn ({len(PRODUCTS)} món)",
    f"🛒 Giỏ Hàng & Thanh Toán ({total_qty})",
    "🧾 Hóa Đơn",
    "🤖 Chatbot Gemini",
])

# ==================== TAB 1: THỰC ĐƠN ====================
with tab_menu:
    c_search, c_cat, c_promo = st.columns([2.2, 2.0, 1.0], vertical_alignment="center")
    with c_search:
        search_query = st.text_input("Tìm kiếm", placeholder="Tìm tên vị kem (VD: dâu, matcha, dừa...)", label_visibility="collapsed")
    with c_cat:
        selected_cat = st.selectbox("Danh mục", CATEGORIES, label_visibility="collapsed")
    with c_promo:
        promo_only = st.checkbox("Chỉ lọc vị 29K", value=False)

    filtered = [
        p
        for p in PRODUCTS
        if (selected_cat == "Tất cả" or p["category"] == selected_cat)
        and (not promo_only or p["promo_29k"])
        and (
            not search_query.strip()
            or search_query.lower() in p["name"].lower()
            or search_query.lower() in p["desc"].lower()
        )
    ]

    if not filtered:
        st.info("Không tìm thấy món kem phù hợp. Hãy thử đổi bộ lọc hoặc xóa từ khóa.")
    else:
        for row_start in range(0, len(filtered), 3):
            cols = st.columns(3)
            for col_idx, product in enumerate(filtered[row_start : row_start + 3]):
                with cols[col_idx]:
                    size_choice = st.radio(
                        "Quy cách",
                        ["1 viên", "2 viên"],
                        horizontal=True,
                        key=f"size_{product['id']}",
                        label_visibility="collapsed",
                    )
                    unit_price = product["price_1"] if size_choice == "1 viên" else product["price_2"]
                    if promo_only and product["promo_29k"] and size_choice == "1 viên":
                        unit_price = 29000

                    st.markdown(
                        f"""
                        <div class="menu-card">
                            <img class="menu-img" src="{product['image']}" onerror="this.src='{FALLBACK_IMG}';" alt="{product['name']}">
                            <div class="menu-meta">{product['category']} · ⭐ {product['rating']}</div>
                            <div class="menu-title">{product['name']}</div>
                            <div class="menu-desc">{product['desc']}</div>
                            <div class="price-tag">{format_vnd(unit_price)}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                    if st.button("Thêm vào giỏ", key=f"add_{product['id']}", type="primary", use_container_width=True):
                        add_to_cart(product, size_choice, unit_price)
                        st.toast(f"Đã thêm {product['name']} ({size_choice})")
                        st.rerun()

# ==================== TAB 2: GIỎ HÀNG & THANH TOÁN ====================
with tab_cart:
    if not st.session_state.cart:
        st.info("Giỏ hàng đang trống. Hãy chọn món ở tab **Thực Đơn**.")
    else:
        left_col, right_col = st.columns([1.35, 1], gap="large")

        with left_col:
            st.subheader("Danh sách món đã chọn")
            subtotal = 0
            for i, item in enumerate(st.session_state.cart):
                line_total = item["unit_price"] * item["qty"]
                subtotal += line_total
                with st.container(border=True):
                    c1, c2, c3, c4 = st.columns([3.3, 1.5, 1.7, 0.8], vertical_alignment="center")
                    c1.markdown(f"**{item['name']}**  \n{item['size']} • {format_vnd(item['unit_price'])}")
                    new_qty = c2.number_input(
                        "Số lượng",
                        min_value=0,
                        max_value=50,
                        value=item["qty"],
                        key=f"qty_{item['key']}",
                        label_visibility="collapsed",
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

            m1, m2 = st.columns([2.2, 1], vertical_alignment="bottom")
            with m1:
                coupon_input = st.text_input(
                    "Mã giảm giá (thử: KEM29K)",
                    value="KEM29K" if st.session_state.coupon_applied else "",
                )
            with m2:
                if st.button("Áp dụng mã", use_container_width=True):
                    if coupon_input.strip().upper() == "KEM29K":
                        st.session_state.coupon_applied = True
                        st.success("Đã áp dụng mã KEM29K (-15%).")
                    else:
                        st.session_state.coupon_applied = False
                        st.error("Mã không hợp lệ.")

        with right_col:
            st.subheader("Địa chỉ giao hàng & Thanh toán")
            discount = int(subtotal * 0.15) if st.session_state.coupon_applied else 0
            shipping = 0 if subtotal >= 100000 else 15000
            total = max(0, subtotal - discount + shipping)

            with st.form("checkout_form"):
                customer_name = st.text_input("Họ và tên *", placeholder="VD: Nguyễn Minh Anh")
                customer_phone = st.text_input("Số điện thoại *", placeholder="VD: 0901234567")
                customer_address = st.text_area("Địa chỉ giao hàng chi tiết *", placeholder="Số nhà, đường, phường/xã, quận/huyện...")
                order_note = st.text_input("Ghi chú", placeholder="VD: Thêm đá khô, kèm muỗng")

                st.divider()
                st.write(f"Tạm tính: **{format_vnd(subtotal)}**")
                st.write(f"Giảm giá: **-{format_vnd(discount)}**")
                st.write(f"Phí giao đá khô: **{format_vnd(shipping)}**")
                st.markdown(f"### Tổng thanh toán: {format_vnd(total)}")

                submitted = st.form_submit_button("Thanh toán & In hóa đơn", use_container_width=True)
                if submitted:
                    if not customer_name.strip() or not customer_phone.strip() or not customer_address.strip():
                        st.warning("Vui lòng nhập đầy đủ Họ tên, Số điện thoại và Địa chỉ giao hàng.")
                    else:
                        order_id = f"CL2A-{datetime.now().strftime('%H%M%S')}"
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
                        st.session_state.last_invoice = {"order_id": order_id, "text": invoice_text}
                        st.session_state.orders.append(st.session_state.last_invoice)
                        st.session_state.cart = []
                        st.session_state.coupon_applied = False
                        st.success(f"Đã tạo hóa đơn **{order_id}**. Mở tab **Hóa Đơn** để xem và tải in.")

# ==================== TAB 3: HÓA ĐƠN ====================
with tab_invoice:
    if not st.session_state.last_invoice:
        st.info("Chưa có hóa đơn nào. Hãy thanh toán ở tab **Giỏ Hàng & Thanh Toán**.")
    else:
        inv = st.session_state.last_invoice
        st.success(f"Hóa đơn **{inv['order_id']}**")
        st.markdown(f"<div class='invoice-box'>{inv['text']}</div>", unsafe_allow_html=True)
        st.download_button(
            label="🖨️ Tải hóa đơn để in (.txt)",
            data=inv["text"].encode("utf-8"),
            file_name=f"hoa_don_{inv['order_id']}.txt",
            mime="text/plain",
            type="primary",
        )

# ==================== TAB 4: CHATBOT GEMINI (1 CHỖ DUY NHẤT) ====================
with tab_chat:
    st.subheader(f"Tư vấn cùng Gemini (`{GEMINI_MODEL}`)")
    if not GENAI_AVAILABLE:
        st.warning("Môi trường hiện tại thiếu `google-genai`. Hãy push `requirements.txt` lên GitHub rồi bấm **Manage app → Reboot app**.")
    q_col, b_col = st.columns([5, 1], vertical_alignment="bottom")
    with q_col:
        chat_question = st.text_input(
            "Nhập câu hỏi",
            placeholder="VD: Gợi ý 2 vị kem cho người thích chua ngọt, tổng khoảng 80k...",
            label_visibility="collapsed",
            key="tab_chat_input",
        )
    with b_col:
        if st.button("Hỏi", type="primary", use_container_width=True, key="tab_chat_ask_btn"):
            submit_chat_question(chat_question)
            st.rerun()

    st.divider()
    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
