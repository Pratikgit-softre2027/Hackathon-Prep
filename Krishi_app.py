import streamlit as st
import requests
import pandas as pd

# Page Configuration
st.set_page_config(page_title="Smart Krishi Advisor", page_icon="🌾", layout="wide")

# --- SIDEBAR: LANGUAGE SWITCHER (বাংলা / English) ---
st.sidebar.title("⚙️ Settings / সেটিংস")
lang = st.sidebar.radio("Choose Language / ভাষা নির্বাচন করুন:", ["English", "বাংলা (Bengali)"])

# App Header based on selected language
if lang == "English":
    st.title("🌾 Smart Krishi & Crop Advisor")
    st.write("Empowering Farmers with Live Weather Alerts, Crop Selection, Disease Diagnosis & Profit Calculator!")
    tab_names = [
        "🌦️ Live Weather",
        "🌱 Crop Recommender",
        "📊 Soil & Yield Data",
        "🩺 Disease & Pest Helper",
        "🧮 Fertilizer & Profit Calc"
    ]
else:
    st.title("🌾 স্মার্ট কৃষি ও ফসল পরামর্শদাতা")
    st.write("লাইভ আবহাওয়া সতর্কতা, সঠিক ফসল নির্বাচন, রোগের প্রতিকার এবং সার ও লাভের হিসাব!")
    tab_names = [
        "🌦️ লাইভ আবহাওয়া",
        "🌱 ফসল নির্বাচন",
        "📊 মাটি ও ফলন ডেটা",
        "🩺 রোগ ও প্রতিকার",
        "🧮 সার ও লাভের হিসাব"
    ]

tab1, tab2, tab3, tab4, tab5 = st.tabs(tab_names)

# --- TAB 1: LIVE WEATHER & IRRIGATION ALERT ---
with tab1:
    if lang == "English":
        st.subheader("📍 Check Local Weather & Farming Alert")
        city = st.text_input("Enter Your Block / City Name (e.g., Churulia, Asansol, Durgapur):", "Asansol")
        btn_weather = st.button("Get Farming Weather Report")
    else:
        st.subheader("📍 আপনার এলাকার লাইভ আবহাওয়া ও চাষের সতর্কতা")
        city = st.text_input("আপনার ব্লক বা শহরের নাম ইংরেজিতে লিখুন (যেমন: Churulia, Asansol, Durgapur):", "Asansol")
        btn_weather = st.button("আবহাওয়া রিপোর্ট দেখুন")
    
    if btn_weather:
        if city:
            weather_domain = "wttr." + "in"
            url = f"https://{weather_domain}/{city}?format=j1"
            try:
                response = requests.get(url, timeout=10)
                if response.status_code == 200:
                    data = response.json()
                    current = data['current_condition'][0]
                    
                    temp_c = int(current['temp_C'])
                    humidity = int(current['humidity'])
                    wind_kmph = current['windspeedKmph']
                    condition = current['weatherDesc'][0]['value']
                    
                    col1, col2, col3 = st.columns(3)
                    if lang == "English":
                        col1.metric("🌡️ Temperature", f"{temp_c} °C", condition)
                        col2.metric("💧 Humidity", f"{humidity}%")
                        col3.metric("💨 Wind Speed", f"{wind_kmph} km/h")
                        st.divider()
                        st.subheader("🚜 Today's Farming Recommendation:")
                        if temp_c > 32:
                            st.warning("⚠️ High Temperature Alert! Irrigate crops in the morning or evening.")
                        elif humidity > 80:
                            st.warning("⚠️ High Humidity Alert! Watch out for fungal diseases and avoid over-watering.")
                        else:
                            st.success("✅ Favorable Weather! Good conditions for regular farming and fertilizer use.")
                    else:
                        col1.metric("🌡️ তাপমাত্রা", f"{temp_c} °C", condition)
                        col2.metric("💧 বাতাসের আর্দ্রতা", f"{humidity}%")
                        col3.metric("💨 বাতাসের গতি", f"{wind_kmph} কিমি/ঘণ্টা")
                        st.divider()
                        st.subheader("🚜 আজকের চাষাবাদের পরামর্শ:")
                        if temp_c > 32:
                            st.warning("⚠️ অতিরিক্ত গরমের সতর্কতা! ফসল শুকিয়ে যাওয়া রোধ করতে সকাল বা বিকেলে সেচ দিন।")
                        elif humidity > 80:
                            st.warning("⚠️ অতিরিক্ত আর্দ্রতার সতর্কতা! ফসলে ছত্রাকজনিত রোগের লক্ষণ খেয়াল রাখুন এবং অতিরিক্ত জল দেবেন না।")
                        else:
                            st.success("✅ অনুকূল আবহাওয়া! নিয়মিত পরিচর্যা ও সার প্রয়োগের জন্য আজকের আবহাওয়া একদম উপযুক্ত।")
                else:
                    st.error("Location not found! / জায়গাটি খুঁজে পাওয়া যায়নি!")
            except Exception:
                st.error("Network error! Please check internet. / ইন্টারনেট সংযোগ পরীক্ষা করুন।")

