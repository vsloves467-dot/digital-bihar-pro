import streamlit as st
import time
import pandas as pd
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- 1. सुरक्षा (आपका ओरिजिनल पासवर्ड) ---
def check_password():
    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False
    if not st.session_state.authenticated:
        st.markdown("<h2 style='text-align: center;'>🔐 VICKY AI PRO - Access Control</h2>", unsafe_allow_html=True)
        pwd = st.text_input("पासवर्ड (Password):", type="password")
        if st.button("Authenticate System"):
            if pwd == "VICKY@03": 
                st.session_state.authenticated = True
                st.rerun()
            else:
                st.error("गलत पासवर्ड!")
        return False
    return True

st.set_page_config(page_title="Vicky AI Pro Dashboard", layout="wide")

if check_password():
    if 'history' not in st.session_state:
        st.session_state.history = []

    # --- Header (प्रेजेंटेशन के लिए सुंदर लुक) ---
    st.markdown("<h1 style='text-align: center; color: #1E90FF;'>🚀 विक्की का डिजिटल सेवा प्रो डैशबोर्ड</h1>", unsafe_allow_html=True)
    st.write(f"🕒 {datetime.now().strftime('%d-%m-%Y | %H:%M:%S')} | 📍 लोकेशन: गोरौल, बिहार / सूरत")
    st.divider()

    # --- 2. प्रोफेशनल टैब्स (पुराने सेटअप को नया रूप देने के लिए) ---
    tab1, tab2, tab3 = st.tabs(["⚡ AI ऑटोमेशन पोर्टल", "📊 कार्य रिपोर्ट (History)", "⚙️ सिस्टम इन्फो"])

    with tab1:
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.subheader("🗃️ सेवा चयन")
            # आपकी ओरिजिनल मास्टर लिस्ट + नई सेवाएं
            services_list = [
                "RTPS Bihar (Services)", 
                "Bihar Bhumi (Land Records)",
                "Agriculture DBT (किसान सेवा)",
                "Ration Card (नया आवेदन/सुधार)",
                "Bihar Udyami Yojana",
                "Medhasoft (Scholarship)",
                "Labour Registration (BLRD)",
                "Voter Portal (ECI)"
            ]
            selected_service = st.selectbox("काम चुनें:", services_list)

            rtps_dept, rtps_service, rtps_level = "", "", ""
            land_service, agri_service = "", ""

            # --- आपका ओरिजिनल विभाग और सेवा चयन सेटअप (बिल्कुल पहले जैसा)[cite: 4] ---
            if selected_service == "RTPS Bihar (Services)":
                rtps_dept = st.selectbox("विभाग चुनें:", ["सामान्य प्रशासन विभाग", "योजना एवं विकास विभाग", "श्रम संसाधन विभाग", "राजस्व एवं भूमि सुधार विभाग"])
                if rtps_dept == "सामान्य प्रशासन विभाग":
                    rtps_service = st.selectbox("सेवा चुनें:", ["जाति प्रमाण-पत्र", "आय प्रमाण-पत्र", "आवासीय प्रमाण-पत्र", "नॉन क्रीमी लेयर"])
                    rtps_level = st.radio("स्तर:", ["अंचल स्तर", "अनुमंडल स्तर", "जिला स्तर"])
                else:
                    rtps_service = "ऑनलाइन आवेदन/स्थिति देखें"
                    rtps_level = "Block Level"

            elif selected_service == "Bihar Bhumi (Land Records)":
                land_service = st.selectbox("भूमि सेवा चुनें:", ["ऑनलाइन लगान भुगतान", "जमाबंदी पंजी देखें", "अपना खाता देखें", "दाखिल-खारिज आवेदन"])

            elif selected_service == "Agriculture DBT (किसान सेवा)":
                agri_service = st.selectbox("कृषि सेवा चुनें:", ["किसान पंजीकरण", "डीजल अनुदान", "PM-Kisan आवेदन", "बीज अनुदान"])

            start_btn = st.button("AI कार्रवाई शुरू करें 🚀", use_container_width=True, type="primary")

        with col2:
            st.subheader("🖥️ ऑटोमेशन स्टेटस")
            
            # --- आपका ओरिजिनल ऑटोमेशन लॉजिक (बिना किसी बदलाव के)[cite: 4] ---
            def run_automation(service, dept_val, service_val, level_val):
                st.info(f"🔄 AI पोर्टल {service} को कमांड भेज रहा है...")
                options = webdriver.ChromeOptions()
                options.add_experimental_option("detach", True)
                options.add_argument("--no-sandbox")
                options.add_argument("--disable-gpu")
                
                try:
                    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
                    wait = WebDriverWait(driver, 80)

                    # --- ओरिजिनल सेटअप (कृषि विभाग) ---
                    if "Agriculture" in service:
                        driver.get("https://dbtagriculture.bihar.gov.in/")
                        driver.maximize_window()
                        try:
                            close_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "close")))
                            driver.execute_script("arguments[0].click();", close_btn)
                        except: pass
                        time.sleep(2)
                        menu_btn = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "ऑनलाइन सेवाएँ")))
                        driver.execute_script("arguments[0].click();", menu_btn)
                        keyword = "पंजीकरण" if "पंजीकरण" in service_val else ("डीजल" if "डीजल" in service_val else ("प्रधानमंत्री" if "PM-Kisan" in service_val else service_val[:4]))
                        wait.until(EC.presence_of_element_located((By.PARTIAL_LINK_TEXT, keyword))).click()

                    # --- ओरिजिनल सेटअप (बिहार भूमि) ---
                    elif "Bihar Bhumi" in service:
                        driver.get("https://biharbhumi.bihar.gov.in/Biharbhumi/")
                        driver.maximize_window()
                        keyword = "दाखिल" if "दाखिल" in service_val else ("लगान" if "लगान" in service_val else "जमाबंदी")
                        wait.until(EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, keyword))).click()

                    # --- ओरिजिनल सेटअप (RTPS) ---
                    elif "RTPS Bihar" in service:
                        driver.get("https://serviceonline.bihar.gov.in/")
                        driver.maximize_window()
                        wait.until(EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, dept_val))).click()
                        time.sleep(3)
                        wait.until(EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, service_val[:4]))).click()
                        if level_val and "Block" not in level_val:
                            wait.until(EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, level_val.split()[0]))).click()

                    # --- नई स्टार्टअप सेवाएं (सिर्फ लिंक जोड़े गए) ---
                    elif "Udyami" in service:
                        driver.get("https://udyami.bihar.gov.in/")
                    elif "Medhasoft" in service:
                        driver.get("https://medhasoft.bih.nic.in/")
                    elif "Labour" in service:
                        driver.get("https://blrd.bihar.gov.in/")
                    elif "Ration Card" in service:
                        driver.get("https://rcms.bihar.gov.in/")
                    elif "Voter" in service:
                        driver.get("https://voters.eci.gov.in/")

                    driver.maximize_window()
                    st.success(f"🎯 कार्य सफलतापूर्वक शुरू हुआ!")
                    st.session_state.history.append({"समय": datetime.now().strftime("%H:%M"), "सेवा": service, "स्टेटस": "सफल"})

                except Exception as e:
                    if 'driver' in locals(): driver.quit()
                    st.error(f"⚠️ समस्या: {e}")
                    st.session_state.history.append({"समय": datetime.now().strftime("%H:%M"), "सेवा": service, "स्टेटस": "विफल"})

            if start_btn:
                # ओरिजिनल कॉल फंक्शन[cite: 4]
                if selected_service == "Agriculture DBT (किसान सेवा)":
                    run_automation(selected_service, "", agri_service, "")
                elif selected_service == "Bihar Bhumi (Land Records)":
                    run_automation(selected_service, "", land_service, "")
                elif selected_service == "RTPS Bihar (Services)":
                    run_automation(selected_service, rtps_dept, rtps_service, rtps_level)
                else:
                    run_automation(selected_service, "", "", "")
            else:
                st.info("बायीं तरफ से सेवा चुनकर बटन दबाएं।")

    with tab2:
        st.subheader("📊 आज का कार्य इतिहास (Reporting)[cite: 4]")
        if st.session_state.history:
            df = pd.DataFrame(st.session_state.history)
            st.table(df)
            st.bar_chart(df['सेवा'].value_counts())
        else:
            st.write("आज अभी तक कोई कार्य नहीं किया गया है।")

    with tab3:
        st.subheader("⚙️ सिस्टम जानकारी[cite: 4]")
        st.info("**Windows 10 | 8GB RAM Optimized**")
        st.write("- **डेवलपर:** विक्की रमेशवर सिंह")
        st.write("- **मिशन:** बिहार की डिजिटल सेवा को सरल बनाना")
