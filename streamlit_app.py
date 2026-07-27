import streamlit as st
import requests


# =========================
# Page Config
# =========================

st.set_page_config(
    page_title="MedAI Assistant",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)



# =========================
# CSS
# =========================

def load_css():

    st.markdown(
        """
<style>


@import url(
'https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap'
);


*{
    font-family:'Inter',sans-serif;
}


/* =========================
   Global Dark Background
========================= */


.stApp{


background:

radial-gradient(
circle at 20% 10%,
rgba(34,211,238,.12),
transparent 40%
),


radial-gradient(
circle at 80% 0%,
rgba(139,92,246,.10),
transparent 35%
),


linear-gradient(
135deg,
#020617,
#0b1120,
#111827
);


color:#e2e8f0;

}




[data-testid="stAppViewContainer"]{

background:#020617 !important;

}




.block-container{

padding-top:2rem;

max-width:1100px;

}




/* =========================
   Sidebar
========================= */


section[data-testid="stSidebar"]{


background:

linear-gradient(
180deg,
#020617,
#0b1120
)!important;


}



section[data-testid="stSidebar"] *{


color:#cbd5e1 !important;


}




.sidebar-logo{


text-align:center;

font-size:75px;


}




.sidebar-title{


text-align:center;

color:#22d3ee !important;

font-size:35px;

font-weight:900;


}



.sidebar-subtitle{


text-align:center;

color:#94a3b8 !important;


}




/* =========================
 Cards
========================= */


.side-card{


background:#111827;


padding:18px;


border-radius:18px;


margin-bottom:15px;


border-left:

5px solid #22d3ee;


box-shadow:

0 8px 25px rgba(0,0,0,.5);


color:#cbd5e1;


}



.side-card h4{


color:#22d3ee !important;


font-weight:800;


}





/* =========================
 Header
========================= */


.logo{


text-align:center;

font-size:80px;


}




.main-title{


text-align:center;


background:

linear-gradient(
90deg,
#22d3ee,
#a78bfa
);


-webkit-background-clip:text;

-webkit-text-fill-color:transparent;


font-size:55px;

font-weight:900;


}




.subtitle{


text-align:center;

color:#94a3b8;


font-size:20px;


margin-bottom:40px;


}



/* =========================
 Chat
========================= */


.user-msg{


background:

linear-gradient(
135deg,
#0891b2,
#155e75
);


color:white;


padding:16px 20px;


border-radius:

20px 20px 5px 20px;


margin:15px 0;


margin-left:100px;


font-size:17px;


box-shadow:

0 6px 20px rgba(8,145,178,.25);


}





.ai-msg{


background:#111827;


color:#e2e8f0;


padding:20px;


border-radius:

20px 20px 20px 5px;


margin:15px 0;


margin-right:100px;


border-left:

5px solid #22d3ee;


box-shadow:

0 8px 25px rgba(0,0,0,.5);


font-size:17px;


line-height:1.7;


}



/* =========================
 Buttons
========================= */


.stButton button{


width:100%;


background:

linear-gradient(
135deg,
#0891b2,
#0e7490
);


color:white;


border:none;


border-radius:15px;


padding:12px;


font-weight:700;


}



.stButton button:hover{


background:#22d3ee;


color:#020617;


}




/* =========================
 Chat Input
========================= */


.stChatInput{


background:#111827 !important;


}




.stChatInput input{


background:#111827 !important;


color:white !important;


border:

1px solid #334155 !important;


border-radius:15px !important;


}




/* =========================
 Divider
========================= */


hr{


border-color:#334155 !important;


}



/* =========================
 Hide Streamlit
========================= */


#MainMenu,
footer,
header{


visibility:hidden;


}




</style>
        """,
        unsafe_allow_html=True
    )



load_css()



# =========================
# Sidebar
# =========================

with st.sidebar:


    st.markdown(
        """

<div class="sidebar-logo">
🩺
</div>


<h1 class="sidebar-title">
MedAI
</h1>


<p class="sidebar-subtitle">
AI Medical Assistant
</p>

        """,
        unsafe_allow_html=True
    )



    st.divider()



    st.markdown(
        """

<div class="side-card">

<h4>🟢 System Status</h4>

<p>
🟢 API Connected
</p>

<p>
FastAPI + RAG Pipeline
</p>

</div>

        """,
        unsafe_allow_html=True
    )




    st.markdown(
        """

<div class="side-card">

<h4>📚 Knowledge Base</h4>

<p>
📄 Documents: 5
</p>

<p>
🧩 Vector Chunks: 321
</p>

<p>
📑 Pages: 102
</p>


</div>

        """,
        unsafe_allow_html=True
    )




    st.markdown(
        """

<div class="side-card">

<h4>🤖 AI Stack</h4>

<p>
🔗 LangChain
</p>

<p>
🗂 FAISS Vector DB
</p>

<p>
🧬 HuggingFace Embeddings
</p>

<p>
✨ Gemini LLM
</p>


</div>

        """,
        unsafe_allow_html=True
    )



    if st.button("🗑️ Clear Conversation"):

        st.session_state.messages=[]

        st.rerun()



# =========================
# Header
# =========================


st.markdown(
"""

<div class="logo">
🩺
</div>


<h1 class="main-title">
MedAI Medical Assistant
</h1>


<p class="subtitle">
AI-powered medical question answering using RAG technology
</p>


""",
unsafe_allow_html=True
)



# =========================
# Memory
# =========================


if "messages" not in st.session_state:

    st.session_state.messages=[]




# =========================
# Display Chat
# =========================


for message in st.session_state.messages:


    if message["role"]=="user":


        st.markdown(
        f"""

<div class="user-msg">

👤 {message["content"]}

</div>

        """,
        unsafe_allow_html=True
        )


    else:


        st.markdown(
        f"""

<div class="ai-msg">

🩺 <b>MedAI</b>

<br><br>

{message["content"]}

</div>

        """,
        unsafe_allow_html=True
        )





# =========================
# Input
# =========================

question = st.chat_input("Ask a medical question...")

if question:

    # Add user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.spinner("🩺 MedAI is thinking..."):

        try:

            response = requests.post(
                "http://127.0.0.1:8000/ask",
                json={
                    "question": question
                },
                timeout=120
            )

            if response.status_code == 200:

                data = response.json()
                answer = data.get("answer", "No answer returned.")

            else:

                answer = f"API Error ({response.status_code}): {response.text}"

        except Exception as e:

            answer = f"Connection Error: {e}"

    # Add assistant message
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    # Refresh page to display the new messages
    st.rerun()
# =========================
# Medical Notice
# =========================

st.markdown(
"""
<div style="
background:#111827;
border:1px solid #334155;
border-left:5px solid #22d3ee;
padding:20px;
border-radius:18px;
margin-top:35px;
margin-bottom:15px;
box-shadow:0 8px 25px rgba(0,0,0,.4);
">

<h3 style="
color:#22d3ee;
margin-top:0;
margin-bottom:12px;
">
⚕️ Medical Notice
</h3>


<p style="
color:#e2e8f0;
font-size:16px;
line-height:1.8;
margin-bottom:10px;
">

MedAI helps you understand medical topics
using AI-powered knowledge retrieval.

</p>


<p style="
color:#94a3b8;
font-size:15px;
line-height:1.8;
margin-bottom:0;
">

Always seek advice from a qualified healthcare professional
for personal medical decisions.

</p>


</div>
""",
unsafe_allow_html=True
)