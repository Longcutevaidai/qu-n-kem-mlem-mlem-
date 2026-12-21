import os
import re
from datetime import datetime
import streamlit as st

try:
    from google import genai
    from google.genai import types
    GENAI_AVAILABLE = True
except ImportError:
    genai = None
    types = None
    GENAI_AVAILABLE = False

GEMINI_MODEL = "gemini-3.5-flash-lite"

st.set_page_config(
    page_title="Cây Cà-Lem Của 2 Anh Zai - Artisanal Gelato & Sweets",
    page_icon="🍦",
    layout="wide",
    initial_sidebar_state="expanded",
)

CATEGORIES = [
    "Tất cả",
    "Kem Gelato Ý",
    "Kem Trái Cây",
    "Kem Ly Đặc Biệt",
    "Bánh Kem Lạnh",
    "Topping",
]

PRODUCTS = [
    {
        "id": 1,
        "name": "Kem Dâu Tây Đà Lạt",
        "category": "Kem Trái Cây",
        "desc": "Dâu tây tươi hái vườn Đà Lạt, vị chua ngọt dịu nhẹ và thơm tự nhiên.",
        "price1": 35000,
        "price2": 59000,
        "rating": 4.9,
        "reviews": "2.1k",
        "image": "https://images.unsplash.com/photo-1557142046-c704a3adf364?auto=format&fit=crop&w=600&q=80",
        "badge": "Best Seller",
    },
    {
        "id": 2,
        "name": "Gelato Matcha Nhật Bản",
        "category": "Kem Gelato Ý",
        "desc": "Bột matcha Uji thượng hạng kết hợp sữa tươi mịn béo, hậu vị thanh mát.",
        "price1": 38000,
        "price2": 65000,
        "rating": 4.8,
        "reviews": "1.5k",
        "image": "https://images.unsplash.com/photo-1515823662972-da6a2e4d3002?auto=format&fit=crop&w=600&q=80",
        "badge": "Yêu thích",
    },
    {
        "id": 3,
        "name": "Kem Bơ Sầu Riêng Đặc Biệt",
        "category": "Kem Ly Đặc Biệt",
        "desc": "Bơ sáp Đắk Lắk sánh mịn hòa quyện sầu riêng Ri6 thơm lừng béo ngậy.",
        "price1": 45000,
        "price2": 75000,
        "rating": 5.0,
        "reviews": "3.4k",
        "image": "https://images.unsplash.com/photo-1570197788417-0e82375c9371?auto=format&fit=crop&w=600&q=80",
        "badge": "Signature",
    },
    {
        "id": 4,
        "name": "Chocolate Bỉ Phô Mai",
        "category": "Kem Gelato Ý",
        "desc": "Cacao Bỉ 70% đắng nhẹ quyện cùng kem phô mai mặn ngọt đầy cuốn hút.",
        "price1": 39000,
        "price2": 67000,
        "rating": 4.9,
        "reviews": "1.8k",
        "image": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?auto=format&fit=crop&w=600&q=80",
        "badge": "",
    },
    {
        "id": 5,
        "name": "Kem Xoài Cát Hòa Lộc",
        "category": "Kem Trái Cây",
        "desc": "Xoài chín cây vàng ươm xay nhuyễn, mát lạnh sảng khoái cho ngày nắng.",
        "price1": 36000,
        "price2": 62000,
        "rating": 4.8,
        "reviews": "980",
        "image": "https://images.unsplash.com/photo-1501443762994-82bd5dace89a?auto=format&fit=crop&w=600&q=80",
        "badge": "Mới",
    },
    {
        "id": 6,
        "name": "Kem Sữa Chua Việt Quất",
        "category": "Kem Ly Đặc Biệt",
        "desc": "Sữa chua lên men tự nhiên kết hợp sốt việt quất chua thanh tốt cho sức khỏe.",
        "price1": 37000,
        "price2": 64000,
        "rating": 4.9,
        "reviews": "1.2k",
        "image": "https://images.unsplash.com/photo-1488900128323-21503983a07e?auto=format&fit=crop&w=600&q=80",
        "badge": "",
    },
    {
        "id": 7,
        "name": "Bánh Kem Lạnh Tiramisu",
        "category": "Bánh Kem Lạnh",
        "desc": "Lớp kem mascarpone mát lạnh, bánh sâm panh thấm cà phê espresso thơm dịu.",
        "price1": 49000,
        "price2": 89000,
        "rating": 4.9,
        "reviews": "850",
        "image": "https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?auto=format&fit=crop&w=600&q=80",
        "badge": "Hot",
    },
    {
        "id": 8,
        "name": "Combo Topping Trái Cây & Hạnh Nhân",
        "category": "Topping",
        "desc": "Dâu tươi, việt quất, hạnh nhân lát rang bơ giòn rụm kèm sốt mật ong.",
        "price1": 25000,
        "price2": 42000,
        "rating": 4.7,
        "reviews": "620",
        "image": "https://images.unsplash.com/photo-1497034825429-c343d7c6a68f?auto=format&fit=crop&w=600&q=80",
        "badge": "",
    },
]

