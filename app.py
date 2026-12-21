import os
import re
from datetime import datetime
import streamlit as st
from google import genai
from google.genai import types

GEMINI_MODEL = "gemini-3.5-flash-lite"

st.set_page_config(
    page_title="Cây Cà-Lem Của 2 Anh Zai - Artisanal Gelato & Sweets",
    page_icon="🍦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==================== DỮ LIỆU THỰC ĐƠN ====================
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


# ==================== KHỞI TẠO SESSION STATE ====================
st.session_state.setdefault("active_category", "Tất cả")
st.session_state.setdefault("cart", [])
st.session_state.setdefault("favorites", set())
st.session_state.setdefault("promo_code", "")
st.session_state.setdefault("orders", [])
st.session_state.setdefault("user_name", "")
st.session_state.setdefault(
    "chat_messages",
    [
        {
            "role": "assistant",
            "content": (
                "Chào bạn! Mình là chatbot **Gemini AI** của **Cây Cà-Lem Của 2 Anh Zai**. "
                "Bạn cần tư vấn vị kem ít ngọt, ghép combo 2 viên hay áp mã **2ANHZAI** giảm 15%?"
            ),
        }
    ],
)

# ==================== CSS PASTEL ====================
st.markdown(
    """
    <style>
        .stApp {
            background: linear-gradient(180deg, #FFF1F4 0%, #FFF9F5 32%, #FFFBEB 100%);
            color: #4A2C2A;
        }
        .hero-box {
            background: linear-gradient(135deg, #FFE0E7 0%, #FFF9F5 55%, #FEF3C7 100%);
            border: 1px solid #FFC2D1;
            border-radius: 28px;
            padding: 28px 32px;
            box-shadow: 0 12px 30px rgba(242, 76, 124, 0.08);
        }
        .hero-badge {
            display: inline-block;
            background: #FFFFFF;
            color: #D6336C;
            border: 1px solid #FFC2D1;
            border-radius: 999px;
            padding: 5px 14px;
            font-size: 12px;
            font-weight: 700;
            margin-bottom: 10px;
        }
        .promo-strip {
            background: linear-gradient(90deg, #FFC2D1 0%, #FFE0E7 50%, #FEF3C7 100%);
            border-radius: 16px;
            padding: 12px 18px;
            text-align: center;
            font-weight: 700;
            color: #4A2C2A;
            margin: 14px 0 22px 0;
            border: 1px solid #FFB3C6;
        }
        .product-card {
            background: #FFFFFF;
            border: 1px solid #FFE0E7;
            border-radius: 22px;
            padding: 14px;
            margin-bottom: 10px;
            box-shadow: 0 6px 18px rgba(74, 44, 42, 0.04);
        }
        .product-title {
            font-weight: 700;
            font-size: 16px;
            color: #4A2C2A;
            margin: 8px 0 4px 0;
        }
        .product-desc {
            font-size: 13px;
            color: rgba(74, 44, 42, 0.72);
            min-height: 38px;
        }
        .product-price {
            font-size: 18px;
            font-weight: 800;
            color: #D6336C;
            margin: 6px 0 8px 0;
        }
        .pill-tag {
            display: inline-block;
            background: #FFF1F4;
            color: #D6336C;
            font-size: 11px;
            font-weight: 700;
            padding: 2px 10px;
            border-radius: 999px;
            margin-right: 6px;
        }
        div.stButton > button {
            border-radius: 999px;
            font-weight: 700;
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
    if st.session_state.cart:
        cart_lines = [
            f"- {c['name']} ({c['size']}) x{c['qty']} = {format_vnd(c['price'] * c['qty'])}"
            for c in st.session_state.cart
        ]
    else:
        cart_lines = ["- Giỏ hàng đang trống"]

    return (
        "Bạn là nhân viên tư vấn thân thiện của quán 'Cây Cà-Lem Của 2 Anh Zai' "
        "(Gelato thủ công, giao đá khô 15 phút, giờ vàng đồng giá 29K: 14:00-17:00, "
        "mã giảm giá 15%: 2ANHZAI hoặc KEM29K, hotline: 1900 6789).\n"
        "Trả lời ngắn gọn, tự nhiên bằng tiếng Việt. Nếu khách muốn thêm món vào giỏ, "
        "hãy gợi ý rõ tên món và quy cách.\n\n"
        "THỰC ĐƠN:\n" + "\n".join(menu_lines) + "\n\n"
        "GIỎ HÀNG HIỆN TẠI:\n" + "\n".join(cart_lines)
    )


def ask_gemini(prompt: str, api_key: str) -> str:
    client = genai.Client(api_key=api_key)
    history_contents = []
    for m in st.session_state.chat_messages[-8:]:
        role = "user" if m["role"] == "user" else "model"
        history_contents.append(
            types.Content(role=role, parts=[types.Part.from_text(text=m["content"])])
        )
    history_contents.append(
        types.Content(role="user", parts=[types.Part.from_text(text=prompt)])
    )
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=history_contents,
        config=types.GenerateContentConfig(
            system_instruction=build_store_context(),
            temperature=0.7,
        ),
    )
    return response.text or "Mình chưa nhận được phản hồi, bạn thử lại nhé!"


def try_auto_add_from_chat(user_text: str) -> str | None:
    lower = user_text.lower()
    if not any(k in lower for k in ["thêm", "đặt", "cho mình", "lấy"]):
        return None
    for p in PRODUCTS:
        if p["name"].lower() in lower or any(
            kw in lower for kw in p["name"].lower().split()[1:3] if len(kw) > 3
        ):
            is_two = bool(re.search(r"\b(2\s*viên|2\s*lát|phần\s*lớn|size\s*l)\b", lower))
            lbl1, lbl2 = size_labels(p["category"])
            chosen = lbl2 if is_two else lbl1
            price = p["price2"] if is_two else p["price1"]
            add_to_cart(p, chosen, price)
            return f"Đã tự thêm **{p['name']}** ({chosen}) vào giỏ hàng!"
    return None


# ==================== SIDEBAR: GIỎ HÀNG & CHATBOT GEMINI AI ====================
with st.sidebar:
    st.markdown("### 🛒 Giỏ Hàng Của Bạn")

    if st.session_state.user_name:
        st.caption(f"Thành viên: **{st.session_state.user_name}**")
    with st.expander("👤 Đăng nhập thành viên"):
        name_input = st.text_input("Tên hoặc SĐT", value=st.session_state.user_name)
        if st.button("Lưu thông tin", use_container_width=True):
            st.session_state.user_name = name_input.strip()
            st.rerun()

    subtotal = 0
    if not st.session_state.cart:
        st.info("Giỏ hàng đang trống. Hãy chọn kem ở thực đơn nhé!")
    else:
        for idx, item in enumerate(list(st.session_state.cart)):
            line_total = item["price"] * item["qty"]
            subtotal += line_total
            c1, c2, c3, c4 = st.columns([3, 1, 1, 1])
            with c1:
                st.markdown(f"**{item['name']}**")
                st.caption(f"{item['size']} · {format_vnd(line_total)}")
            with c2:
                if st.button("−", key=f"dec_{idx}"):
                    if item["qty"] > 1:
                        st.session_state.cart[idx]["qty"] -= 1
                    else:
                        st.session_state.cart.pop(idx)
                    st.rerun()
            with c3:
                st.write(item["qty"])
            with c4:
                if st.button("+", key=f"inc_{idx}"):
                    st.session_state.cart[idx]["qty"] += 1
                    st.rerun()

    promo_input = st.text_input(
        "Mã giảm giá",
        value=st.session_state.promo_code,
        placeholder="2ANHZAI hoặc KEM29K",
    ).strip().upper()
    if st.button("Áp dụng mã", use_container_width=True):
        if promo_input in PROMO_CODES:
            st.session_state.promo_code = promo_input
            st.success(f"Áp dụng {promo_input} (-15%)!")
        else:
            st.session_state.promo_code = ""
            st.error("Mã không hợp lệ. Thử 2ANHZAI hoặc KEM29K.")

    discount_rate = PROMO_CODES.get(st.session_state.promo_code, 0.0)
    discount_amount = int(round(subtotal * discount_rate))
    total_amount = subtotal - discount_amount

    st.markdown(f"- Tạm tính: **{format_vnd(subtotal)}**")
    if discount_amount > 0:
        st.markdown(f"- Giảm giá ({st.session_state.promo_code}): **-{format_vnd(discount_amount)}**")
    st.markdown(f"### Tổng: :red[{format_vnd(total_amount)}]")

    customer_phone = st.text_input("SĐT / Địa chỉ giao", placeholder="09xx... - Q.1, TP.HCM")
    if st.button("Đặt Hàng Ngay", type="primary", use_container_width=True, disabled=not st.session_state.cart):
        order_code = f"ZAI{datetime.now().strftime('%H%M%S')}"
        st.session_state.orders.insert(
            0,
            {
                "code": order_code,
                "total": total_amount,
                "phone": customer_phone or "Khách tại quầy",
                "items": len(st.session_state.cart),
            },
        )
        st.session_state.cart = []
        st.session_state.promo_code = ""
        st.balloons()
        st.success(f"Đặt hàng thành công! Mã đơn: **{order_code}**")

    if st.session_state.orders:
        with st.expander(f"📦 Đơn đã đặt ({len(st.session_state.orders)})"):
            for o in st.session_state.orders[:5]:
                st.caption(f"**#{o['code']}** · {o['items']} món · {format_vnd(o['total'])} · {o['phone']}")

    st.divider()

    # ==================== CHATBOT GEMINI AI ====================
    st.markdown("### ✨ Chatbot Gemini AI")
    st.caption(f"Model: `{GEMINI_MODEL}`")
    env_key = os.getenv("GEMINI_API_KEY", "")
    api_key = st.text_input(
        "Gemini API Key",
        value=env_key,
        type="password",
        placeholder="Dán AIza... hoặc đặt GEMINI_API_KEY",
    )

    chat_box = st.container(height=280)
    with chat_box:
        for msg in st.session_state.chat_messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

    if st.button("Xóa lịch sử chat", use_container_width=True):
        st.session_state.chat_messages = st.session_state.chat_messages[:1]
        st.rerun()

    user_prompt = st.chat_input("Hỏi vị kem, combo, hoặc gõ 'thêm kem dâu'...")
    if user_prompt:
        st.session_state.chat_messages.append({"role": "user", "content": user_prompt})
        auto_note = try_auto_add_from_chat(user_prompt)

        if not api_key:
            reply = (
                (auto_note + "\n\n" if auto_note else "")
                + "Bạn chưa nhập **Gemini API Key** nên mình chưa gọi Gemini AI được. "
                "Gợi ý nhanh: **Kem Dâu Tây Đà Lạt** (35.000đ) hoặc **Kem Bơ Sầu Riêng** (45.000đ), "
                "nhớ áp mã **2ANHZAI** giảm 15% nhé!"
            )
        else:
            try:
                ai_reply = ask_gemini(user_prompt, api_key)
                reply = (auto_note + "\n\n" if auto_note else "") + ai_reply
            except Exception as exc:
                reply = f"Lỗi gọi Gemini AI (`{GEMINI_MODEL}`): `{exc}`"

        st.session_state.chat_messages.append({"role": "assistant", "content": reply})
        st.rerun()


# ==================== HEADER & HERO ====================
col_h1, col_h2 = st.columns([3, 1])
with col_h1:
    st.markdown("## 🍦 CÂY CÀ-LEM CỦA 2 ANH ZAI")
    st.caption("Artisanal Gelato & Sweets · Giao đá khô mát lạnh 15 phút · Hotline: 1900 6789")
with col_h2:
    search_query = st.text_input("Tìm vị kem", placeholder="Dâu, Matcha, Sầu riêng...", label_visibility="collapsed")

st.markdown(
    """
    <div class="hero-box">
        <div class="hero-badge">✨ KEM Ý THỦ CÔNG - 100% TỰ NHIÊN</div>
        <h1 style="margin:0; font-size:2.1rem; color:#4A2C2A;">
            NGỌT NGÀO TỪNG MUỖNG, <span style="color:#F24C7C;">MÁT LẠNH TỪNG GIÂY!</span>
        </h1>
        <p style="margin:10px 0 0 0; font-size:1rem; color:rgba(74,44,42,0.8);">
            Gelato thủ công từ trái cây tươi nguyên chất, ít ngọt, không chất bảo quản.
            Hỏi <b>Chatbot Gemini AI</b> ở thanh bên để chọn vị hợp khẩu vị hoặc thêm món nhanh.
        </p>
    </div>
    <div class="promo-strip">
        🍦 ĐỒNG GIÁ 29K · Giờ vàng 14:00 - 17:00 · Mã <b>2ANHZAI</b> giảm 15%
    </div>
    """,
    unsafe_allow_html=True,
)

# ==================== BỘ LỌC DANH MỤC ====================
cat_cols = st.columns(len(CATEGORIES))
for i, cat in enumerate(CATEGORIES):
    with cat_cols[i]:
        btn_type = "primary" if st.session_state.active_category == cat else "secondary"
        if st.button(cat, key=f"cat_{cat}", type=btn_type, use_container_width=True):
            st.session_state.active_category = cat
            st.rerun()

st.markdown("### Vị Kem Được Yêu Thích Nhất")

q = search_query.strip().lower()
filtered = [
    p
    for p in PRODUCTS
    if (st.session_state.active_category == "Tất cả" or p["category"] == st.session_state.active_category)
    and (not q or q in p["name"].lower() or q in p["desc"].lower() or q in p["category"].lower())
]

if not filtered:
    st.warning("Không tìm thấy vị kem phù hợp. Hãy thử từ khóa khác nhé!")
else:
    cols_per_row = 4
    for row_start in range(0, len(filtered), cols_per_row):
        row_items = filtered[row_start : row_start + cols_per_row]
        grid_cols = st.columns(cols_per_row)
        for idx, p in enumerate(row_items):
            with grid_cols[idx]:
                lbl1, lbl2 = size_labels(p["category"])
                st.markdown('<div class="product-card">', unsafe_allow_html=True)
                st.image(p["image"], use_container_width=True)

                fav_icon = "♥" if p["id"] in st.session_state.favorites else "♡"
                badge_html = f'<span class="pill-tag">{p["badge"]}</span>' if p["badge"] else ""
                st.markdown(
                    f'{badge_html}<span style="font-size:12px;font-weight:700;">⭐ {p["rating"]:.1f} ({p["reviews"]})</span>',
                    unsafe_allow_html=True,
                )
                st.markdown(f'<div class="product-title">{p["name"]}</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="product-desc">{p["desc"]}</div>', unsafe_allow_html=True)

                size_choice = st.radio(
                    "Quy cách",
                    [lbl1, lbl2],
                    horizontal=True,
                    key=f"size_{p['id']}",
                    label_visibility="collapsed",
                )
                chosen_price = p["price1"] if size_choice == lbl1 else p["price2"]
                st.markdown(f'<div class="product-price">{format_vnd(chosen_price)}</div>', unsafe_allow_html=True)

                c_add, c_fav = st.columns([4, 1])
                with c_add:
                    if st.button("Thêm Vào Giỏ", key=f"add_{p['id']}", type="primary", use_container_width=True):
                        add_to_cart(p, size_choice, chosen_price)
                        st.toast(f"Đã thêm {p['name']} ({size_choice})!")
                        st.rerun()
                with c_fav:
                    if st.button(fav_icon, key=f"fav_{p['id']}", use_container_width=True):
                        if p["id"] in st.session_state.favorites:
                            st.session_state.favorites.remove(p["id"])
                        else:
                            st.session_state.favorites.add(p["id"])
                        st.rerun()
                st.markdown("</div>", unsafe_allow_html=True)

# ==================== CAM KẾT & FOOTER ====================
st.divider()
k1, k2, k3, k4 = st.columns(4)
k1.markdown("⚡ **Giao siêu tốc 15 phút**\n\nMiễn phí bán kính 3km")
k2.markdown("🧊 **Đá khô chuyên dụng**\n\nGiữ lạnh tới tận tay")
k3.markdown("🌿 **100% Tự nhiên**\n\nÍt ngọt, không chất bảo quản")
k4.markdown("🎂 **Combo tiệc ngọt**\n\nƯu đãi hấp dẫn cho nhóm")

st.caption("© 2026 Cây Cà-Lem Của 2 Anh Zai · CN 1: 125 Nguyễn Huệ, Q.1 · CN 2: 48 Phan Xích Long · CN 3: 88 Phạm Văn Thuận, Biên Hòa")
