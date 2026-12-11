import streamlit as st
import plotly.express as px
import pandas as pd
from analytics import load_data,summary
st.set_page_config(page_title='European Banking | Churn Intelligence',page_icon='🏦',layout='wide')
@st.cache_data
def cached_data():
    return load_data()
base,threshold=cached_data()
st.markdown("""<style>.block-container{padding-top:2rem} [data-testid=stMetric]{background:white;border:1px solid #DCE4EC;border-radius:12px;padding:16px;border-top:3px solid #087F8C;} </style>""",unsafe_allow_html=True)
st.title('European Banking | Churn Intelligence')
st.caption('Customer segmentation and retention analytics • Unified Mentor internship')
st.sidebar.header('Explore customer segments')
def reset_filters():
    for col in ['Geography', 'Gender', 'Age group',
                'Tenure group', 'Balance segment',
                'Credit band', 'Activity']:
        st.session_state["filter_" + col] = (
            base[col].dropna().unique().tolist()
        )

st.sidebar.button('Reset filters', on_click=reset_filters)
d=base.copy()
for col in ['Geography','Gender','Age group','Tenure group','Balance segment','Credit band','Activity']:
    opts=base[col].dropna().unique().tolist()
    key = "filter_" + col
    if key not in st.session_state:
        st.session_state[key] = opts
    selected = st.sidebar.multiselect(col, opts, key=key)
    d=d[d[col].isin(selected)]
if d.empty:
    st.warning('No customers match these filters. Adjust the sidebar selections.'); st.stop()
rate=d.Exited.mean()*100
high=d[d['Balance segment']=='High balance']
a,b,c,r,e=st.columns(5)
a.metric('Customers',f'{len(d):,}'); b.metric('Churned',f'{d.Exited.sum():,}'); c.metric('Churn rate',f'{rate:.2f}%'); r.metric('Retention',f'{100-rate:.2f}%'); e.metric('High-value churn rate',f'{high.Exited.mean()*100:.2f}%' if len(high) else 'N/A')
active=d.groupby('Activity').Exited.mean()*100
st.caption('Engagement drop indicator (inactive minus active churn): '+(f'{active["Inactive"]-active["Active"]:.2f} percentage points' if len(active)==2 else 'N/A'))

def table(s):
    st.dataframe(s.round(2),hide_index=True,use_container_width=True)

def bar(s,col,key=None):
    fig=px.bar(s,x=col,y='Churn rate (%)',text='Churn rate (%)',hover_data=['Customers','Churned'],color_discrete_sequence=['#087F8C'])
    fig.update_traces(texttemplate='%{text:.2f}%',textposition='outside',cliponaxis=False)
    fig.update_layout(height=310,margin=dict(l=10,r=10,t=25,b=10),yaxis_range=[0,max(10,s['Churn rate (%)'].max()*1.2)])
    st.plotly_chart(fig,use_container_width=True,key=key or f"chart_{col}")

def chart(col):
    st.subheader('Churn by '+col.lower())
    s=summary(d,col)
    bar(s,col)
    table(s)
    top=s.loc[s['Churn rate (%)'].idxmax()]
    st.caption(f"Highest observed rate: {top[col]} ({top['Churn rate (%)']:.2f}%, {top['Customers']:,} customers). Consider segment size before prioritizing.")

