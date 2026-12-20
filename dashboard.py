import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
revenue_k = [62,58,71,78,86,98,112,108,96,89,82,142]
assert sum(revenue_k) == 1082
weekdays = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
bookings = [42,48,61,78,96,142,83]
assert sum(bookings) == 550
menus = ["Vegetarian menu","BBQ menu","Seafood menu","Traditional platter"]
menu_bookings = [98,142,156,184]
events = ["Weddings","Corporate","Birthdays","Other"]
event_share = [38,27,18,17]

fig = plt.figure(figsize=(14,8), dpi=200)
fig.patch.set_facecolor("#f7f5f0")
fig.text(0.06,0.975,"Sample Catering Sales Dashboard", fontsize=24, fontweight="bold", ha="left", va="top")
fig.text(0.06,0.905,"Sample data only — not real company figures", fontsize=12, color="#8a5a00",
         bbox=dict(boxstyle="round,pad=0.35", facecolor="#fff3cd", edgecolor="#e6c87a"))

kpis = [("Revenue","€1,082,000"),("Bookings","550"),("Guests","36,150"),("Food cost","31.4%"),("Gross margin","68.6%")]
for i,(label,value) in enumerate(kpis):
    x = 0.06 + i*0.176
    box = FancyBboxPatch((x,0.80),0.16,0.085,boxstyle="round,pad=0.008,rounding_size=0.012",
                         transform=fig.transFigure, facecolor="white", edgecolor="#ddd6c9")
    fig.patches.append(box)
    fig.text(x+0.012,0.862,label,fontsize=10,color="#666666")
    fig.text(x+0.012,0.822,value,fontsize=16,fontweight="bold",color="#173f35")

gs = fig.add_gridspec(2,2,left=0.06,right=0.96,top=0.76,bottom=0.08,hspace=0.45,wspace=0.28)
ax = fig.add_subplot(gs[0,0]); ax.bar(months,revenue_k,color="#1f7a5c"); ax.set_title("Monthly revenue (€000)",loc="left",fontweight="bold"); ax.spines[['top','right']].set_visible(False); ax.grid(axis='y',alpha=0.2)
ax = fig.add_subplot(gs[0,1]); ax.pie(event_share,labels=[f"{e} {s}%" for e,s in zip(events,event_share)],colors=["#1f7a5c","#e9a13b","#4a7fb5","#b5a642"],wedgeprops=dict(width=0.45,edgecolor="white")); ax.set_title("Revenue by event type",loc="left",fontweight="bold")
ax = fig.add_subplot(gs[1,0]); ax.barh(menus,menu_bookings,color="#e9a13b"); ax.set_title("Top menus (bookings)",loc="left",fontweight="bold"); ax.spines[['top','right']].set_visible(False); ax.grid(axis='x',alpha=0.2)
ax = fig.add_subplot(gs[1,1]); ax.bar(weekdays,bookings,color="#4a7fb5"); ax.set_title("Bookings by weekday",loc="left",fontweight="bold"); ax.spines[['top','right']].set_visible(False); ax.grid(axis='y',alpha=0.2)

out = "dashboard.svg"
fig.savefig(out, facecolor=fig.get_facecolor(), bbox_inches="tight", pad_inches=0.25)
print(out)