# --- TAB 2: SMART CROP RECOMMENDER ---
with tab2:
    if lang == "English":
        st.subheader("🌱 Find the Best Crop for Your Soil & Season")
        col_a, col_b = st.columns(2)
        with col_a:
            soil_type = st.selectbox("Select Soil Type:", ["Loamy Soil", "Clay Soil", "Sandy Soil"])
        with col_b:
            season = st.selectbox("Select Current Season:", ["Rabi (Winter)", "Kharif (Monsoon)", "Zaid (Summer)"])
        btn_crop = st.button("Recommend Best Crops")
    else:
        st.subheader("🌱 আপনার মাটি ও ঋতু অনুযায়ী সেরা ফসল খুঁজুন")
        col_a, col_b = st.columns(2)
        with col_a:
            soil_type = st.selectbox("মাটির ধরন বেছে নিন:", ["Loamy Soil (দোআঁশ মাটি)", "Clay Soil (এঁটেল মাটি)", "Sandy Soil (বেলে মাটি)"])
        with col_b:
            season = st.selectbox("বর্তমান ঋতু বেছে নিন:", ["Rabi (রবি / শীতকাল)", "Kharif (খরিফ / বর্ষাকাল)", "Zaid (জায়েদ / গ্রীষ্মকাল)"])
        btn_crop = st.button("সেরা ফসলের পরামর্শ দেখুন")
        
    if btn_crop:
        st.divider()
        if "Loamy" in soil_type and "Rabi" in season:
            if lang == "English":
                st.success("🌾 **Best Crops:** Wheat, Potato, Mustard, Winter Vegetables")
                st.info("💡 **Fertilizer Tip:** Apply balanced NPK (10:26:26) before sowing.")
            else:
                st.success("🌾 **সেরা ফসল:** গম, আলু, সরিষা এবং শীতকালীন শাকসবজি")
                st.info("💡 **সারের পরামর্শ:** বীজ বপনের আগে সুষম NPK (১০:২৬:২৬) সার ব্যবহার করলে ফলন ভালো হয়।")
        elif "Clay" in soil_type and "Kharif" in season:
            if lang == "English":
                st.success("🌾 **Best Crops:** Paddy (Rice), Jute")
                st.info("💡 **Water Tip:** Maintain 2-5 cm standing water during early paddy growth.")
            else:
                st.success("🌾 **সেরা ফসল:** আমন ধান এবং পাট")
                st.info("💡 **সেচের পরামর্শ:** এঁটেল মাটি জল ধরে রাখে, তাই ধানের প্রাথমিক বৃদ্ধির সময় ২-৫ সেমি জল ধরে রাখুন।")
        elif "Sandy" in soil_type and "Zaid" in season:
            if lang == "English":
                st.success("🌾 **Best Crops:** Watermelon, Cucumber, Pumpkin")
                st.info("💡 **Irrigation Tip:** Use drip irrigation as sandy soil drains water quickly.")
            else:
                st.success("🌾 **সেরা ফসল:** তরমুজ, শসা এবং কুমড়ো")
                st.info("💡 **সেচের পরামর্শ:** বেলে মাটিতে জল তাড়াতাড়ি শুকিয়ে যায়, তাই অল্প অল্প করে বারবার সেচ দিন।")
        else:
            if lang == "English":
                st.success("🌾 **Best Crops:** Pulses (Lentils/Moong), Maize, Seasonal Vegetables")
                st.info("💡 **General Tip:** Mix organic compost to boost soil moisture retention.")
            else:
                st.success("🌾 **সেরা ফসল:** ডাল জাতীয় শস্য (মুগ/মসুর), ভুট্টা এবং মৌসুমি সবজি")
                st.info("💡 **সাধারণ পরামর্শ:** মাটির উর্বরতা বাড়াতে পরিমাণমতো জৈব সার বা গোবর সার মিশিয়ে নিন।")

