import plotly.express as px
import pandas as pd

df = pd.DataFrame(response["data"])

# chart options from backend
chart_options = response["charts"]

chart_type = st.selectbox(
    "Choose visualization",
    chart_options
)

# auto detect columns
x_col = df.columns[0]
y_col = df.columns[1]

fig = None

if chart_type == "bar":
    fig = px.bar(df, x=x_col, y=y_col)

elif chart_type == "line":
    fig = px.line(df, x=x_col, y=y_col)

elif chart_type == "pie":
    fig = px.pie(df, names=x_col, values=y_col)

elif chart_type == "area":
    fig = px.area(df, x=x_col, y=y_col)

elif chart_type == "scatter":
    fig = px.scatter(df, x=x_col, y=y_col)

if fig:
    st.plotly_chart(fig, use_container_width=True)