PROMO_CODES = {
    "2ANHZAI": 0.15,
    "KEM29K": 0.15,
}


def format_vnd(amount: int) -> str:
    return f"{amount:,.0f}đ".replace(",", ".")


def size_labels(category: str) -> tuple[str, str]:
    if category == "Topping":
        return "Phần nhỏ", "Phần lớn"
    if category == "Bánh Kem Lạnh":
        return "1 lát", "2 lát"
    return "1 viên", "2 viên"


def get_gemini_api_key() -> str:
    env_key = os.getenv("GEMINI_API_KEY", "").strip()
    if env_key:
        return env_key
    try:
        return str(st.secrets.get("GEMINI_API_KEY", "")).strip()
    except Exception:
        return ""


st.session_state.setdefault("active_category", "Tất cả")
st.session_state.setdefault("cart", [])
st.session_state.setdefault("favorites", set())
st.session_state.setdefault("promo_code", "")
st.session_state.setdefault("orders", [])
st.session_state.setdefault("user_name", "Khách hàng")
st.session_state.setdefault(
    "chat_messages",
    [
        {
            "role": "assistant",
            "content": (
                "Chào bạn! Mình là trợ lý **Gemini AI** của **Cây Cà-Lem Của 2 Anh Zai**. "
                "Bạn muốn gợi ý vị kem ít ngọt, ghép combo hay thêm món vào giỏ?"
            ),
        }
    ],
)