# --- TAB 3: REGIONAL DATA SCIENCE DASHBOARD ---
with tab3:
    if lang == "English":
        st.subheader("📊 West Bengal District-Wise Soil Moisture & Crop Yield Analysis")
    else:
        st.subheader("📊 পশ্চিমবঙ্গের জেলাভিত্তিক মাটির আর্দ্রতা ও ধানের ফলন বিশ্লেষণ")
    
    krishi_data = {
        "District": ["Paschim Bardhaman", "Purba Bardhaman", "Birbhum", "Bankura", "Hooghly"],
        "Avg Soil Moisture (%)": [42, 65, 48, 38, 62],
        "Paddy Yield (Quintal/Hectare)": [28, 36, 30, 25, 35]
    }
    df = pd.DataFrame(krishi_data)
    
    c1, c2 = st.columns(2)
    with c1:
        st.dataframe(df, use_container_width=True)
    with c2:
        st.bar_chart(df.set_index("District")["Paddy Yield (Quintal/Hectare)"])

# --- TAB 4: CROP DISEASE & PEST HELPER ---
with tab4:
    if lang == "English":
        st.subheader("🩺 Identify Crop Diseases & Get Organic/Chemical Solutions")
        col_c, col_d = st.columns(2)
        with col_c:
            crop = st.selectbox("Select Affected Crop:", ["Paddy (ধান)", "Potato (আলু)", "Vegetables (শাকসবজি)"])
        with col_d:
            symptom = st.selectbox("Select Visible Symptom:", [
                "Brown/Diamond Spots on Leaves (পাতায় বাদামি দাগ)",
                "Dark Water-Soaked Patches / Leaf Rot (পাতা পচে যাওয়া বা কালো ছোপ)",
                "Yellowing Leaves & Small Insects / Aphids (পাতা হলুদ হওয়া ও জাব পোকা)"
            ])
        btn_disease = st.button("Diagnose & Show Remedy")
    else:
        st.subheader("🩺 ফসলের লক্ষণ দেখে রোগ শনাক্ত ও প্রতিকার জানুন")
        col_c, col_d = st.columns(2)
        with col_c:
            crop = st.selectbox("আক্রান্ত ফসল নির্বাচন করুন:", ["Paddy (ধান)", "Potato (আলু)", "Vegetables (শাকসবজি)"])
        with col_d:
            symptom = st.selectbox("পাতার লক্ষণ নির্বাচন করুন:", [
                "Brown/Diamond Spots on Leaves (পাতায় বাদামি বা মাকু আকৃতির দাগ)",
                "Dark Water-Soaked Patches / Leaf Rot (পাতা পচে যাওয়া বা কালো ছোপ)",
                "Yellowing Leaves & Small Insects / Aphids (পাতা হলুদ হওয়া ও জাব পোকা)"
            ])
        btn_disease = st.button("রোগ ও প্রতিকার দেখুন")

    if btn_disease:
        st.divider()
        if "Brown/Diamond" in symptom:
            if lang == "English":
                st.error("🦠 **Possible Disease:** Rice Blast / Brown Spot")
                st.success("🌿 **Organic Remedy:** Spray Neem Oil (3 ml/liter water) and avoid excess Urea fertilizer.")
                st.info("🧪 **Chemical Control:** Spray Tricyclazole 75% WP (0.6g/liter) or Carbendazim (1g/liter).")
            else:
                st.error("🦠 **সম্ভাব্য রোগ:** ধানের ব্লাস্ট বা বাদামি দাগ রোগ (Blast / Brown Spot)")
                st.success("🌿 **জৈব প্রতিকার:** প্রতি লিটার জলে ৩ মিলি নিম তেল মিশিয়ে স্প্রে করুন এবং জমিতে অতিরিক্ত ইউরিয়া সার দেওয়া বন্ধ রাখুন।")
                st.info("🧪 **রাসায়নিক প্রতিকার:** স্থানীয় কৃষি দপ্তরের পরামর্শ অনুযায়ী ট্রাইসাইক্লাজল (০.৬ গ্রাম/লিটার) বা কার্বেন্ডাজিম (১ গ্রাম/লিটার) স্প্রে করুন।")
        elif "Dark Water-Soaked" in symptom:
            if lang == "English":
                st.error("🦠 **Possible Disease:** Late Blight of Potato / Fungal Rot")
                st.success("🌿 **Organic Remedy:** Remove infected leaves immediately and ensure proper drainage.")
                st.info("🧪 **Chemical Control:** Spray Mancozeb 75% WP (2g/liter water) during cloudy weather.")
            else:
                st.error("🦠 **সম্ভাব্য রোগ:** আলু বা সবজির নাবি ধসা রোগ (Late Blight)")
                st.success("🌿 **জৈব প্রতিকার:** আক্রান্ত পাতাগুলো তুলে নষ্ট করে ফেলুন এবং জমিতে জল জমতে দেবেন না।")
                st.info("🧪 **রাসায়নিক প্রতিকার:** মেঘলা বা কুয়াশাচ্ছন্ন আবহাওয়ায় প্রতি লিটার জলে ২ গ্রাম ম্যানকোজেব (Mancozeb) মিশিয়ে স্প্রে করুন।")
        else:
            if lang == "English":
                st.error("🐛 **Possible Pest:** Aphids / Whiteflies")
                st.success("🌿 **Organic Remedy:** Install Yellow Sticky Traps and spray Neem-based biopesticide.")
                st.info("🧪 **Chemical Control:** Spray Imidacloprid 17.8% SL (0.5 ml/liter water) in the late afternoon.")
            else:
                st.error("🐛 **সম্ভাব্য আক্রমণ:** জাব পোকা বা সাদা মাছি (Aphids / Whiteflies)")
                st.success("🌿 **জৈব প্রতিকার:** জমিতে হলুদ আঠালো ফাঁদ (Yellow Sticky Trap) লাগান এবং নিম তেল স্প্রে করুন।")
                st.info("🧪 **রাসায়নিক প্রতিকার:** বিকেলের দিকে প্রতি লিটার জলে ০.৫ মিলি ইমিডাক্লোপ্রিড (Imidacloprid) মিশিয়ে স্প্রে করুন।")

