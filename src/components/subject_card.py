import streamlit as st
def subject_card(name, code, section, stats=None, footer_callback=None):
    html = f"""
        <div style="background:#ECEAF6; border: 1px solid #D9D5E8; border-left: 8px solid #4656A8; padding:25px; border-radius: 20px; margin-bottom:20px; box-shadow: 0 8px 24px rgba(32,43,75,0.08);">
        <h3 style="margin:0; color: #202B4B; font-size: 1.5rem ">{name}</h3>
        <p style="color:#38446A; margin:10px 0;">Code : <span style="background:#D7DAF4; color:#303F80; padding:2px 8px; border-radius:5px;">{code} </span> | Section : {section}</p>
        
        """
    
    if stats:
        html+= """
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
        """
        for icon, label, value in stats:
            html+= f'<div style="background: #F5D9CE; color:#472D40; padding:5px 12px; border-radius:12px; font-size:0.9rem">{icon} <b>{value}</b> {label} </div>'
        
        html+= "</div>"

    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()
