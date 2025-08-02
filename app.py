import streamlit as st
from pages import recommendation, segmentation, profile, analytics, admin

st.set_page_config(page_title='Shopper Spectrum', layout='wide')
st.title("🛒 Shopper Spectrum")

tabs = st.tabs(["🎯 Recommendation", "🔍 Segmentation", "👤 Profile", "📊 Analytics", "🛠 Admin"])

with tabs[0]: recommendation.show()
with tabs[1]: segmentation.show()
with tabs[2]: profile.show()
with tabs[3]: analytics.show()
with tabs[4]: admin.show()