# --- TAB 5: FERTILIZER & PROFIT CALCULATOR ---
with tab5:
    if lang == "English":
        st.subheader("🧮 Land-Based Fertilizer & Expected Profit Calculator")
        col_e, col_f = st.columns(2)
        with col_e:
            calc_crop = st.selectbox("Select Crop to Cultivate:", ["Paddy (ধান)", "Potato (আলু)", "Mustard (সরিষা)"])
        with col_f:
            bigha = st.number_input("Enter Land Area (in Bigha / বিঘা):", min_value=1.0, max_value=100.0, value=2.0, step=0.5)
        btn_calc = st.button("Calculate Fertilizer & Profit")
    else:
        st.subheader("🧮 জমির বিঘা অনুযায়ী সারের পরিমাণ ও আনুমানিক লাভের হিসাব")
        col_e, col_f = st.columns(2)
        with col_e:
            calc_crop = st.selectbox("চাষের ফসল নির্বাচন করুন:", ["Paddy (ধান)", "Potato (আলু)", "Mustard (সরিষা)"])
        with col_f:
            bigha = st.number_input("জমির পরিমাণ লিখুন (বিঘা হিসেবে):", min_value=1.0, max_value=100.0, value=2.0, step=0.5)
        btn_calc = st.button("সার ও লাভের হিসাব দেখুন")

    if btn_calc:
        st.divider()
        # Per Bigha (approx 1/3 acre) estimation for West Bengal
        if "Paddy" in calc_crop:
            urea, dap, mop = 18 * bigha, 12 * bigha, 10 * bigha
            cost, revenue = 6500 * bigha, 13500 * bigha
        elif "Potato" in calc_crop:
            urea, dap, mop = 25 * bigha, 35 * bigha, 25 * bigha
            cost, revenue = 18000 * bigha, 32000 * bigha
        else:  # Mustard
            urea, dap, mop = 15 * bigha, 15 * bigha, 10 * bigha
            cost, revenue = 5000 * bigha, 11500 * bigha
            
        net_profit = revenue - cost

        if lang == "English":
            st.write(f"### 📦 Recommended Fertilizer for {bigha} Bigha:")
            f1, f2, f3 = st.columns(3)
            f1.metric("Urea (ইউরিয়া)", f"{urea:.1f} kg")
            f2.metric("DAP (ডিএপি)", f"{dap:.1f} kg")
            f3.metric("MOP / Potash (পটাশ)", f"{mop:.1f} kg")
            
            st.write(f"### 💰 Estimated Financial Summary:")
            m1, m2, m3 = st.columns(3)
            m1.metric("Estimated Cost", f"₹ {cost:,.0f}")
            m2.metric("Expected Revenue", f"₹ {revenue:,.0f}")
            m3.metric("Estimated Net Profit", f"₹ {net_profit:,.0f}", "Profit")
        else:
            st.write(f"### 📦 {bigha} বিঘা জমির জন্য প্রয়োজনীয় সারের পরিমাণ:")
            f1, f2, f3 = st.columns(3)
            f1.metric("ইউরিয়া (Urea)", f"{urea:.1f} কেজি")
            f2.metric("ডিএপি (DAP)", f"{dap:.1f} কেজি")
            f3.metric("পটাশ (MOP)", f"{mop:.1f} কেজি")
            
            st.write(f"### 💰 আনুমানিক আয়-ব্যয়ের হিসাব:")
            m1, m2, m3 = st.columns(3)
            m1.metric("আনুমানিক চাষের খরচ", f"₹ {cost:,.0f}")
            m2.metric("সম্ভাব্য মোট বিক্রি", f"₹ {revenue:,.0f}")
            m3.metric("আনুমানিক নিট লাভ", f"₹ {net_profit:,.0f}", "লাভ")