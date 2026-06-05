import json
import random
import string
from pathlib import Path
import streamlit as st

st.set_page_config(page_title="NovBank", page_icon="🏦", layout="centered")

# ── Minimal, safe CSS (no background overrides that hide content) ─────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=DM+Sans:wght@300;400;500;600&display=swap');

h1, h2, h3, .hero-title {
    font-family: 'Playfair Display', serif !important;
}

/* Gold accent button */
div.stButton > button {
    background-color: #b8860b;
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    padding: 0.5rem 2rem;
    width: 100%;
    font-size: 1rem;
}
div.stButton > button:hover {
    background-color: #9a7209;
    color: white;
}

/* Hide default footer */
footer { visibility: hidden; }
#MainMenu { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ── Database ──────────────────────────────────────────────────────────────────
DB = "novbank_database.json"

def load_data():
    if Path(DB).exists():
        with open(DB) as f:
            return json.load(f)
    return []

def save_data(data):
    with open(DB, "w") as f:
        json.dump(data, f, indent=2)

def generate_account():
    alpha = random.choices(string.ascii_uppercase, k=4)
    num   = random.choices(string.digits, k=6)
    acc   = alpha + num
    random.shuffle(acc)
    return "NV-" + "".join(acc)

def find_user(data, acc_no, pin):
    matches = [u for u in data if u["Account no."] == acc_no and u["pin"] == pin]
    return matches[0] if matches else None

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("<h1 style='text-align:center; font-size:2.8rem;'>🏦 NovBank</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:gray; margin-top:-0.5rem;'>Secure · Elegant · Reliable</p>", unsafe_allow_html=True)
st.divider()

# ── Navigation ────────────────────────────────────────────────────────────────
PAGES = {
    "🪙 Open Account":    "create",
    "💳 Deposit":         "deposit",
    "💸 Withdraw":        "withdraw",
    "📋 Account Details": "details",
    "✏️ Update Profile":  "update",
    "🗑️ Close Account":   "delete",
}
page_label = st.selectbox("**Select Operation**", list(PAGES.keys()))
page = PAGES[page_label]
st.divider()

data = load_data()

# ── Helper widgets ────────────────────────────────────────────────────────────
def auth_fields():
    c1, c2 = st.columns(2)
    acc_no = c1.text_input("Account Number", placeholder="NV-XXXXXXXX")
    pin    = c2.number_input("PIN", min_value=1000, max_value=9999, step=1, value=1234)
    return acc_no, int(pin)

# ── CREATE ────────────────────────────────────────────────────────────────────
if page == "create":
    st.subheader("🪙 Open a New Account")
    c1, c2 = st.columns(2)
    name   = c1.text_input("Full Name")
    age    = c2.number_input("Age", min_value=0, max_value=120, step=1, value=18)
    email  = c1.text_input("Email Address")
    mobile = c2.text_input("Mobile Number")
    pin    = st.number_input("Create a 4-Digit PIN", min_value=1000, max_value=9999, step=1, value=1234)

    if st.button("Open Account"):
        if not name or not email or not mobile:
            st.error("Please fill in all fields.")
        elif int(age) < 12:
            st.error("Minimum age to open an account is 12.")
        else:
            acc_no = generate_account()
            data.append({
                "name": name, "age": int(age), "Email": email,
                "mobile": mobile, "Account no.": acc_no,
                "pin": int(pin), "balance": 0
            })
            save_data(data)
            st.success("✅ Account created successfully!")
            st.info(f"**Your Account Number:** `{acc_no}`  \nSave this — you'll need it to log in.")

# ── DEPOSIT ───────────────────────────────────────────────────────────────────
elif page == "deposit":
    st.subheader("💳 Deposit Funds")
    acc_no, pin = auth_fields()
    amount = st.number_input("Amount to Deposit (₹)", min_value=1, step=100, value=500)

    if st.button("Deposit Now"):
        user = find_user(data, acc_no, pin)
        if not user:
            st.error("Account not found. Please check your credentials.")
        else:
            user["balance"] += amount
            save_data(data)
            st.success(f"✅ ₹{amount:,} deposited successfully!")
            st.metric("Updated Balance", f"₹{user['balance']:,}")

