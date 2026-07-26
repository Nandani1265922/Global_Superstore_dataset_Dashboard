import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Global title",layout="wide")
st.title(" 🏬 Global Superstore Dashboard")
df=pd.read_csv("cleaned_superstore.csv")

ts=df['sales'].sum()
tp=df['profit'].sum()
total_orders = df['order_id'].nunique()

total_quantity = df['quantity'].sum()
top_category=df.groupby("category")['quantity'].sum().idxmax()
# top_qualtity=df.groupby("category")['quantity'].sum().max()

c1,c2,c3 ,c4,c5=st.columns(5)
with c1:
    st.metric("Total Sales",f"${ts:,.2f}")
with c2:
    st.metric("Total Profit",f"${ tp: .2f}")

with c3:
    st.metric("Total Orders", total_orders)

with c4:
    st.metric("Total Quantity", total_quantity)

with c5:
    st.metric(" top Selling Category",top_category)

c1,c2,c3=st.columns(3)

fig1=px.bar(
        df,
        x="category",
        y="sales",
        title="category wise sales",
        
    )
fig1.update_layout(height=300,width=400)
# fig1.update_traces(marker_color="")

fig2=px.bar(
        df,
        x="region",
        y="sales",
        title="Region wise sales",
        
    )
fig2.update_layout(height=300,width=400)
# fig2.update_traces(marker_color="sky-blue")



segment_sales = df.groupby('segment')['sales'].sum().reset_index()

fig3 = px.pie(
    segment_sales,
    names='segment',
    values='sales',
    title='Sales by Segment',

)
fig3.update_layout(height=300,width=400)



with c1:
    st.plotly_chart(fig1)
with c2:
    st.plotly_chart(fig2)
with c3:
    st.plotly_chart(fig3)


c4,c5,c6=st.columns(3)
fig4=px.scatter(
    df,
    x="sales",
    y="profit",
    title="Sales vs Profit"
)
fig4.update_layout(width=400,height=300)


fig5=px.histogram(
    df,
    x="sales",
    title="sales distribution"
)
fig5.update_layout(width=400,height=300)

numeric_df=df.select_dtypes(include="number")
corr_matrix=numeric_df.corr()
fig6=px.imshow(
    corr_matrix,
    text_auto=' .2f',
    color_continuous_scale="RdBu",
    aspect="auto"
)
fig6.update_layout(height=300,width=400)
with c4:
    st.plotly_chart(fig4)

with c5:
    st.plotly_chart(fig5)
with c6:
    st.plotly_chart(fig6)




