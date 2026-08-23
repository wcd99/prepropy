import streamlit as st
import os

# Set page configuration for mobile orientation
st.set_page_config(
    page_title="PrePro - Pre-Procedure Management",
    page_icon="🩺",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Injected custom CSS to create a premium mobile-first look
st.markdown("""
<style>
    /* Google Fonts import */
    @import url('https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;500;600;700&family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Set custom font and reset background */
    html, body, [data-testid="stAppViewContainer"] {
        font-family: 'Prompt', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
        background: linear-gradient(135deg, #F8FAFC 0%, #EFF6FF 100%);
    }
    
    /* Dark mode support */
    @media (prefers-color-scheme: dark) {
        html, body, [data-testid="stAppViewContainer"] {
            background: linear-gradient(135deg, #0F172A 0%, #1E1B4B 100%) !important;
        }
        .result-card {
            background: rgba(30, 41, 59, 0.85) !important;
            border-color: #E2725B !important;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.4) !important;
            color: #E2E8F0 !important;
        }
        .result-card.result-danger {
            background: rgba(69, 10, 10, 0.7) !important;
            border-color: #EF4444 !important;
            color: #FCA5A5 !important;
        }
        .proc-summary-box {
            background: rgba(30, 41, 59, 0.7) !important;
            border-color: rgba(255, 255, 255, 0.1) !important;
            color: #E2E8F0 !important;
        }
        .auth-card {
            background: rgba(30, 41, 59, 0.85) !important;
            border-color: rgba(226, 114, 91, 0.4) !important;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.4) !important;
            color: #E2E8F0 !important;
        }
        .auth-card div {
            color: #E2E8F0 !important;
        }
        .section-header {
            color: #E2725B !important;
        }
        .sub-text {
            color: #94A3B8 !important;
        }
    }

    /* Main container styling for mobile look */
    .block-container {
        padding-top: 1.5rem !important;
        padding-bottom: 2rem !important;
        max-width: 540px !important;
        margin: auto;
    }

    /* Header block style */
    .app-header {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 10px;
        padding: 1rem 0;
        margin-bottom: 1.25rem;
        background: rgba(226, 114, 91, 0.1);
        border-radius: 16px;
        border: 1px solid rgba(226, 114, 91, 0.2);
    }
    .app-logo {
        font-size: 2.2rem;
    }
    .app-title {
        font-family: 'Prompt', sans-serif;
        font-size: 1.8rem;
        font-weight: 700;
        color: #E2725B;
        margin: 0;
    }
    .app-subtitle {
        text-align: center;
        font-size: 0.95rem;
        color: #64748B;
        margin-top: -10px;
        margin-bottom: 1.5rem;
    }

    /* Section headers */
    .section-header {
        font-size: 1.12rem;
        font-weight: 600;
        color: #1E293B;
        margin-top: 1.5rem;
        margin-bottom: 0.75rem;
        display: flex;
        align-items: center;
        gap: 8px;
        border-left: 4px solid #E2725B;
        padding-left: 10px;
    }

    /* Procedure Summary Box */
    .proc-summary-box {
        margin-top: 10px;
        padding: 12px 14px;
        background-color: rgba(255, 255, 255, 0.7);
        border: 1px solid rgba(226, 114, 91, 0.2);
        border-radius: 12px;
        font-size: 0.95rem;
        line-height: 1.6;
    }

    /* Result Card (Self-contained Recommendation & Guidance Boxes) */
    .result-card {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 16px;
        padding: 1.25rem;
        margin-top: 0.75rem;
        margin-bottom: 1.25rem;
        border: 2px solid #E2725B;
        box-shadow: 0 6px 20px rgba(226, 114, 91, 0.12);
    }
    .result-card.result-danger {
        border-color: #EF4444;
        background: #FEF2F2;
        color: #991B1B;
    }

    /* Dynamic badge styling */
    .badge {
        display: inline-block;
        padding: 4px 10px;
        border-radius: 12px;
        font-size: 0.8rem;
        font-weight: 600;
        margin-right: 6px;
        text-transform: uppercase;
    }
    .badge-success { background-color: #D1FAE5; color: #065F46; }
    .badge-warning { background-color: #FEF3C7; color: #92400E; }
    .badge-danger { background-color: #FEE2E2; color: #991B1B; }
    .badge-info { background-color: #E0F2FE; color: #075985; }

    /* Custom Streamlit component overrides */
    div[data-testid="stHorizontalBlock"] {
        gap: 0.5rem !important;
    }
    
    /* Styled lists for recommendations */
    .rec-list {
        list-style-type: none;
        padding-left: 0;
        margin: 0;
    }
    .rec-item {
        position: relative;
        padding-left: 24px;
        margin-bottom: 12px;
        font-size: 0.95rem;
        line-height: 1.55;
    }
    .rec-item::before {
        content: "•";
        position: absolute;
        left: 8px;
        color: #E2725B;
        font-size: 1.3rem;
        top: -2px;
    }
    
    /* Custom selectbox text wrapping & navy blue color */
    div[data-testid="stSelectbox"] {
        height: auto !important;
        margin-bottom: 0.75rem;
    }
    div[data-baseweb="select"] {
        height: auto !important;
    }
    div[data-baseweb="select"] > div {
        min-height: 44px !important;
        height: auto !important;
        padding: 6px 12px !important;
        white-space: normal !important;
        word-break: break-word !important;
        overflow-wrap: break-word !important;
        color: #000080 !important;
    }
    div[data-baseweb="select"] [data-testid="stMarkdownContainer"] p,
    div[data-baseweb="select"] span,
    div[data-baseweb="select"] div {
        white-space: normal !important;
        word-break: break-word !important;
        overflow-wrap: break-word !important;
        text-overflow: unset !important;
        line-height: 1.4 !important;
        color: #000080 !important;
        font-weight: 500;
    }
    
    /* Dropdown popover list items - navy blue text */
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] > div {
        max-width: 95vw !important;
    }
    div[data-baseweb="popover"] ul,
    ul[role="listbox"] {
        padding: 4px 0 !important;
    }
    div[data-baseweb="popover"] li,
    div[data-baseweb="popover"] [role="option"],
    div[data-baseweb="popover"] span,
    ul[role="listbox"] li,
    ul[role="listbox"] div[role="option"],
    ul[role="listbox"] [data-testid="stMarkdownContainer"] p {
        white-space: normal !important;
        word-break: break-word !important;
        overflow-wrap: break-word !important;
        height: auto !important;
        min-height: 44px !important;
        line-height: 1.45 !important;
        padding: 10px 14px !important;
        border-bottom: 1px solid rgba(0, 0, 0, 0.06) !important;
        color: #000080 !important;
        font-weight: 500;
    }
    div[data-baseweb="popover"] li:last-child,
    div[data-baseweb="popover"] [role="option"]:last-child,
    ul[role="listbox"] li:last-child {
        border-bottom: none !important;
    }
    
    /* Auth Card styling */
    .auth-card {
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-radius: 16px;
        padding: 1.5rem 1.25rem;
        border: 1px solid rgba(226, 114, 91, 0.3);
        box-shadow: 0 8px 24px rgba(149, 157, 165, 0.1);
        text-align: center;
        margin-bottom: 1.25rem;
    }
    
    /* Footer styling */
    .disclaimer {
        font-size: 0.78rem;
        color: #94A3B8;
        text-align: center;
        margin-top: 2rem;
        padding: 12px;
        border-top: 1px solid rgba(0, 0, 0, 0.08);
        line-height: 1.5;
    }
</style>
""", unsafe_allow_html=True)

# App Header
st.markdown("""
<div class="app-header">
    <span class="app-logo">🩺</span>
    <span class="app-title">PrePro App</span>
</div>
<div class="app-subtitle">แนวทางการจัดการผู้ป่วยได้รับยาต้านเกล็ดเลือด/ยาต้านการแข็งตัวของเลือดก่อนทำหัตถการ</div>
""", unsafe_allow_html=True)

# --- User Screening / Authentication Gate ---
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    st.markdown("""
    <div class="auth-card">
        <div style="font-size: 2.4rem; margin-bottom: 0.4rem;">🔐</div>
        <div style="font-size: 1.2rem; font-weight: 700; color: #1E293B; margin-bottom: 0.3rem;">การคัดกรองผู้ใช้งาน (User Screening)</div>
        <div style="font-size: 0.9rem; color: #64748B;">กรุณาระบุรหัสผ่านเพื่อเข้าใช้งาน PrePro App</div>
    </div>
    """, unsafe_allow_html=True)
    
    with st.form("auth_form", clear_on_submit=False):
        access_code = st.text_input(
            "🔑 รหัสเข้าใช้งาน (Access Code):",
            type="password",
            placeholder="กรอกรหัสผ่าน...",
            help="กรุณากรอกรหัสผ่านเพื่อเริ่มใช้งาน"
        )
        submit_btn = st.form_submit_button("เข้าสู่ระบบ (Enter)", use_container_width=True, type="primary")
        
        if submit_btn:
            if access_code.strip().lower() == "warfarin":
                st.session_state.authenticated = True
                st.success("✅ ยืนยันรหัสถูกต้อง กำลังเข้าสู่ระบบ...")
                st.rerun()
            else:
                st.error("❌ รหัสผ่านไม่ถูกต้อง กรุณาลองใหม่อีกครั้ง")
                
    st.markdown("""
    <div class="disclaimer">
        ⚠️ สำหรับแพทย์และบุคลากรทางการแพทย์ที่ได้รับอนุญาตเท่านั้น<br>
        PrePro App: แนวทางการจัดการผู้ป่วยได้รับยาต้านเกล็ดเลือด/ยาต้านการแข็งตัวของเลือดก่อนทำหัตถการ<br>
        เกณฑ์สำหรับใช้ใน รพ. ศิริราช
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# Sidebar user status & logout
with st.sidebar:
    st.markdown("### 🔐 ผู้ใช้งาน")
    st.success("สถานะ: ยืนยันตัวตนเรียบร้อย")
    if st.button("🔒 ออกจากระบบ (Lock App)", use_container_width=True):
        st.session_state.authenticated = False
        st.rerun()

# --- Data Definitions (Tables 1, 2, 3, 4.1, 4.2, 5.1, 5.2, 7, 8) ---

# Procedures Data grouped by Clinical Category
procedures_data = {
    "Chest Interventions (ระบบหายใจและทรวงอก)": {
        "FOB with airway inspection": "Minimal",
        "FOB with bronchoalveolar lavage (BAL)": "Minimal",
        "Thoracentesis": "Low-Moderate",
        "FOB with bronchial brushing (simple case)": "Low-Moderate",
        "EBUS with TBNA (simple case)": "Low-Moderate",
        "Pleuroscopy without biopsy": "Low-Moderate",
        "FOB with TBB or bronchial biopsy": "High",
        "EBUS with biopsy": "High",
        "Rigid bronchoscopy with endobronchial treatment with tumor removal (hot/cold therapy, balloon, stent)": "High",
        "Transthoracic lung biopsy (CT-guided or ultrasound-guided)": "High",
        "Closed needle pleural biopsy": "High",
        "Chest tube insertion": "High",
        "Pleuroscopy with biopsy": "High",
        "Tracheostomy, percutaneous": "High"
    },
    "Gastrointestinal Interventions (ระบบทางเดินอาหาร)": {
        "Endoscopy without biopsy/resection": "Minimal",
        "Abdominal paracentesis": "Minimal",
        "Manometry": "Minimal",
        "pH monitoring": "Minimal",
        "Video capsule": "Minimal",
        "Endoscopy with biopsy": "Low-Moderate",
        "Complex endoscopy (ERCP with sphincterotomy)": "High",
        "Polypectomy": "High",
        "PEG (Percutaneous Endoscopic Gastrostomy)": "High",
        "Liver biopsy": "High",
        "Treatment of varices": "High",
        "POEM (Peroral Endoscopic Myotomy)": "High",
        "Balloon dilation": "High",
        "EUS-guided biliary drainage": "High",
        "EUS-FNA (Endoscopic ultrasound with fine needle aspiration)": "High"
    },
    "Cardiovascular Interventions (ระบบหัวใจและหลอดเลือด)": {
        "Pacemaker or cardioverter defibrillator device implantation (warfarin)": "Minimal",
        "Pacemaker or cardioverter defibrillator device implantation (DOACs)": "Low-Moderate",
        "Coronary angiography": "Low-Moderate",
        "Electrophysiological study (EPS) or catheter ablation (simple case)": "Low-Moderate",
        "TAVI": "High",
        "Pericardiocentesis": "High"
    },
    "Others (หัตถการอื่นๆ)": {
        "Dental interventions (extraction 1-3 teeth, paradental surgery, incision of abscess, implants, restorations)": "Minimal",
        "Arthrocentesis": "Minimal",
        "Intraarticular injection": "Minimal",
        "Bone marrow aspiration/biopsy": "Minimal",
        "PICC line insertion": "Minimal",
        "A-line insertion": "Minimal",
        "Central venous catheter insertion": "Low-Moderate",
        "Double lumen catheter insertion": "Low-Moderate",
        "Thyroid with fine needle aspiration (FNA)": "Low-Moderate",
        "Lumbar puncture": "High",
        "Kidney biopsy": "High"
    }
}

# Flatten procedures for selection
all_procedures = {}
for category, items in procedures_data.items():
    for proc, risk in items.items():
        all_procedures[proc] = {"risk": risk, "category": category}

# Navigation Tabs using st.tabs
tab_main, tab_resumption = st.tabs([
    "📋 Pre-Op Evaluation", 
    "🔄 Post-Bleeding Resumption"
])

# =====================================================================
# TAB 1: PRE-PROCEDURE EVALUATION
# =====================================================================
with tab_main:
    st.markdown('<div class="section-header">1. การประเมินผู้ป่วย (Patient Baselines)</div>', unsafe_allow_html=True)
    
    indication = st.radio(
        "มีข้อบ่งชี้ที่ชัดเจนในการทำหัตถการหรือไม่?",
        options=["มีข้อบ่งชี้ชัดเจน (Clear indication)", "ไม่มีหรือไม่ชัดเจน (No or unclear indication)"],
        index=0
    )
    
    if indication == "ไม่มีหรือไม่ชัดเจน (No or unclear indication)":
        st.error("⚠️ คำแนะนำ: งดทำหัตถการ (Omit procedure) เนื่องจากไม่มีข้อบ่งชี้ที่ชัดเจน")
        
    abnormal_bleed = st.radio("มีโรคเลือดออกผิดปกติอยู่เดิม? (Known bleeding disorder)", ["ไม่มี", "มี"], horizontal=True)
    low_platelet = st.radio("ภาวะเกล็ดเลือดต่ำ? (Thrombocytopenia)", ["ไม่มี", "มี"], horizontal=True)
    ckd = st.radio("ไตวายเรื้อรัง (CKD) Cr > 4, GFR < 15, หรือ BUN >= 70?", ["ไม่มี", "มี"], horizontal=True)
    coag_abnormal = st.radio("ผลเลือดผิดปกติ (APTT ratio > 1.5, PT > 16s, หรือ Fibrinogen < 200 mg/dL)?", ["ไม่มี", "มี"], horizontal=True)

    # 2. Procedure selection
    st.markdown('<div class="section-header">2. เลือกหัตถการประเมินความเสี่ยง (Procedure & Bleeding Risk)</div>', unsafe_allow_html=True)
    
    # Category Filter for easy navigation
    cat_options = ["ทุกกลุ่มหัตถการ (All Categories)"] + list(procedures_data.keys())
    selected_cat_filter = st.selectbox("📂 กรองตามกลุ่มหัตถการ (Filter by Category):", options=cat_options)
    
    if selected_cat_filter == "ทุกกลุ่มหัตถการ (All Categories)":
        proc_options = list(all_procedures.keys())
    else:
        proc_options = list(procedures_data[selected_cat_filter].keys())
        
    selected_proc = st.selectbox("พิมพ์ค้นหาหรือเลือกหัตถการ (Procedure):", options=proc_options)
    
    selected_risk = all_procedures[selected_proc]["risk"]
    selected_cat = all_procedures[selected_proc]["category"]
    
    # Risk Badge Display
    if selected_risk == "Minimal":
        risk_html = '<span class="badge badge-success">ต่ำมาก (Minimal Risk)</span>'
    elif selected_risk == "Low-Moderate":
        risk_html = '<span class="badge badge-warning">ต่ำถึงปานกลาง (Low-Moderate Risk)</span>'
    else:
        risk_html = '<span class="badge badge-danger">สูง (High Risk)</span>'
        
    st.markdown(f"""
    <div class="proc-summary-box">
        <strong>หัตถการที่เลือก:</strong> {selected_proc}<br/>
        <strong>กลุ่มหัตถการ:</strong> {selected_cat}<br/>
        <strong>ความเสี่ยงเลือดออก (Bleeding Risk):</strong> {risk_html}
    </div>
    """, unsafe_allow_html=True)

    # 3. Thrombosis Risk Checkboxes
    st.markdown('<div class="section-header">3. ประเมินความเสี่ยงลิ่มเลือดอุดตัน (Thrombosis Risk)</div>', unsafe_allow_html=True)
    st.caption("เลือกภาวะผู้ป่วย (เลือกได้มากกว่า 1 ข้อ):")
    
    st.markdown("**ลิ่มเลือดอุดตันในหลอดเลือดดำ (VTE)**")
    vte_high = st.checkbox("VTE < 3 เดือน หรือมะเร็งตับอ่อน/สมอง/กระเพาะ/หลอดอาหารที่ยังไม่หาย")
    vte_mod = st.checkbox("VTE 3-12 เดือน หรือมะเร็งอวัยวะอื่นๆ ที่ยังไม่หาย หรือ recurrent VTE")
    vte_low = st.checkbox("VTE มานาน > 12 เดือน")
    aps_high = st.checkbox("Antiphospholipid syndrome / Inherited thrombophilia (Protein C, S, Antithrombin deficiency)")
    
    st.markdown("**หัวใจเต้นผิดจังหวะ (AF)**")
    af_high = st.checkbox("AF ที่มี CHA2DS2-VASc >= 5 หรือเพิ่งเป็น Stroke/TIA < 3 เดือน หรือ Rheumatic AF")
    af_low = st.checkbox("AF ที่มี CHA2DS2-VASc 1-4 (ไม่เคยเป็น Stroke)")
    
    st.markdown("**ลิ้นหัวใจเทียมโลหะ (Metallic Valve)**")
    valve_high = st.checkbox("ลิ้นหัวใจไมตรัลเทียม (Mitral valve prosthesis) หรือ Caged-ball / Tilting-disc หรือ Stroke/TIA < 3 เดือน")
    valve_mod = st.checkbox("Bileaflet Aortic Valve prosthesis ที่มี AF หรือร่วมกับความเสี่ยง stroke อื่นๆ")
    valve_low = st.checkbox("Bileaflet Aortic Valve prosthesis ที่ไม่มี AF และไม่มีความเสี่ยง stroke อื่นๆ")
    
    st.markdown("**อื่นๆ**")
    lv_high = st.checkbox("มี LV Thrombus ใน 3 เดือนที่ผ่านมา")
    
    # Calculate thrombosis risk level
    t_risk = "Low"
    if vte_high or aps_high or af_high or valve_high or lv_high:
        t_risk = "High"
    elif vte_mod or valve_mod:
        t_risk = "Moderate"
    elif vte_low or af_low or valve_low:
        t_risk = "Low"
        
    if t_risk == "High":
        t_risk_html = '<span class="badge badge-danger">สูง (High Thrombosis Risk)</span>'
    elif t_risk == "Moderate":
        t_risk_html = '<span class="badge badge-warning">ปานกลาง (Moderate Thrombosis Risk)</span>'
    else:
        t_risk_html = '<span class="badge badge-success">ต่ำ (Low Thrombosis Risk)</span>'
        
    st.markdown(f"<div style='margin-top:10px; margin-bottom:10px;'><strong>ระดับความเสี่ยงลิ่มเลือด:</strong> {t_risk_html}</div>", unsafe_allow_html=True)

    # 4. Medication inputs
    st.markdown('<div class="section-header">4. ยาที่ผู้ป่วยได้รับในปัจจุบัน (Current Medications)</div>', unsafe_allow_html=True)
    
    antiplatelet = st.selectbox(
        "ยาต้านเกล็ดเลือด (Antiplatelet):",
        options=[
            "ไม่มี (None)", 
            "Aspirin (Primary Prevention)", 
            "Aspirin (Secondary Prevention)", 
            "Clopidogrel (Monotherapy)", 
            "Ticagrelor (Monotherapy)",
            "Prasugrel (Monotherapy)",
            "Ticlopidine (Monotherapy)",
            "Cilostazol (Monotherapy)",
            "Beraprost (Monotherapy)",
            "NSAIDs (เช่น Naproxen, Celecoxib, Meloxicam)",
            "NSAIDs (เช่น Ibuprofen, Ketoprofen, Indomethacin)",
            "DAPT (กรณีด่วน: Stent < 1 เดือน หรือ < 6 เดือนที่มีความเสี่ยงสูง หรือ MI < 6 เดือน)", 
            "DAPT (ทั่วไป / Standard)"
        ]
    )
    
    anticoagulant = st.selectbox(
        "ยาละลายลิ่มเลือด (Anticoagulant):",
        options=["ไม่มี (None)", "Warfarin", "Dabigatran", "Direct Xa Inhibitor (เช่น Rivaroxaban, Apixaban, Edoxaban)"]
    )
    
    crcl = 60
    if anticoagulant in ["Dabigatran", "Direct Xa Inhibitor (เช่น Rivaroxaban, Apixaban, Edoxaban)"]:
        crcl = st.number_input("ค่า Creatinine Clearance (CrCl, ml/min):", value=60, min_value=0, max_value=200, step=5)
        st.caption("สมการ Cockcroft-Gault: CrCl = ((140-age) * weight) / (72 * SCr) [สำหรับเพศหญิง คูณด้วย 0.85]")

    # 5. Output Recommendations
    st.markdown('<div class="section-header">📋 สรุปคำแนะนำสำหรับแพทย์ (Recommendations)</div>', unsafe_allow_html=True)
    
    if indication == "ไม่มีหรือไม่ชัดเจน (No or unclear indication)":
        st.markdown("""
        <div class="result-card result-danger">
            <div style='font-weight: 700; font-size: 1.1rem; text-align: center;'>
                ❌ งดทำหัตถการ (Omit procedure) เนื่องจากไม่มีข้อบ่งชี้ที่ชัดเจน
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        recs = []
        
        # --- Baseline Issues ---
        if abnormal_bleed == "มี":
            recs.append("<strong>[โรคเลือดออกผิดปกติ]</strong> แก้ไขสาเหตุที่ทำให้เลือดออกตามโรคที่เป็นอยู่ และแนะนำปรึกษาโลหิตแพทย์ร่วมประเมิน")
            
        if low_platelet == "มี":
            target_pl = "20-50 x 10⁹/L" if selected_risk == "Minimal" else ("50-80 x 10⁹/L" if selected_risk == "Low-Moderate" else "80-100 x 10⁹/L")
            recs.append(f"<strong>[เกล็ดเลือดต่ำ]</strong> รักษาสาเหตุและเตรียมให้เกล็ดเลือดทดแทนเพื่อให้ระดับเกล็ดเลือดเป้าหมาย <strong>{target_pl}</strong> ก่อนทำหัตถการ พร้อมปรึกษาโลหิตแพทย์")
            
        if ckd == "มี":
            recs.append("<strong>[ไตวายเรื้อรัง]</strong> ให้ <strong>DDAVP 0.3 mcg/kg</strong> หยดเข้าหลอดเลือดดำ (IV) ช้าๆ ใน 15-30 นาที ก่อนทำหัตถการ (หัตถการระยะสั้น) และปรึกษาอายุรแพทย์โรคไต")
            
        if coag_abnormal == "มี":
            recs.append("<strong>[ผลเลือดผิดปกติ]</strong> หาสาเหตุที่ทำให้ APTT / PT / Fibrinogen ผิดปกติก่อนทำหัตถการ และแนะนำปรึกษาโลหิตแพทย์")

        # --- Antiplatelet Recommendations ---
        ap_rec = ""
        if antiplatelet != "ไม่มี (None)":
            if antiplatelet == "Aspirin (Primary Prevention)":
                if selected_risk == "Minimal":
                    ap_rec = "หยุด Aspirin 5-7 วัน หรือรับประทานต่อไป (ตามดุลยพินิจของแพทย์ผู้ทำหัตถการ)"
                else:
                    ap_rec = "หยุด Aspirin นาน 5-7 วัน ก่อนทำหัตถการ"
            elif antiplatelet == "Aspirin (Secondary Prevention)":
                if selected_risk == "High":
                    ap_rec = "หยุด Aspirin นาน 5-7 วัน ก่อนทำหัตถการ"
                else:
                    ap_rec = "รับประทาน Aspirin ต่อไปได้โดยไม่ต้องหยุดยา"
            elif antiplatelet == "Clopidogrel (Monotherapy)":
                if selected_risk == "Minimal":
                    ap_rec = "รับประทาน Clopidogrel ต่อไปได้โดยไม่ต้องหยุดยา"
                elif selected_risk == "Low-Moderate":
                    ap_rec = "หยุด Clopidogrel นาน 5 วัน และพิจารณาให้รับประทาน Aspirin แทนชั่วคราว (ขึ้นกับดุลยพินิจแพทย์ผู้ทำหัตถการ)"
                else:
                    ap_rec = "หยุด Clopidogrel นาน 5 วัน ก่อนทำหัตถการ"
            elif antiplatelet == "Ticagrelor (Monotherapy)":
                ap_rec = "รับประทานต่อได้โดยไม่ต้องหยุดยา" if selected_risk == "Minimal" else "หยุด Ticagrelor นาน 5 วัน ก่อนทำหัตถการ"
            elif antiplatelet == "Prasugrel (Monotherapy)":
                ap_rec = "รับประทานต่อได้โดยไม่ต้องหยุดยา" if selected_risk == "Minimal" else "หยุด Prasugrel นาน 7 วัน ก่อนทำหัตถการ"
            elif antiplatelet == "Ticlopidine (Monotherapy)":
                ap_rec = "รับประทานต่อได้โดยไม่ต้องหยุดยา" if selected_risk == "Minimal" else "หยุด Ticlopidine นาน 10-14 วัน ก่อนทำหัตถการ"
            elif antiplatelet == "Cilostazol (Monotherapy)":
                ap_rec = "รับประทานต่อได้โดยไม่ต้องหยุดยา" if selected_risk == "Minimal" else "หยุด Cilostazol นาน 2-3 วัน ก่อนทำหัตถการ"
            elif antiplatelet == "Beraprost (Monotherapy)":
                ap_rec = "รับประทานต่อได้โดยไม่ต้องหยุดยา" if selected_risk == "Minimal" else "หยุด Beraprost นาน 4-5 วัน ก่อนทำหัตถการ"
            elif antiplatelet == "NSAIDs (เช่น Naproxen, Celecoxib, Meloxicam)":
                ap_rec = "รับประทานต่อได้โดยไม่ต้องหยุดยา" if selected_risk == "Minimal" else "หยุดยาบรรเทาอาการอักเสบกลุ่ม NSAID นาน 3-4 วัน ก่อนทำหัตถการ"
            elif antiplatelet == "NSAIDs (เช่น Ibuprofen, Ketoprofen, Indomethacin)":
                ap_rec = "รับประทานต่อได้โดยไม่ต้องหยุดยา" if selected_risk == "Minimal" else "หยุดยาบรรเทาอาการอักเสบกลุ่ม NSAID นาน 1 วัน ก่อนทำหัตถการ"
            elif "DAPT" in antiplatelet:
                is_high_dapt = "Stent < 1 เดือน" in antiplatelet
                if is_high_dapt:
                    if selected_risk == "Minimal":
                        ap_rec = "<strong>เลื่อนการผ่าตัด/หัตถการออกไปก่อน</strong> หากเลื่อนไม่ได้ให้กิน DAPT ทั้ง 2 ชนิดต่อไป (ควรปรึกษาอายุรแพทย์โรคหัวใจ)"
                    elif selected_risk == "Low-Moderate":
                        ap_rec = "<strong>เลื่อนการผ่าตัด/หัตถการออกไปก่อน</strong> หากเลื่อนไม่ได้ให้กิน Aspirin ต่อ และหยุด P2Y12 Inhibitor (เช่น Clopidogrel) 5-7 วันก่อนหัตถการ (ควรปรึกษาอายุรแพทย์โรคหัวใจ)"
                    else:
                        ap_rec = "<strong>เลื่อนการผ่าตัด/หัตถการออกไปก่อน</strong> หากเลื่อนไม่ได้และเสี่ยงสูงมาก ให้หยุดยาต้านเกล็ดเลือดทั้งหมดก่อนทำหัตถการ (ต้องปรึกษาอายุรแพทย์โรคหัวใจร่วมประเมินความเสี่ยง)"
                else: # General DAPT
                    if selected_risk == "Minimal":
                        ap_rec = "รับประทาน DAPT ทั้ง 2 ชนิดต่อไปโดยไม่ต้องหยุดยา"
                    elif selected_risk == "Low-Moderate":
                        ap_rec = "ให้รับประทาน Aspirin ต่อ และหยุด P2Y12 Inhibitor (Clopidogrel 5 วัน, Ticagrelor 5 วัน, Prasugrel 7 วัน)"
                    else:
                        ap_rec = "หยุดยาต้านเกล็ดเลือดทั้ง 2 ชนิดชั่วคราว (หยุด 5-7 วัน)"
                        
            recs.append(f"🔵 <span class='badge badge-info'>ยาต้านเกล็ดเลือด</span> {ap_rec}")

        # --- Anticoagulant Recommendations ---
        ac_rec = ""
        if anticoagulant != "ไม่มี (None)":
            if anticoagulant == "Warfarin":
                if selected_risk == "Minimal":
                    ac_rec = "ไม่ต้องหยุด Warfarin หรือหยุด 3-5 วัน ขึ้นกับดุลยพินิจของแพทย์ผู้ทำหัตถการ"
                else: # Low-Moderate or High risk
                    if t_risk in ["Moderate", "High"]:
                        ac_rec = "หยุด Warfarin นาน 5 วัน (จนกว่า INR < 1.5) และ <strong>เริ่มให้ LMWH (Bridging therapy)</strong> หลังหยุดยา 2 วัน โดยต้องหยุด LMWH ก่อนทำหัตถการ 24 ชั่วโมง"
                    else:
                        ac_rec = "หยุด Warfarin นาน 5 วัน ก่อนทำหัตถการ (เป้าหมาย INR < 1.5) โดยไม่ต้องทำ Bridging therapy"
            elif anticoagulant == "Dabigatran":
                if selected_risk == "Minimal":
                    ac_rec = "ไม่ต้องหยุด Dabigatran หรือขึ้นกับดุลยพินิจแพทย์ผู้ทำหัตถการ"
                else:
                    if crcl > 50:
                        ap_day = "24 ชั่วโมง" if selected_risk == "Low-Moderate" else "48 ชั่วโมง"
                        ac_rec = f"หยุด Dabigatran ก่อนทำหัตถการนาน <strong>{ap_day}</strong> (CrCl > 50)"
                    elif crcl >= 30:
                        ap_day = "48 ชั่วโมง" if selected_risk == "Low-Moderate" else "96 ชั่วโมง"
                        ac_rec = f"หยุด Dabigatran ก่อนทำหัตถการนาน <strong>{ap_day}</strong> (CrCl 30-50)"
                    else:
                        ac_rec = "CrCl < 30 ml/min: <strong>ต้องปรึกษาโลหิตแพทย์ร่วมประเมินความเสี่ยง</strong>"
            elif anticoagulant == "Direct Xa Inhibitor (เช่น Rivaroxaban, Apixaban, Edoxaban)":
                if selected_risk == "Minimal":
                    ac_rec = "ไม่ต้องหยุด Direct Xa inhibitor หรือขึ้นกับดุลยพินิจแพทย์ผู้ทำหัตถการ"
                else:
                    if crcl >= 30:
                        ap_day = "24 ชั่วโมง" if selected_risk == "Low-Moderate" else "48 ชั่วโมง"
                        ac_rec = f"หยุด Direct Xa inhibitor ก่อนทำหัตถการนาน <strong>{ap_day}</strong> (CrCl >= 30)"
                    else:
                        ac_rec = "CrCl < 30 ml/min: <strong>ต้องปรึกษาโลหิตแพทย์ร่วมประเมินความเสี่ยง</strong>"
                        
            recs.append(f"🟢 <span class='badge badge-success'>ยาต้านการแข็งตัวของเลือด</span> {ac_rec}")

        # --- Post-op Resumption ---
        post_rec = "เมื่อสามารถควบคุมภาวะเลือดออกได้เรียบร้อย เริ่มรับประทานยาต้านเกล็ดเลือด/ละลายลิ่มเลือดต่อ <strong>24 ชั่วโมง</strong> หลังทำหัตถการ หากยังจำเป็นต้องใช้ยาต่อเนื่อง"
        if selected_risk == "High":
            post_rec = "เมื่อสามารถควบคุมภาวะเลือดออกได้เรียบร้อย เริ่มรับประทานยาต้านเกล็ดเลือด/ละลายลิ่มเลือดต่อ <strong>48-72 ชั่วโมง</strong> หลังทำหัตถการ หากยังจำเป็นต้องใช้ยาต่อเนื่อง"
        recs.append(f"🟠 <span class='badge badge-warning'>หลังทำหัตถการ</span> {post_rec}")

        # Display recommendation list in clean result card
        if len(recs) == 0:
            st.markdown("""
            <div class="result-card">
                <div style='color: grey; font-style: italic; text-align: center;'>ไม่มีคำแนะนำเพิ่มเติม (ผู้ป่วยไม่ต้องปรับยา)</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            items_html = "".join([f'<li class="rec-item">{item}</li>' for item in recs])
            st.markdown(f"""
            <div class="result-card">
                <ul class="rec-list">
                    {items_html}
                </ul>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="disclaimer">⚠️ ข้อจำกัดความรับผิดชอบ: แอพพลิเคชั่นนี้พัฒนาขึ้นเพื่อประกอบการตัดสินใจของบุคลากรทางการแพทย์เท่านั้น การตัดสินใจรักษาขั้นสุดท้ายขึ้นอยู่กับดุลยพินิจของแพทย์ผู้รักษาและผู้ทำหัตถการ<br>เกณฑ์สำหรับใช้ใน รพ. ศิริราช</div>', unsafe_allow_html=True)


# =====================================================================
# TAB 2: POST-BLEEDING RESUMPTION CALCULATOR
# =====================================================================
with tab_resumption:
    st.markdown('<div class="section-header">การเริ่มยาใหม่หลังจากควบคุมภาวะเลือดออกได้แล้ว</div>', unsafe_allow_html=True)
    
    med_type = st.radio(
        "ประเภทของยาที่ต้องการเริ่มใหม่ (Medication Type):",
        options=["ยาต้านเกล็ดเลือด (Antiplatelet)", "ยาต้านการแข็งตัวของเลือด (Anticoagulant)"]
    )
    
    # Site of bleeding selection
    if med_type == "ยาต้านเกล็ดเลือด (Antiplatelet)":
        bleed_site = st.selectbox(
            "ลักษณะของภาวะเลือดออก (Bleeding Site/Type):",
            options=[
                "เลือดออกในสมอง (Epidural/subdural/Intraparenchymal/Subarachnoid/Traumatic)",
                "แผลเลือดออกรุนแรงในระบบทางเดินอาหาร (High-risk bleeding GI ulcer)",
                "แผลเลือดออกความเสี่ยงต่ำในทางเดินอาหาร (Low-risk bleeding GI ulcer)"
            ]
        )
    else:
        bleed_site = st.selectbox(
            "ลักษณะของภาวะเลือดออก (Bleeding Site/Type):",
            options=[
                "เลือดออกในสมอง (Epidural/subdural/Intraparenchymal/Subarachnoid/Traumatic)",
                "เลือดออกทางเดินอาหารจากแผล (Bleeding GI ulcer)",
                "เลือดออกในกล้ามเนื้อ/ในช่องท้อง (Iliopsoas, other muscle site, abdominal hematoma)"
            ]
        )
        
    t_risk_post = st.radio(
        "ความเสี่ยงลิ่มเลือดอุดตันของผู้ป่วย (Patient Thromboembolic Risk):",
        options=["ต่ำ (Low)", "ปานกลางถึงสูง (Moderate to High)"]
    )

    # Calculation Output for Resumption
    st.markdown('<div class="section-header">🎯 แนะนำระยะเวลาการกลับมาเริ่มยา (Resumption Guidance)</div>', unsafe_allow_html=True)
    
    res_time = ""
    res_note = ""
    
    if med_type == "ยาต้านเกล็ดเลือด (Antiplatelet)":
        if "ในสมอง" in bleed_site:
            if t_risk_post == "ต่ำ (Low)":
                res_time = "30 วัน (30 days)"
                res_note = "ควรส่งปรึกษาอายุรแพทย์โรคประสาทหรือประสาทศัลยแพทย์เพื่อช่วยประเมินร่วมกัน"
            else:
                res_time = "7-14 วัน (7-14 days)"
                res_note = "พิจารณาเริ่มเร็วเนื่องจากความเสี่ยงลิ่มเลือดอุดตันสูง ควรปรึกษาทีมอายุรแพทย์ประสาทวิทยา"
        elif "High-risk bleeding GI ulcer" in bleed_site:
            if t_risk_post == "ต่ำ (Low)":
                res_time = "พิจารณาข้อบ่งชี้ใหม่ (Re-evaluate indication)"
                res_note = "หากผู้ป่วยกินยาต้านเกล็ดเลือดเพื่อการป้องกันแบบปฐมภูมิ (Primary Prevention) และไม่มีข้อบ่งชี้ชัดเจน แนะนำให้หยุดยาอย่างถาวร"
            else:
                res_time = "3-5 วัน สำหรับ Aspirin เดี่ยว และ ทันที สำหรับ Aspirin ใน DAPT"
                res_note = "หากรับประทาน DAPT ให้เริ่ม Aspirin ทันทีหลังหยุดเลือดได้ และเริ่ม Clopidogrel ภายใน 5 วัน ควรปรึกษาแพทย์โรคทางเดินอาหาร"
        elif "Low-risk bleeding GI ulcer" in bleed_site:
            if t_risk_post == "ต่ำ (Low)":
                res_time = "เริ่ม Aspirin ได้ทันที (Resume ASA immediately)"
                res_note = "หากไม่มีข้อบ่งชี้ชัดเจน แนะนำให้หยุดยาต้านเกล็ดเลือดถาวร"
            else:
                res_time = "เริ่ม Aspirin หรือ DAPT ได้ทันที (Resume immediately)"
                res_note = "สามารถเริ่มรับประทานยาต่อได้ทันทีเมื่อไม่มีอาการเลือดออกเฉียบพลัน"
    else: # Anticoagulant
        if "ในสมอง" in bleed_site:
            if t_risk_post == "ต่ำ (Low)":
                res_time = "4-8 สัปดาห์ (4-8 weeks)"
                res_note = "การกลับมาเริ่มยาหลังเลือดออกในสมองต้องหารือร่วมกันกับประสาทศัลยแพทย์และผู้เชี่ยวชาญเสมอ"
            else:
                res_time = "7-14 วัน (7-14 days)"
                res_note = "⚠️ <strong>ข้อควรระวัง:</strong> ผู้ที่เปลี่ยนลิ้นหัวใจโลหะ (Metallic valve replacement) ควรรออย่างน้อย 14 วัน ยกเว้นในกรณีเสี่ยงสูงมาก (ลิ้นไมตรัล, AF ร่วมด้วย หรือเคยอุดตัน) ให้พิจารณาเริ่มภายใน 7 วัน ภายใต้คำแนะนำของแพทย์เฉพาะทาง"
        elif "ทางเดินอาหาร" in bleed_site:
            if t_risk_post == "ต่ำ (Low)":
                res_time = "ภายใน 30 วัน หรือพิจารณาหยุดยาถาวร"
                res_note = "พิจารณาหยุดหากประเมินแล้วไม่มีข้อบ่งชี้ชัดเจนในการให้ยาละลายลิ่มเลือดต่อ"
            else:
                res_time = "ภายใน 7 วัน (Within 7 days)"
                res_note = "แนะนำให้เริ่มยาเร็วเมื่อสามารถควบคุมภาวะเลือดออกในระบบทางเดินอาหารได้สมบูรณ์"
        elif "กล้ามเนื้อ" in bleed_site:
            if t_risk_post == "ต่ำ (Low)":
                res_time = "14 วัน (14 days)"
                res_note = "ประเมินว่าไม่มีอาการปวด ปูดบวมเพิ่มขึ้น หรือภาวะซีดคงที่"
            else:
                res_time = "7-14 วัน (7-14 days)"
                res_note = "ประเมินระดับสัญญาณชีพและปริมาณของก้อนเลือดออกอย่างสม่ำเสมอ"
                
    st.markdown(f"""
    <div class="result-card">
        <div style="text-align: center; margin-bottom: 15px;">
            <div style="font-size: 0.9rem; color: #64748B; font-weight: 500;">ระยะเวลาที่เหมาะสมในการเริ่มยาใหม่</div>
            <div style="font-size: 1.4rem; color: #E2725B; font-weight: 700; margin-top: 5px;">{res_time}</div>
        </div>
        <div style="border-top: 1px solid rgba(0,0,0,0.08); padding-top: 10px; font-size: 0.9rem; line-height: 1.5;">
            💡 <strong>คำแนะนำเพิ่มเติม:</strong> {res_note}
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="disclaimer">⚠️ ข้อจำกัดความรับผิดชอบ: แอพพลิเคชั่นนี้พัฒนาขึ้นเพื่อประกอบการตัดสินใจของบุคลากรทางการแพทย์เท่านั้น การตัดสินใจรักษาขั้นสุดท้ายขึ้นอยู่กับดุลยพินิจของแพทย์ผู้รักษาและผู้ทำหัตถการ<br>เกณฑ์สำหรับใช้ใน รพ. ศิริราช</div>', unsafe_allow_html=True)
