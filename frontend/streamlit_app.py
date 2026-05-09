import streamlit as st
import requests
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Job Analytics Chat", layout="wide")

st.title("🤖 Job Analytics ChatGPT")

backend_url = st.sidebar.text_input(
    "Backend URL",
    "http://localhost:8000"
)

# =========================
# SESSION STATE
# =========================
if "messages" not in st.session_state:
    st.session_state.messages = []

if "selected_suggestion" not in st.session_state:
    st.session_state.selected_suggestion = None
if "suggestions" not in st.session_state:
    st.session_state.suggestions = None

# =========================
# FUNCTION → DRAW CHART
# =========================
def draw_chart(df, chart_type, key_suffix=""):

    if df.shape[1] < 2:
        st.warning("Need at least 2 columns for chart")
        return

    st.subheader("⚙️ Chart Preferences")

    x_col = st.selectbox("X Axis", df.columns, key=f"x_{key_suffix}")

    y_col = st.selectbox(
        "Y Axis",
        df.columns,
        index=1 if len(df.columns) > 1 else 0,
        key=f"y_{key_suffix}"
    )

    max_rows = max(1, min(100, len(df)))

    if max_rows == 1:
        top_n = 1
    else:
        top_n = st.slider(
        "Top N rows",
        1,
        max_rows,
        min(20, max_rows),
        key=f"top_{key_suffix}")

    sort_order = st.radio(
        "Sort Order",
        ["Descending", "Ascending"],
        key=f"sort_{key_suffix}"
    )

    show_labels = st.checkbox(
        "Show Labels",
        True,
        key=f"labels_{key_suffix}"
    )

    dff = df[[x_col, y_col]].copy()

    dff = dff.sort_values(
        y_col,
        ascending=(sort_order == "Ascending")
    ).head(top_n)

    if "id" in x_col.lower():
        dff[x_col] = dff[x_col].astype(str)

    is_datetime = False
    try:
        dff[x_col] = pd.to_datetime(dff[x_col])
        is_datetime = True
    except:
        pass

    if chart_type == "bar":
        fig = px.bar(dff, x=x_col, y=y_col, color=x_col,
                     text=y_col if show_labels else None)

    elif chart_type == "line":

        if not is_datetime:
            st.info("Line chart works best with time-based X axis")

        fig = px.line(dff, x=x_col, y=y_col,
                      color=x_col, markers=True)

    elif chart_type == "pie":
        fig = px.pie(dff, names=x_col, values=y_col)

    elif chart_type == "scatter":
        fig = px.scatter(dff, x=x_col, y=y_col,
                         color=x_col, size=y_col)
    else:
        return

    fig.update_layout(
        template="plotly_dark",
        legend_title_text=x_col,
        xaxis_title=x_col,
        yaxis_title=y_col
    )

    st.plotly_chart(fig, use_container_width=True)


# =========================
# SHOW HISTORY
# =========================
for i, msg in enumerate(st.session_state.messages):

    with st.chat_message(msg["role"]):

        st.write(msg["content"])

        if "sql" in msg:
            st.write(f"**Matched Question:** {msg['qid']}")
            st.code(msg["sql"], language="sql")

        if "df" in msg:

            df = msg["df"]
            st.dataframe(df, use_container_width=True)

            chart_choice = st.selectbox(
                "Choose visualization",
                msg["charts"],
                key=f"chart_{i}"
            )

            draw_chart(df.copy(), chart_choice,
                       key_suffix=f"hist_{i}")


# =========================
# HANDLE SELECTED SUGGESTION
# =========================
if st.session_state.selected_suggestion:

    selected_q = st.session_state.selected_suggestion
    st.session_state.selected_suggestion = None

    st.session_state.messages.append({
        "role": "user",
        "content": selected_q
    })

    with st.chat_message("user"):
        st.write(selected_q)

    with st.chat_message("assistant"):

        try:
            resp = requests.post(
                f"{backend_url}/ask",
                params={"q": selected_q},
                timeout=60
            )

            resp.raise_for_status()
            data = resp.json()

            # ---------- suggestions ----------
            if data["status"] == "suggestions":

                st.warning("Did you mean:")

                for s in data["suggestions"]:
                    if st.button(s, key=f"auto_suggest_{s}"):

                        st.session_state.selected_suggestion = s
                        st.rerun()

                st.stop()

            # ---------- success ----------
            if data["status"] == "success":

                df = pd.DataFrame(data["data"])

                st.write(f"**Matched Question:** {data['question_id']}")
                st.code(data["sql"], language="sql")
                st.dataframe(df, use_container_width=True)

                chart_choice = st.selectbox(
                    "Choose visualization",
                    data["charts"],
                    key=f"auto_chart_{len(st.session_state.messages)}"
                )

                draw_chart(
                    df.copy(),
                    chart_choice,
                    key_suffix=f"auto_{len(st.session_state.messages)}"
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": f"Executed {data['question_id']}",
                    "df": df,
                    "sql": data["sql"],
                    "qid": data["question_id"],
                    "charts": data["charts"]
                })

            

        except Exception as e:
            st.error(str(e))

if st.session_state.suggestions:
    
    with st.chat_message("assistant"):
        st.warning("Did you mean:")

        for s in st.session_state.suggestions:
            if st.button(s, key=f"suggest_{s}"):

                st.session_state.selected_suggestion = s
                st.session_state.suggestions = None
                st.rerun()
# =========================
# NEW INPUT
# =========================
if prompt := st.chat_input("Ask about jobs data..."):

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):

        try:
            resp = requests.post(
                f"{backend_url}/ask",
                params={"q": prompt},
                timeout=60
            )

            resp.raise_for_status()
            data = resp.json()

            # ---------- suggestions ----------
            if data["status"] == "suggestions":

                # st.warning("Did you mean:")

                # for s in data["suggestions"]:
                #     if st.button(s, key=f"suggest_{s}"):

                #         st.session_state.selected_suggestion = s
                st.session_state.suggestions = data["suggestions"]
                
                st.rerun()

                st.stop()

            # ---------- success ----------
            if data["status"] == "success":

                df = pd.DataFrame(data["data"])

                st.write(f"**Matched Question:** {data['question_id']}")
                st.code(data["sql"], language="sql")

                st.dataframe(df, use_container_width=True)

                chart_choice = st.selectbox(
                    "Choose visualization",
                    data["charts"],
                    key=f"new_chart_{len(st.session_state.messages)}"
                )

                draw_chart(
                    df.copy(),
                    chart_choice,
                    key_suffix=f"new_{len(st.session_state.messages)}"
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": f"Executed {data['question_id']}",
                    "df": df,
                    "sql": data["sql"],
                    "qid": data["question_id"],
                    "charts": data["charts"]
                })

        except Exception as e:
            st.error(str(e))