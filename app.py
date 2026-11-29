import streamlit as st
import pandas as pd
from pathlib import Path
root=Path(__file__).parent/"data"
d=pd.read_csv(root/"development.csv")
m=pd.read_csv(root/"matches.csv")
st.set_page_config(page_title="Tennis Performance Hub",layout="wide")
st.title("Tennis Performance Hub")
st.caption("Synthetic data only")
program=st.sidebar.selectbox("Program",["All"]+sorted(d.program.unique()))
pool=d if program=="All" else d[d.program==program]
p=st.sidebar.selectbox("Player",sorted(pool.player_id.unique()))
h=pool[pool.player_id==p].sort_values("month")
g=m[m.player_id==p]
domains=["technical","tactical","physical","mental"]
for col,k in zip(st.columns(4),domains):
    col.metric(k.title(),int(h[k].iloc[-1]),int(h[k].iloc[-1]-h[k].iloc[0]))
st.line_chart(h.set_index("month")[domains])
s=g.sum(numeric_only=True)
st.metric("First serve in",f"{100*s.first_serves_in/s.service_points:.1f}%")
st.metric("Return points won",f"{100*s.return_won/s.return_points:.1f}%")
st.bar_chart(g.set_index("match_id")[["winners","unforced_errors"]])
st.dataframe(pool.sort_values("month").groupby("player_id").tail(1))
st.download_button("Export assessments",h.to_csv(index=False),"development.csv")
st.download_button("Export matches",g.to_csv(index=False),"matches.csv")