# ── WITHDRAW ──────────────────────────────────────────────────────────────────
elif page == "withdraw":
    st.subheader("💸 Withdraw Funds")
    acc_no, pin = auth_fields()
    amount = st.number_input("Amount to Withdraw (₹)", min_value=1, step=100, value=500)

    if st.button("Withdraw Now"):
        user = find_user(data, acc_no, pin)
        if not user:
            st.error("Account not found. Please check your credentials.")
        elif amount > user["balance"]:
            st.error(f"Insufficient balance. Available: ₹{user['balance']:,}")
        else:
            user["balance"] -= amount
            save_data(data)
            st.success(f"✅ ₹{amount:,} withdrawn successfully!")
            st.metric("Remaining Balance", f"₹{user['balance']:,}")

# ── DETAILS ───────────────────────────────────────────────────────────────────
elif page == "details":
    st.subheader("📋 Account Details")
    acc_no, pin = auth_fields()

    if st.button("View Details"):
        user = find_user(data, acc_no, pin)
        if not user:
            st.error("Account not found. Please check your credentials.")
        else:
            c1, c2 = st.columns(2)
            c1.metric("Name",       user["name"])
            c2.metric("Age",        user["age"])
            c1.metric("Email",      user["Email"])
            c2.metric("Mobile",     user["mobile"])
            c1.metric("Account No.", user["Account no."])
            c2.metric("Balance",    f"₹{user['balance']:,}")

# ── UPDATE ────────────────────────────────────────────────────────────────────
elif page == "update":
    st.subheader("✏️ Update Profile")
    st.info("ℹ️ Balance, Account Number, and Age cannot be changed.")
    acc_no, pin = auth_fields()

    if st.button("Load Profile"):
        user = find_user(data, acc_no, pin)
        if not user:
            st.error("Account not found.")
        else:
            st.session_state["edit_user_acc"] = acc_no
            st.session_state["edit_user_pin"] = pin

    if "edit_user_acc" in st.session_state:
        user = find_user(data, st.session_state["edit_user_acc"], st.session_state["edit_user_pin"])
        if user:
            st.divider()
            st.write("**Edit your details below:**")
            c1, c2 = st.columns(2)
            new_name  = c1.text_input("Name",  value=user["name"])
            new_email = c2.text_input("Email", value=user["Email"])
            new_pin   = st.number_input("New PIN", min_value=1000, max_value=9999,
                                        step=1, value=int(user["pin"]))
            if st.button("Save Changes"):
                user["name"]  = new_name  or user["name"]
                user["Email"] = new_email or user["Email"]
                user["pin"]   = int(new_pin)
                save_data(data)
                st.success("✅ Profile updated successfully!")
                del st.session_state["edit_user_acc"]
                del st.session_state["edit_user_pin"]

# ── DELETE ────────────────────────────────────────────────────────────────────
elif page == "delete":
    st.subheader("🗑️ Close Account")
    st.warning("⚠️ This action is **permanent** and cannot be undone.")
    acc_no, pin = auth_fields()
    confirm = st.checkbox("I understand this will permanently close my account")

    if st.button("Close My Account"):
        if not confirm:
            st.error("Please tick the confirmation box first.")
        else:
            user = find_user(data, acc_no, pin)
            if not user:
                st.error("Account not found. Please check your credentials.")
            else:
                data.remove(user)
                save_data(data)
                st.success("✅ Account permanently closed.")

# ── Footer ────────────────────────────────────────────────────────────────────
st.divider()
st.markdown("<p style='text-align:center; color:gray; font-size:0.8rem;'>NOVBANK · PRIVATE BANKING · EST. 2024</p>",
            unsafe_allow_html=True)