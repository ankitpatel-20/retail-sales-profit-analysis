"""Standalone linked Plotly figure. Every filter is precomputed from order lines."""
import plotly.graph_objects as go


def render(data, path):
    ink, muted, blue, teal, red = "#152e47", "#506781", "#3459bd", "#007968", "#bc4635"
    fig = go.Figure()
    views = []
    shapes = []

    def box(x, y, w, h, color):
        shapes.append(dict(type="rect", xref="paper", yref="paper", x0=x, y0=y,
                           x1=x+w, y1=y+h, fillcolor=color, line_width=0, layer="below"))

    for i in range(4):
        box(i*.26-.08, .835, .247, .163, "white")
        box(i*.26-.08, .835, .004, .163, [blue,teal,teal,ink][i])
    box(-.08,.39,1.027,.414,"white")
    box(-.08,-.086,.51,.45,"white")
    box(.447,-.086,.50,.45,"white")
    for year in [None, 2023, 2024]:
        period = data if not year else data[data.date.dt.year.eq(year)]
        for channel in ["All channels","Online","Offline"]:
            x = period if channel == "All channels" else period[period.channel.eq(channel)]
            label = (str(year) if year else "Full period") + "  ·  " + channel
            notes = []

            def note(a, b, text, size=14, color=ink, anchor="left"):
                notes.append(dict(x=a, y=b, text=text, xref="paper", yref="paper", xanchor=anchor,
                                  yanchor="middle", showarrow=False, font=dict(size=size,color=color)))

            note(-.08,1.123,"<b>Retail sales &amp; profit</b>",29)
            note(-.08,1.05, f"AdventureWorks    /    {x.date.min():%d %b %Y} – {x.date.max():%d %b %Y}    /    USD assumed",14,muted)
            sales, profit = x.sales.sum(), x.profit.sum()
            for i, (name, value) in enumerate([
                    ("Net sales",f"${sales:,.0f}"),("Est. gross profit",f"${profit:,.0f}"),
                    ("Gross margin",f"{profit/sales:.2%}"),("Orders",f"{x.order_id.nunique():,}")]):
                note(i*.26-.059,.951,name,15,muted)
                note(i*.26-.059,.886,f"<b>{value}</b>",26)
            note(-.06,.754,"<b>Monthly performance</b>",18)
            note(.91,.754,"<b>● Net sales</b>",14,blue,"right")
            note(.76,.754,"<b>● Est. gross profit</b>",14,teal,"right")
            note(-.06,.314,"<b>Category economics</b>",18)
            note(.47,.314,"<b>Gross margin by territory</b>",18)
            note(-.08,-.135,"Gross profit uses historical standard costs. Last known cost used on "
                 + f"{x.estimated.sum():,} lines. Margin = gross profit ÷ net sales.",13,muted)
            note(-.08,-.18,"Microsoft AdventureWorks sample   /   First and last sample months are partial. Compare 2023 and 2024 for full years.",13,muted)
            visible = not views
            m = x.groupby(x.date.dt.to_period("M"))[["sales","profit"]].sum()
            for k, color in [("sales",blue),("profit",teal)]:
                fig.add_trace(go.Scatter(x=m.index.to_timestamp().tolist(), y=m[k].tolist(),
                    mode="lines+markers", line=dict(color=color,width=3), marker_size=5,visible=visible,
                    hovertemplate="%{x|%b %Y} · "+k+"<br>$%{y:,.0f}<extra></extra>"))
            cat = x.groupby("category")[["sales","profit"]].sum().sort_values("sales",ascending=False)
            for a, name in zip([-.06,.175,.29,.407],["Category","Sales","Profit","Margin"]):
                note(a,.244,name,13,muted,"left" if a<0 else "right")
            for j,(name,row) in enumerate(cat.iterrows()):
                y = .174-j*.068
                note(-.06,y,name)
                note(.175,y,f"${row.sales/1e6:.2f}M",14,ink,"right")
                note(.29,y,f"${row.profit/1e6:.2f}M",14,red if row.profit<0 else ink,"right")
                note(.407,y,f"<b>{row.profit/row.sales:.1%}</b>",14,red if row.profit<0 else teal,"right")
            t = x.groupby("territory")[["sales","profit"]].sum()
            rate = (100*t.profit/t.sales).sort_values()
            fig.add_trace(go.Bar(x=rate.tolist(),y=rate.index.tolist(),orientation="h",
                marker_color=[teal if v>=0 else red for v in rate],visible=visible,
                text=[f"{v:.1f}%" for v in rate],textposition="outside",cliponaxis=False,
                textfont=dict(size=12,color=ink),xaxis="x2",yaxis="y2",
                hovertemplate="%{y} · %{x:.2f}%<extra></extra>"))
            views.append((label,notes))
    buttons = [dict(label=name, method="update", args=[
        dict(visible=[j//3==i for j in range(len(fig.data))]),
        {"annotations":notes,"xaxis.autorange":True,"yaxis.autorange":True,
         "xaxis2.autorange":True,"yaxis2.autorange":True}]) for i,(name,notes) in enumerate(views)]
    fig.update_layout(width=1310,height=875,margin=dict(l=116,r=14,t=101,b=141),
        font=dict(family="Segoe UI, Arial",color=ink,size=13), paper_bgcolor="#eef3f8",
        plot_bgcolor="white", showlegend=False, shapes=shapes, annotations=views[0][1],
        updatemenus=[dict(buttons=buttons,x=.947,y=1.1,xanchor="right",yanchor="middle",
                          bgcolor="white",bordercolor="#c1d2e2",font_size=15)],
        xaxis=dict(domain=[.008,.907],anchor="y",showgrid=False,tickformat="%b %Y",nticks=10),
        yaxis=dict(domain=[.46,.69],tickprefix="$",gridcolor="#dae3eb",zerolinecolor=muted,rangemode="tozero"),
        xaxis2=dict(domain=[.641,.873],anchor="y2",visible=False,rangemode="tozero"),
        yaxis2=dict(domain=[0,.258],anchor="x2",showgrid=False,ticks="outside",tickcolor="rgba(0,0,0,0)",ticklen=43))
    fig.write_html(path, include_plotlyjs=True,config={"displayModeBar":False,"scrollZoom":False},
                   div_id="retail", auto_open=False)