tabs=st.tabs(['Overview','Geography & demographics','Segmentation & engagement','High-value explorer','Methodology'])
with tabs[0]:
    counts=d.Exited.map({0:'Retained',1:'Churned'}).value_counts().rename_axis('Status').reset_index(name='Customers')
    left,right=st.columns(2)
    with left:
        st.subheader('Customer retention')
        fig=px.pie(counts,names='Status',values='Customers',hole=.62,color='Status',color_discrete_map={'Retained':'#087F8C','Churned':'#D97757'})
        fig.add_annotation(text=f'{rate:.2f}%<br>Churn',x=.5,y=.5,showarrow=False)
        fig.update_layout(height=310,margin=dict(t=10,b=10,l=10,r=10))
        st.plotly_chart(fig,use_container_width=True)
    with right:
        st.subheader('Churn by country')
        bar(summary(d,'Geography'),'Geography',key="overview_geography")
    st.subheader('Business insights')
    g=summary(d,'Geography'); top=g.loc[g['Churn rate (%)'].idxmax()]
    st.write(f"{top.Geography} has the highest observed geographic churn rate in this selection ({top['Churn rate (%)']:.2f}%). Investigate service and engagement patterns before targeting interventions.")
    if len(active)==2: st.write(f"Inactive minus active churn is {active['Inactive']-active['Active']:.2f} percentage points. Test engagement campaigns and measure retention outcomes.")
    st.subheader('Churned versus retained profiles')
    st.dataframe(d.groupby('Exited')[['Age','Balance','EstimatedSalary','CreditScore','Tenure','NumOfProducts']].mean().rename(index={0:'Retained',1:'Churned'}))
with tabs[1]:
    chart('Geography'); geo=summary(d,'Geography'); geo['Geographic risk index']=geo['Churn rate (%)']/(base.Exited.mean()*100); table(geo)
    chart('Gender'); chart('Age group')
    cross=d.pivot_table(index='Geography',columns='Age group',values='Exited',aggfunc='mean',observed=True)*100
    st.plotly_chart(px.imshow(cross,text_auto='.1f',aspect='auto',labels={'color':'Churn %'}),use_container_width=True)
with tabs[2]:
    for col in ['Tenure group','Credit band','Balance segment','Activity','NumOfProducts','HasCrCard']: chart(col)
with tabs[3]:
    st.write(f'High balance threshold: {threshold:,.2f} (median positive balance in full dataset).')
    st.metric('Balance associated with high-value churners',f'{high.loc[high.Exited==1,"Balance"].sum():,.2f}')
    st.caption('Account balance is a financial exposure proxy, not measured revenue loss.')
    if not high.empty: table(summary(high,'Geography'))
    st.subheader('Salary and balance: aggregated churn patterns')
    bands=pd.cut(d.EstimatedSalary,[-float('inf'),50000,100000,150000,float('inf')],labels=['≤50k','50–100k','100–150k','150k+'])
    grouped=d.assign(Salary_band=bands).groupby(['Salary_band','Balance segment'],observed=True).Exited.agg(Customers='size',Rate='mean').reset_index()
    grouped['Rate']*=100
    grouped=grouped[grouped.Customers>=10]
    if not grouped.empty:
        fig=px.bar(grouped,x='Salary_band',y='Rate',color='Balance segment',barmode='group',hover_data=['Customers'],labels={'Rate':'Churn rate (%)','Salary_band':'Estimated salary band'},color_discrete_sequence=['#087F8C','#D97757','#527DA8'])
        st.plotly_chart(fig,use_container_width=True)
    st.caption('Groups below 10 customers omitted from this chart. No individual financial records shown.')
with tabs[4]:
    st.markdown('''**Definitions**\n\n- Churn rate: exited customers / customers.\n- High-value churn ratio: exited high-balance customers / high-balance customers.\n- Geographic risk index: regional churn rate / full dataset churn rate.\n- Engagement drop: inactive minus active churn rate (percentage points).\n- Credit bands: below 580, 580–669, 670+. Tenure: 0–2, 3–5, 6+ years.\n- These thresholds and index definitions are analytical choices, not official banking standards.\n- Findings are descriptive, not causal. No actual revenue or customer lifetime value is supplied.\n- Prioritize investigation of high-churn segments with substantial customer counts; test retention interventions before scaling.''')
    st.download_button('Download geographic summary',summary(d,'Geography').to_csv(index=False),'geographic_summary.csv','text/csv')
