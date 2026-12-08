import streamlit as st



def style_background_home():

    st.markdown("""
        <style>

                .stApp {
                    background: #F7F3EE !important;
                }

                .stApp div[data-testid="stVerticalBlockBorderWrapper"] {
                    background: linear-gradient(145deg, #ECEAF6, #F5EDE9) !important;
                    border: 1px solid #D9D5E8 !important;
                    border-radius: 2rem !important;
                    box-shadow: 0 12px 32px rgba(32, 43, 75, 0.08) !important;
                }
        </style>  

                """
            ,unsafe_allow_html=True)
    

def style_background_dashboard():

    st.markdown("""
        <style>

                .stApp {
                    background: #F7F3EE !important;
                }

        </style>  

                """
            ,unsafe_allow_html=True)
    

    

def style_base_layout():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

                
         /* Hide Top Bar of streamlit */
                
            #MainMenu, footer, header {
                visibility: hidden;
            }
                
            .block-container {
                padding-top:1.5rem !important;    
            }

            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height:1.1 !important;
                margin-bottom:0rem !important;
                color: #202B4B !important;
            }
                

            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height:0.9 !important;
                margin-bottom:0rem !important;
                color: #4656A8 !important;
            }
                
            h3, h4, p {
                font-family: 'Outfit', sans-serif;    
                color: #38446A;
            }

            [data-testid="stDialog"] [role="dialog"] {
                background: #F5F1F9 !important;
                color: #202B4B !important;
                border: 1px solid #D9D5E8 !important;
            }

            [data-testid="stTextInput"] input,
            [data-testid="stSelectbox"] > div > div,
            [data-testid="stFileUploader"] section,
            [data-testid="stCameraInput"] section,
            [data-testid="stAudioInput"] section {
                background-color: #F4F1FA !important;
                border-color: #D9D5E8 !important;
                color: #202B4B !important;
            }

            [data-testid="stDataFrame"],
            [data-testid="stCode"] {
                border-radius: 1rem;
                border: 1px solid #D9D5E8;
                overflow: hidden;
            }
                

            [data-testid="stButton"] > button,
            [data-testid="stFormSubmitButton"] > button {
                border-radius: 1.5rem !important;
                background-color: #4656A8 !important;
                color: #FFFFFF !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            [data-testid="stButton"] > button[kind="secondary"],
            [data-testid="stFormSubmitButton"] > button[kind="secondary"] {
                border-radius: 1.5rem !important;
                background-color: #F2C3B1 !important;
                color: #472D40 !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            [data-testid="stButton"] > button[kind="tertiary"],
            [data-testid="stFormSubmitButton"] > button[kind="tertiary"] {
                border-radius: 1.5rem !important;
                background-color: #DDDDF2 !important;
                color: #303F80 !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            [data-testid="stButton"] > button p,
            [data-testid="stFormSubmitButton"] > button p {
                color: inherit !important;
            }

            [data-testid="stButton"] > button:hover,
            [data-testid="stFormSubmitButton"] > button:hover {
                transform: translateY(-2px);
                box-shadow: 0 6px 16px rgba(46, 56, 108, 0.18);
            }
        </style>  

                """
            ,unsafe_allow_html=True)