st.markdown(
    """
    <style>
        .stApp {
            background: linear-gradient(180deg, #FFF7F9 0%, #FFFDF9 42%, #F6FCF9 100%);
            color: #4A2C2A;
        }
        /* Xóa chấm đen/nút tối ở nút Streamlit */
        div.stButton > button[kind="secondary"] {
            background: #FFFFFF !important;
            color: #4A2C2A !important;
            border: 1.5px solid #F3C6D3 !important;
            border-radius: 999px !important;
            font-weight: 700 !important;
        }
        div.stButton > button[kind="secondary"]:hover {
            background: #FFF0F4 !important;
            border-color: #E76F95 !important;
            color: #C92A65 !important;
        }
        div.stButton > button[kind="primary"] {
            background: linear-gradient(135deg, #F4729B 0%, #E14B7B 100%) !important;
            color: #FFFFFF !important;
            border: none !important;
            border-radius: 999px !important;
            font-weight: 700 !important;
            box-shadow: 0 6px 16px rgba(225, 75, 123, 0.22);
        }
        /* Hero sang xịn mịn */
        .hero-card {
            background: linear-gradient(135deg, #FFEBF0 0%, #FFFDF8 52%, #EBF9F3 100%);
            border: 1.5px solid #F7CEDB;
            border-radius: 28px;
            padding: 28px 30px;
            box-shadow: 0 14px 34px rgba(180, 95, 125, 0.10);
        }
        .hero-pill {
            display: inline-block;
            background: #FFFFFF;
            color: #C92A65;
            border: 1px solid #F5C2D2;
            border-radius: 999px;
            padding: 5px 14px;
            font-size: 12px;
            font-weight: 700;
            margin-bottom: 12px;
        }
        .hero-title {
            margin: 0;
            font-size: 2.05rem;
            line-height: 1.18;
            font-weight: 800;
            color: #3E2723;
        }
        .hero-title span {
            color: #E14B7B;
        }
        .hero-sub {
            margin: 12px 0 16px 0;
            font-size: 0.98rem;
            color: #6D4C47;
            line-height: 1.55;
        }
        .hero-tags {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
        }
        .hero-tag {
            background: rgba(255, 255, 255, 0.92);
            border: 1px solid #E8ECEF;
            color: #3E2723;
            padding: 6px 12px;
            border-radius: 999px;
            font-size: 12px;
            font-weight: 600;
        }
        .hero-img-wrap {
            position: relative;
            border-radius: 24px;
            overflow: hidden;
            border: 3px solid #FFFFFF;
            box-shadow: 0 14px 28px rgba(74, 44, 42, 0.12);
        }
        .hero-img-caption {
            margin-top: 8px;
            background: #FFFFFF;
            border: 1px solid #F5D0DC;
            border-radius: 16px;
            padding: 9px 14px;
            font-size: 12.5px;
            font-weight: 700;
            color: #C92A65;
            text-align: center;
        }
        /* Promo bar */
        .promo-bar {
            background: linear-gradient(90deg, #EBF9F3 0%, #FFF3D6 50%, #FFEBF0 100%);
            border: 1.5px solid #F4CAD8;
            border-radius: 18px;
            padding: 12px 18px;
            text-align: center;
            font-weight: 700;
            color: #3E2723;
            margin: 16px 0 20px 0;
        }
        /* Product card */
        .product-card {
            background: #FFFFFF;
            border: 1.5px solid #F6D8E2;
            border-radius: 22px;
            padding: 12px;
            margin-bottom: 12px;
            box-shadow: 0 8px 20px rgba(74, 44, 42, 0.04);
        }
        .product-title {
            font-weight: 800;
            font-size: 15.5px;
            color: #3E2723;
            margin: 8px 0 3px 0;
        }
        .product-price {
            font-size: 18px;
            font-weight: 800;
            color: #D6336C;
            margin: 6px 0 8px 0;
        }
        .pill-tag {
            display: inline-block;
            background: #E6F7F1;
            color: #1B7A5A;
            font-size: 11px;
            font-weight: 700;
            padding: 2px 9px;
            border-radius: 999px;
            margin-right: 6px;
        }
        /* Chatbox nền sáng dễ đọc */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #FFF7F9 0%, #FFFDFB 100%);
        }
        [data-testid="stChatMessage"] {
            background: #FFFFFF !important;
            border: 1px solid #F2D3DE !important;
            border-radius: 16px !important;
            padding: 8px 12px !important;
            margin-bottom: 8px !important;
            color: #3E2723 !important;
        }
        /* 4 commitments */
        .commit-card {
            background: #FFFFFF;
            border: 1.5px solid #F3DCE4;
            border-radius: 20px;
            padding: 16px 18px;
            box-shadow: 0 6px 16px rgba(74, 44, 42, 0.04);
            height: 100%;
        }
        .commit-icon {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 38px;
            height: 38px;
            border-radius: 12px;
            font-size: 18px;
            margin-bottom: 8px;
        }
        /* Footer đẹp */
        .footer-box {
            background: linear-gradient(135deg, #FFF1F5 0%, #FFFDF9 55%, #EFFAF5 100%);
            border: 1.5px solid #F3CFE0;
            border-radius: 26px;
            padding: 28px 30px;
            margin-top: 18px;
        }
        .footer-title {
            font-weight: 800;
            font-size: 16px;
            color: #3E2723;
            margin-bottom: 10px;
        }
        .footer-code {
            display: inline-block;
            background: #FFFFFF;
            border: 1.5px dashed #E14B7B;
            color: #C92A65;
            font-weight: 800;
            border-radius: 12px;
            padding: 6px 12px;
            font-size: 12.5px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def add_to_cart(product: dict, size_choice: str, price: int) -> None:
    for item in st.session_state.cart:
        if item["id"] == product["id"] and item["size"] == size_choice:
            item["qty"] += 1
            return
    st.session_state.cart.append(
        {
            "id": product["id"],
            "name": product["name"],
            "size": size_choice,
            "price": price,
            "qty": 1,
            "image": product["image"],
        }
    )


def build_store_context() -> str:
    menu_lines = [
        f"- {p['name']} ({p['category']}): {format_vnd(p['price1'])} / {format_vnd(p['price2'])} — {p['desc']}"
        for p in PRODUCTS
    ]
    cart_lines = [
        f"- {c['name']} ({c['size']}) x{c['qty']} = {format_vnd(c['price'] * c['qty'])}"
        for c in st.session_state.cart
    ] or ["- Giỏ hàng đang trống"]
    return (
        "Bạn là nhân viên tư vấn thân thiện của quán 'Cây Cà-Lem Của 2 Anh Zai' "
        "(Gelato thủ công, giao đá khô 15 phút, giờ vàng 29K: 14:00-17:00, "
        "mã giảm 15%: 2ANHZAI hoặc KEM29K, hotline: 1900 6789). "
        "Trả lời ngắn gọn, dễ đọc, tự nhiên bằng tiếng Việt.\n\n"
        "THỰC ĐƠN:\n" + "\n".join(menu_lines) + "\n\n"
        "GIỎ HÀNG:\n" + "\n".join(cart_lines)
    )


def ask_gemini(prompt: str, api_key: str) -> str:
    client = genai.Client(api_key=api_key)
    history = [
        types.Content(
            role="user" if m["role"] == "user" else "model",
            parts=[types.Part.from_text(text=m["content"])],
        )
        for m in st.session_state.chat_messages[-8:]
    ]
    history.append(
        types.Content(role="user", parts=[types.Part.from_text(text=prompt)])
    )
    resp = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=history,
        config=types.GenerateContentConfig(
            system_instruction=build_store_context(),
            temperature=0.7,
        ),
    )
    return resp.text or "Mình chưa nhận được phản hồi, bạn thử lại nhé!"


def try_auto_add_from_chat(user_text: str) -> str | None:
    lower = user_text.lower()
    if not any(k in lower for k in ["thêm", "đặt", "cho mình", "lấy"]):
        return None
    for p in PRODUCTS:
        keywords = [w for w in p["name"].lower().split() if len(w) > 3]
        if p["name"].lower() in lower or any(k in lower for k in keywords):
            is_two = bool(re.search(r"\b(2\s*viên|2\s*lát|phần\s*lớn|size\s*l)\b", lower))
            lbl1, lbl2 = size_labels(p["category"])
            chosen = lbl2 if is_two else lbl1
            price = p["price2"] if is_two else p["price1"]
            add_to_cart(p, chosen, price)
            return f"Đã thêm **{p['name']}** ({chosen} - {format_vnd(price)}) vào giỏ hàng rồi ạ!"
    return None


# ==================== SIDEBAR: GIỎ HÀNG & CHATBOT GEMINI AI ====================
with st.sidebar:
    st.markdown("### 🛒 Giỏ Hàng Của Bạn")
    st.caption(f"Thành viên: {st.session_state.user_name}")

    subtotal = 0
    if not st.session_state.cart:
        st.info("Giỏ hàng đang trống.")
    else:
        for idx, item in enumerate(list(st.session_state.cart)):
            line_total = item["price"] * item["qty"]
            subtotal += line_total
            c1, c2, c3, c4 = st.columns([3, 1, 1, 1])
            with c1:
                st.markdown(f"**{item['name']} ({item['size']})**")
                st.caption(f"x{item['qty']} · {format_vnd(line_total)}")
            with c2:
                if st.button("+", key=f"inc_{idx}"):
                    st.session_state.cart[idx]["qty"] += 1
                    st.rerun()
            with c3:
                st.write(item["qty"])
            with c4:
                if st.button("−", key=f"dec_{idx}"):
                    if item["qty"] > 1:
                        st.session_state.cart[idx]["qty"] -= 1
                    else:
                        st.session_state.cart.pop(idx)
                    st.rerun()

    promo_input = st.text_input(
        "Mã giảm giá",
        value=st.session_state.promo_code,
        placeholder="2ANHZAI hoặc KEM29K",
    ).strip().upper()
    if st.button("Áp dụng mã", use_container_width=True):
        if promo_input in PROMO_CODES:
            st.session_state.promo_code = promo_input
            st.success("Áp dụng thành công (-15%)")
        else:
            st.session_state.promo_code = ""
            st.error("Mã không hợp lệ.")

    rate = PROMO_CODES.get(st.session_state.promo_code, 0.0)
    discount = int(round(subtotal * rate))
    total = subtotal - discount

    st.markdown(f"Tạm tính: **{format_vnd(subtotal)}**")
    if discount > 0:
        st.markdown(f"Giảm giá: **:red[-{format_vnd(discount)}]**")
    st.markdown(f"### Tổng: {format_vnd(total)}")

    if st.button("Đặt Hàng Ngay", type="primary", use_container_width=True, disabled=not st.session_state.cart):
        code = f"ZAI{datetime.now().strftime('%H%M%S')}"
        st.session_state.orders.insert(0, {"code": code, "total": total})
        st.session_state.cart = []
        st.session_state.promo_code = ""
        st.balloons()
        st.success(f"Đặt thành công! Mã đơn: {code}")

    st.divider()
    st.markdown("### ✨ Chatbot Gemini AI")
    st.caption(f"Model: {GEMINI_MODEL}")

    api_key = get_gemini_api_key()
    chat_box = st.container(height=300)
    with chat_box:
        for m in st.session_state.chat_messages:
            with st.chat_message(m["role"]):
                st.markdown(m["content"])

    prompt = st.chat_input("Đặt câu hỏi về vị kem, combo...")
    if prompt:
        st.session_state.chat_messages.append({"role": "user", "content": prompt})
        auto_msg = try_auto_add_from_chat(prompt)

        if not GENAI_AVAILABLE:
            reply = (
                (auto_msg + "\n\n" if auto_msg else "")
                + "Chưa cài `google-genai` trong `requirements.txt`."
            )
        elif not api_key:
            reply = (
                (auto_msg + "\n\n" if auto_msg else "")
                + "Hãy cấu hình `GEMINI_API_KEY` trong Secrets hoặc biến môi trường để trò chuyện nhé."
            )
        else:
            try:
                ai_reply = ask_gemini(prompt, api_key)
                reply = (auto_msg + "\n\n" if auto_msg else "") + ai_reply
            except Exception as exc:
                reply = f"Lỗi Gemini API: `{exc}`"

        st.session_state.chat_messages.append({"role": "assistant", "content": reply})
        st.rerun()


# ==================== HEADER & SEARCH ====================
h_left, h_right = st.columns([2.6, 1.4], vertical_alignment="center")
with h_left:
    st.markdown("## 🍦 CÂY CÀ-LEM CỦA 2 ANH ZAI")
    st.caption("Artisanal Gelato & Sweets · Giao đá khô mát lạnh 15 phút · Hotline: 1900 6789")
with h_right:
    search_query = st.text_input(
        "Tìm vị kem",
        placeholder="Tìm vị kem... (Dâu, Matcha, Sầu riêng)",
        label_visibility="collapsed",
    )

# ==================== BANNER SANG XỊN MỊN CÓ HÌNH ẢNH ====================
hero_left, hero_right = st.columns([1.35, 1], vertical_alignment="center")
with hero_left:
    st.markdown(
        """
        <div class="hero-card">
            <div class="hero-pill">✨ KEM Ý THỦ CÔNG · 100% TỰ NHIÊN</div>
            <h1 class="hero-title">NGỌT NGÀO TỪNG MUỖNG,<br><span>MÁT LẠNH TỪNG GIÂY!</span></h1>
            <p class="hero-sub">
                Gelato thủ công từ trái cây tươi nguyên chất, ít ngọt, không chất bảo quản.
                Đặt câu hỏi cho Chatbot Gemini AI ở thanh bên để chọn vị hợp khẩu vị hoặc thêm món nhanh.
            </p>
            <div class="hero-tags">
                <span class="hero-tag">❄️ Đá khô giữ lạnh 15 phút</span>
                <span class="hero-tag">🍓 24+ vị trái cây tươi</span>
                <span class="hero-tag">🎟️ Mã 2ANHZAI giảm 15%</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with hero_right:
    st.markdown('<div class="hero-img-wrap">', unsafe_allow_html=True)
    st.image(
        "https://images.unsplash.com/photo-1563805042-7684c019e1cb?auto=format&fit=crop&w=900&q=85",
        use_container_width=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-img-caption">⭐ 4.9/5 (10k+ đánh giá) · Tươi mới mỗi ngày</div>',
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <div class="promo-bar">
        🍦 ĐỒNG GIÁ 29K · Giờ vàng 14:00 - 17:00 · Mã <b>2ANHZAI</b> giảm 15%
    </div>
    """,
    unsafe_allow_html=True,
)

# ==================== BỘ LỌC DANH MỤC ====================
cat_cols = st.columns(len(CATEGORIES))
for i, cat in enumerate(CATEGORIES):
    with cat_cols[i]:
        btype = "primary" if st.session_state.active_category == cat else "secondary"
        if st.button(cat, key=f"cat_{cat}", type=btype, use_container_width=True):
            st.session_state.active_category = cat
            st.rerun()

st.markdown("### Vị Kem Được Yêu Thích Nhất")

q = search_query.strip().lower()
filtered = [
    p for p in PRODUCTS
    if (st.session_state.active_category == "Tất cả" or p["category"] == st.session_state.active_category)
    and (not q or q in p["name"].lower() or q in p["desc"].lower() or q in p["category"].lower())
]

for start in range(0, len(filtered), 4):
    row = filtered[start : start + 4]
    cols = st.columns(4)
    for i, p in enumerate(row):
        with cols[i]:
            lbl1, lbl2 = size_labels(p["category"])
            st.markdown('<div class="product-card">', unsafe_allow_html=True)
            st.image(p["image"], use_container_width=True)
            badge = f'<span class="pill-tag">{p["badge"]}</span>' if p["badge"] else ""
            st.markdown(f'{badge}⭐ {p["rating"]:.1f} ({p["reviews"]})', unsafe_allow_html=True)
            st.markdown(f'<div class="product-title">{p["name"]}</div>', unsafe_allow_html=True)
            choice = st.radio("Quy cách", [lbl1, lbl2], horizontal=True, key=f"sz_{p['id']}", label_visibility="collapsed")
            price = p["price1"] if choice == lbl1 else p["price2"]
            st.markdown(f'<div class="product-price">{format_vnd(price)}</div>', unsafe_allow_html=True)
            if st.button("Thêm Vào Giỏ", key=f"add_{p['id']}", type="primary", use_container_width=True):
                add_to_cart(p, choice, price)
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

# ==================== 4 CAM KẾT & FOOTER ====================
st.markdown("<br>", unsafe_allow_html=True)
c1, c2, c3, c4 = st.columns(4)
commits = [
    (c1, "⚡", "#FFF4CC", "Giao hàng siêu tốc 15 phút", "Miễn phí giao bán kính 3km"),
    (c2, "🧊", "#E3F2FD", "Đóng gói đá khô chuyên dụng", "Giữ lạnh hoàn hảo tới tận tay"),
    (c3, "🌿", "#E4F7EE", "Nguyên liệu tự nhiên 100%", "Ít ngọt, không chất bảo quản"),
    (c4, "🎂", "#FFE5EE", "Ưu đãi combo tiệc ngọt", "Chiết khấu hấp dẫn cho nhóm"),
]
for col, icon, bg, title, sub in commits:
    with col:
        st.markdown(
            f"""
            <div class="commit-card">
                <div class="commit-icon" style="background:{bg};">{icon}</div>
                <div style="font-weight:800;font-size:14.5px;color:#3E2723;">{title}</div>
                <div style="font-size:12.5px;color:#6D4C47;margin-top:3px;">{sub}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown(
    """
    <div class="footer-box">
        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:22px;">
            <div>
                <div class="footer-title">🍦 CÂY CÀ-LEM CỦA 2 ANH ZAI</div>
                <div style="font-size:13.5px;color:#6D4C47;line-height:1.6;">
                    Gelato thủ công từ trái cây tươi Việt Nam hòa quyện công thức chuẩn Ý,
                    ngọt thanh dễ ăn cho mọi cuộc hẹn.
                </div>
            </div>
            <div>
                <div class="footer-title">Hệ Thống Cửa Hàng</div>
                <div style="font-size:13.5px;color:#5D4037;line-height:1.75;">
                    📍 <b>CN 1:</b> 125 Nguyễn Huệ, Q.1, TP. HCM<br>
                    📍 <b>CN 2:</b> 48 Phan Xích Long, Phú Nhuận<br>
                    📍 <b>CN 3:</b> 88 Phạm Văn Thuận, Biên Hòa
                </div>
            </div>
            <div>
                <div class="footer-title">Giờ Mở Cửa</div>
                <div style="font-size:13.5px;color:#5D4037;line-height:1.75;">
                    T2 – T6: <b>09:00 – 22:30</b><br>
                    T7 &amp; CN: <b>08:30 – 23:00</b><br>
                    <span style="background:#FFF3D6;padding:3px 10px;border-radius:999px;font-size:12px;font-weight:700;">
                        Giờ vàng 29K: 14:00 – 17:00
                    </span>
                </div>
            </div>
            <div>
                <div class="footer-title">Liên Hệ &amp; Đặt Tiệc</div>
                <div style="font-size:13.5px;color:#5D4037;line-height:1.75;">
                    📞 Hotline: <b style="color:#C92A65;">1900 6789</b><br>
                    ✉️ cskh@2anhzai-gelato.vn<br>
                    <div style="margin-top:8px;">
                        <span class="footer-code">2ANHZAI · Giảm 15%</span>
                    </div>
                </div>
            </div>
        </div>
        <hr style="border:none;border-top:1px solid #F2CEDC;margin:20px 0 12px 0;">
        <div style="text-align:center;font-size:12px;color:#8D6E63;">
            © 2026 Cây Cà-Lem Của 2 Anh Zai · Artisanal Gelato &amp; Sweets
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
