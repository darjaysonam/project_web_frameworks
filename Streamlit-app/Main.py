import streamlit as st 
import pandas as pd 
import plotly.express as px 
import numpy as np 


st.set_page_config(page_title="Dashboard", page_icon=":🌈:", layout="wide")
st.header("SALES DASHBOARD OF KARMA STORE (BHUTAN RETAIL CHAIN)") # <header>
st.markdown("##") # <br>

#Remove default streamlit theme
theme_plotly = None # None or streamlit

#Load data/excel file 
df=pd.read_excel('Actual_sales_data_2024.xlsx', sheet_name='Sheet1')

#Grid system, columns
tab1, tab2, tab3, tab4 = st.tabs(['My Excel Database',"Sales by Percentiles", "Total Daily Sales", "Top 30 Items Sold"])
with tab1:
    with st.expander("Show Workbook"):
        shwdata = st.multiselect('Filter :', df.columns, default=["Store", "Bill date", "Items", "Qty", "Rate", "Sales"])
        #st.dataframe(df_selection,use_container_width=True)
        st.dataframe(df[shwdata],use_container_width=True)

with tab2.caption("Sales By percentiles"):
    c1,c2,c3,c4,c5=st.columns(5)
    with c1:
        st.info('Percentile 25 %', icon="🔸")
        st.metric(label='Nu', value=f"{np.percentile(df['Sales'], 25):.2f}")
    with c2:
        st.info('Percentile 50 %', icon="🔸")
        st.metric(label='Nu', value=f"{np.percentile(df['Sales'], 50):.2f}")
    with c3:
        st.info('Percentile 75 %', icon="🔸")
        st.metric(label='Nu', value=f"{np.percentile(df['Sales'], 75):.2f}")
    with c4:
        st.info('Percentile 100 %', icon="🔸")
        st.metric(label='Nu', value=f"{np.percentile(df['Sales'], 100):.2f}")
    with c5:
        st.info('Percentile 0%', icon="🔸")
        st.metric(label='Nu', value=f"{np.percentile(df['Sales'], 0):.2f}")

with tab3:
    st.subheader("Total Daily Sales")
    daily_sales = df.groupby('Bill date')['Sales'].sum().reset_index()
    daily_sales = daily_sales.sort_values('Sales', ascending=True)  # small to large for horizontal bar

    fig_daily = px.bar(
        daily_sales,
        x='Sales',
        y='Bill date',
        orientation='h',
        title='Daily Total Sales',
        labels={'Sales': 'Total Sales (Nu)', 'Bill date': 'Date'}
    )
    fig_daily.update_layout(yaxis=dict(dtick=1))
    st.plotly_chart(fig_daily, theme=theme_plotly, use_container_width=True)

with tab4:
    st.subheader("Top 30 Items Sold (by Quantity)")
    top_items = df.groupby('Items')['Qty'].sum().reset_index()
    top_items = top_items.sort_values('Qty', ascending=False).head(30)
    top_items = top_items.sort_values('Qty', ascending=True)  # reorder for horizontal bars

    fig_items = px.bar(
        top_items,
        x='Qty',
        y='Items',
        orientation='h',
        title='Top 30 Items Sold',
        labels={'Qty': 'Quantity Sold', 'Items': 'Item Name'}
    )
    st.plotly_chart(fig_items, theme=theme_plotly, use_container_width=True)

def filterData():
    
    column=st.sidebar.selectbox('select a column',['Store','Items','Rate'])
    type_of_column=st.sidebar.radio("What kind of analysis",['Categorical','Numerical'])
    c1,c2=st.columns([2,1])
    with c1:
        if type_of_column=='Categorical':
            dist=pd.DataFrame(df[column].value_counts())
            fig=px.bar(dist, title='Category by count',orientation="v")
            fig.update_layout(legend_title=None, xaxis_title="Observation", yaxis_title="Count")
            st.plotly_chart(fig, theme=theme_plotly, use_container_width=True)

        else:
            st.subheader("Number Summary")
            st.dataframe(df['Sales'].describe(),use_container_width=True)

    with c2: 
        st.subheader("Sales")
        st.metric(label="Nu", value=f"{np.sum(df['Sales'], 0):,.2f}", help="sum", delta=np.average(df['Sales']), delta_color="inverse")
filterData()
        
