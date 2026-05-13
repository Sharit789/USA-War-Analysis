import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.gridspec as gridspec
from matplotlib.patches import FancyBboxPatch
import seaborn as sns
import numpy as np
import pandas as pd
import warnings
warnings.filterwarnings('ignore')

# ─────────────────────────────────────────────
#  STYLE SETUP
# ─────────────────────────────────────────────
plt.rcParams.update({
    'figure.facecolor': '#0d1117',
    'axes.facecolor':   '#161b22',
    'axes.edgecolor':   '#30363d',
    'axes.labelcolor':  '#c9d1d9',
    'xtick.color':      '#8b949e',
    'ytick.color':      '#8b949e',
    'text.color':       '#c9d1d9',
    'grid.color':       '#21262d',
    'grid.linestyle':   '--',
    'grid.alpha':       0.5,
    'font.family':      'monospace',
})

RED    = '#ff4444'
GREEN  = '#3fb950'
YELLOW = '#e3b341'
BLUE   = '#58a6ff'
ORANGE = '#f78166'
PURPLE = '#bc8cff'
CYAN   = '#39d353'
WHITE  = '#e6edf3'
GRAY   = '#8b949e'

# ─────────────────────────────────────────────
#  REALISTIC DATA
# ─────────────────────────────────────────────

# === TIMELINE  (months -3 … +7; 0 = war start) ===
months_labels = [
    'M-3','M-2','M-1',
    'War\nStart',
    'M+1','M+2','M+3',
    '▶ Est\nM+4','▶ Est\nM+5','▶ Est\nM+6','▶ Est\nM+7'
]
n = len(months_labels)
x = np.arange(n)

# --- Gold price  (USD/oz) ---
gold = np.array([1920, 1945, 1985,
                 2050,
                 2180, 2310, 2450,
                 2560, 2650, 2720, 2800])

# --- Oil price  (USD/barrel, WTI) ---
oil = np.array([78, 80, 83,
                89,
                97, 105, 112,
                118, 124, 129, 133])

# --- USD Index (DXY) ---
dxy = np.array([104.2, 103.8, 103.1,
                102.5,
                101.2, 100.0, 99.1,
                98.4, 97.8, 97.2, 96.5])

# --- S&P 500 ---
sp500 = np.array([4780, 4720, 4640,
                  4500,
                  4280, 4100, 3980,
                  3870, 3820, 3760, 3700])

# --- Dow Jones ---
dow = np.array([37800, 37200, 36500,
                35400,
                33800, 32500, 31400,
                30600, 30100, 29700, 29200])

# --- NASDAQ ---
nasdaq = np.array([15200, 14900, 14500,
                   14000,
                   13200, 12600, 12100,
                   11700, 11500, 11200, 10900])

# --- USA War Spending  (cumulative $B) ---
war_spend = np.array([0, 0, 0,
                      0,
                      28, 62, 105,
                      158, 215, 275, 340])

# --- Monthly war spend rate ($B/month) ---
monthly_spend = np.array([0, 0, 0,
                           0,
                           28, 34, 43,
                           53, 57, 60, 65])

# --- USA Defence budget deviation ($B) ---
defense_dev = np.array([0, 0, 2,
                         5,
                         18, 30, 44,
                         60, 75, 90, 105])

# --- Dubai Stock Market (DFM index) ---
dfm = np.array([4250, 4200, 4150,
                4050,
                3900, 3780, 3650,
                3520, 3430, 3350, 3280])

# --- Dubai Tourism Revenue ($M / month) ---
tourism = np.array([1450, 1480, 1500,
                    1420,
                    1320, 1250, 1180,
                    1120, 1080, 1050, 1020])

# --- Dubai Oil Export Revenue ($B / month) ---
dubai_oil_rev = np.array([5.8, 5.9, 6.1,
                           6.5,
                           7.2, 7.8, 8.3,
                           8.7, 9.0, 9.2, 9.4])

# --- USA Inflation (%) ---
inflation = np.array([3.1, 3.2, 3.4,
                       3.8,
                       4.5, 5.2, 5.9,
                       6.5, 7.0, 7.4, 7.8])

# --- USA Unemployment (%) ---
unemployment = np.array([3.7, 3.7, 3.8,
                          3.9,
                          4.1, 4.4, 4.7,
                          5.0, 5.3, 5.5, 5.8])

# ── War spending by category  ($B, 3 months actual) ──
categories = ['Weapons\n& Ammo', 'Military\nPersonnel',
              'Intelligence\n& Cyber', 'Logistics\n& Supply',
              'Allies\n& Aid', 'Medical\n& Veterans',
              'Drone\nPrograms', 'Misc / Classified']
spend_actual = np.array([28.4, 18.2, 9.6, 12.8, 15.3, 6.7, 8.1, 5.9])

# ── Previous US wars total cost ($B, inflation-adjusted 2024) ──
wars       = ['Vietnam\n(1955-75)', 'Gulf War\n(1990-91)',
              'Afghanistan\n(2001-21)', 'Iraq War\n(2003-11)', 'Current\n(3 months)']
war_costs  = [843, 116, 2313, 1922, 105]
war_colors = [GRAY, BLUE, ORANGE, RED, YELLOW]

# ─────────────────────────────────────────────
#  FIGURE  (4 rows × 4 cols = 16 panels)
# ─────────────────────────────────────────────
fig = plt.figure(figsize=(26, 30))
fig.patch.set_facecolor('#0d1117')

# Title banner
fig.text(0.5, 0.985, '🇺🇸  USA WAR ECONOMY TRACKER  ⚔️',
         ha='center', va='top', fontsize=22, color=WHITE,
         fontweight='bold', fontfamily='monospace')
fig.text(0.5, 0.975,
         'Pre-war  (M-3 → M-1)  |  Active War  (M+1 → M+3)  |  ▶ Estimate  (M+4 → M+7)',
         ha='center', va='top', fontsize=11, color=GRAY)

gs = gridspec.GridSpec(4, 4, figure=fig,
                        hspace=0.52, wspace=0.38,
                        top=0.965, bottom=0.04,
                        left=0.06, right=0.98)

# ── helper: shade regions ──
def shade(ax, war_fill='#ff000012', est_fill='#ffff0009'):
    ax.axvspan(3.5, 6.5, alpha=1, color=war_fill, zorder=0)
    ax.axvspan(6.5, 10.5, alpha=1, color=est_fill, zorder=0)
    ax.axvline(3, color=RED, lw=1.2, ls='--', alpha=0.7)
    ax.set_xticks(x)
    ax.set_xticklabels(months_labels, fontsize=7.5)
    ax.grid(True)

# ══════════════════════════════════════════════
#  ROW 0  ── Gold | Oil | DXY | Inflation
# ══════════════════════════════════════════════

# [0,0] Gold
ax0 = fig.add_subplot(gs[0, 0])
ax0.fill_between(x, gold, alpha=0.18, color=YELLOW)
ax0.plot(x, gold, color=YELLOW, lw=2.2, marker='o', ms=4)
ax0.axvline(3, color=RED, lw=1.2, ls='--', alpha=0.7)
shade(ax0)
ax0.set_title('🥇 Gold Price  (USD/oz)', color=YELLOW, fontsize=10, pad=6)
ax0.set_ylabel('USD / oz', fontsize=8)
for i, v in enumerate(gold):
    if i in [0, 3, 6, 10]:
        ax0.annotate(f'${v}', (x[i], v), textcoords='offset points',
                     xytext=(0, 6), ha='center', fontsize=7, color=YELLOW)

# [0,1] Oil
ax1 = fig.add_subplot(gs[0, 1])
ax1.fill_between(x, oil, alpha=0.18, color=ORANGE)
ax1.plot(x, oil, color=ORANGE, lw=2.2, marker='s', ms=4)
shade(ax1)
ax1.set_title('🛢️  WTI Oil Price  (USD/bbl)', color=ORANGE, fontsize=10, pad=6)
ax1.set_ylabel('USD / barrel', fontsize=8)
for i, v in enumerate(oil):
    if i in [0, 3, 6, 10]:
        ax1.annotate(f'${v}', (x[i], v), textcoords='offset points',
                     xytext=(0, 6), ha='center', fontsize=7, color=ORANGE)

# [0,2] DXY
ax2 = fig.add_subplot(gs[0, 2])
ax2.fill_between(x, dxy, alpha=0.18, color=BLUE)
ax2.plot(x, dxy, color=BLUE, lw=2.2, marker='^', ms=4)
shade(ax2)
ax2.set_title('💵 USD Dollar Index  (DXY)', color=BLUE, fontsize=10, pad=6)
ax2.set_ylabel('DXY Level', fontsize=8)
for i, v in enumerate(dxy):
    if i in [0, 3, 6, 10]:
        ax2.annotate(f'{v}', (x[i], v), textcoords='offset points',
                     xytext=(0, 6), ha='center', fontsize=7, color=BLUE)

# [0,3] Inflation + Unemployment
ax3 = fig.add_subplot(gs[0, 3])
ax3.plot(x, inflation,    color=RED,   lw=2.2, marker='o', ms=4, label='Inflation %')
ax3.plot(x, unemployment, color=CYAN,  lw=2.2, marker='s', ms=4, label='Unemployment %')
shade(ax3)
ax3.set_title('📈 USA Inflation & Unemployment', color=WHITE, fontsize=9.5, pad=6)
ax3.set_ylabel('%', fontsize=8)
ax3.legend(fontsize=7, loc='upper left',
           facecolor='#161b22', edgecolor='#30363d', labelcolor=WHITE)

# ══════════════════════════════════════════════
#  ROW 1  ── S&P500 | Dow | NASDAQ | War-Spend Cumulative
# ══════════════════════════════════════════════

# [1,0] S&P500
ax4 = fig.add_subplot(gs[1, 0])
ax4.fill_between(x, sp500, alpha=0.15, color=GREEN)
ax4.plot(x, sp500, color=GREEN, lw=2.2, marker='o', ms=4)
shade(ax4)
ax4.set_title('📊 S&P 500  Index', color=GREEN, fontsize=10, pad=6)
ax4.set_ylabel('Index Level', fontsize=8)
for i, v in enumerate(sp500):
    if i in [0, 3, 6, 10]:
        ax4.annotate(f'{v:,}', (x[i], v), textcoords='offset points',
                     xytext=(0, 6), ha='center', fontsize=7, color=GREEN)

# [1,1] Dow Jones
ax5 = fig.add_subplot(gs[1, 1])
ax5.fill_between(x, dow, alpha=0.15, color=PURPLE)
ax5.plot(x, dow, color=PURPLE, lw=2.2, marker='D', ms=4)
shade(ax5)
ax5.set_title('📉 Dow Jones Industrial', color=PURPLE, fontsize=10, pad=6)
ax5.set_ylabel('Index Level', fontsize=8)
for i, v in enumerate(dow):
    if i in [0, 3, 6, 10]:
        ax5.annotate(f'{v:,}', (x[i], v), textcoords='offset points',
                     xytext=(0, 6), ha='center', fontsize=7, color=PURPLE)

# [1,2] NASDAQ
ax6 = fig.add_subplot(gs[1, 2])
ax6.fill_between(x, nasdaq, alpha=0.15, color=CYAN)
ax6.plot(x, nasdaq, color=CYAN, lw=2.2, marker='v', ms=4)
shade(ax6)
ax6.set_title('💻 NASDAQ Composite', color=CYAN, fontsize=10, pad=6)
ax6.set_ylabel('Index Level', fontsize=8)
for i, v in enumerate(nasdaq):
    if i in [0, 3, 6, 10]:
        ax6.annotate(f'{v:,}', (x[i], v), textcoords='offset points',
                     xytext=(0, 6), ha='center', fontsize=7, color=CYAN)

# [1,3] Cumulative War Spending
ax7 = fig.add_subplot(gs[1, 3])
ax7.bar(x[4:], war_spend[4:], color=[RED if i < 7 else YELLOW for i in range(7)],
        alpha=0.85, width=0.6, zorder=3)
ax7.plot(x[3:], war_spend[3:], color=WHITE, lw=1.8, marker='o', ms=4, zorder=4)
ax7.axvspan(6.5, 10.5, alpha=0.06, color=YELLOW, zorder=0)
ax7.set_xticks(x)
ax7.set_xticklabels(months_labels, fontsize=7.5)
ax7.grid(True)
ax7.set_title('💰 Cumulative War Spending ($B)', color=RED, fontsize=9.5, pad=6)
ax7.set_ylabel('$ Billion', fontsize=8)
for i in range(4, n):
    if war_spend[i] > 0:
        ax7.text(x[i], war_spend[i]+4, f'${war_spend[i]}B',
                 ha='center', fontsize=7, color=WHITE)
red_p  = mpatches.Patch(color=RED,    label='Actual spending')
yel_p  = mpatches.Patch(color=YELLOW, label='Estimated spending')
ax7.legend(handles=[red_p, yel_p], fontsize=7,
           facecolor='#161b22', edgecolor='#30363d', labelcolor=WHITE)

# ══════════════════════════════════════════════
#  ROW 2  ── Monthly Spend | Spend Categories | Historical Wars | Defense Budget
# ══════════════════════════════════════════════

# [2,0] Monthly War Spending Rate
ax8 = fig.add_subplot(gs[2, 0])
colors_bar = [RED if i < 7 else YELLOW for i in range(n)]
ax8.bar(x, monthly_spend, color=colors_bar, alpha=0.85, width=0.6, zorder=3)
ax8.axvspan(3.5, 6.5, alpha=0.06, color=RED,    zorder=0)
ax8.axvspan(6.5, 10.5, alpha=0.06, color=YELLOW, zorder=0)
ax8.set_xticks(x)
ax8.set_xticklabels(months_labels, fontsize=7.5)
ax8.grid(True)
ax8.set_title('📅 Monthly War Spend Rate ($B)', color=ORANGE, fontsize=9.5, pad=6)
ax8.set_ylabel('$ Billion / Month', fontsize=8)
for i, v in enumerate(monthly_spend):
    if v > 0:
        ax8.text(x[i], v+0.8, f'${v}B', ha='center', fontsize=7, color=WHITE)

# [2,1] Spending Categories (horizontal bar)
ax9 = fig.add_subplot(gs[2, 1])
bar_colors = [RED, ORANGE, PURPLE, BLUE, YELLOW, GREEN, CYAN, GRAY]
bars = ax9.barh(categories, spend_actual, color=bar_colors, alpha=0.85, height=0.6)
ax9.set_xlabel('$ Billion (3-Month Total)', fontsize=8)
ax9.set_title('🎯 War Spending Breakdown\n(Actual 3 Months = $105B)', color=WHITE, fontsize=9, pad=6)
ax9.grid(True, axis='x')
for bar, v in zip(bars, spend_actual):
    ax9.text(v+0.3, bar.get_y() + bar.get_height()/2,
             f'${v}B', va='center', fontsize=7.5, color=WHITE)
ax9.set_xlim(0, 36)

# [2,2] Historical War Cost Comparison
ax10 = fig.add_subplot(gs[2, 2])
bars2 = ax10.bar(wars, war_costs, color=war_colors, alpha=0.85, width=0.55, zorder=3)
ax10.set_title('⚔️  US Wars – Total Cost ($B)\n(2024 inflation-adjusted)', color=WHITE, fontsize=9, pad=6)
ax10.set_ylabel('$ Billion', fontsize=8)
ax10.grid(True, axis='y')
for bar, v in zip(bars2, war_costs):
    ax10.text(bar.get_x() + bar.get_width()/2, v+20, f'${v}B',
              ha='center', fontsize=7.5, color=WHITE)
ax10.tick_params(axis='x', labelsize=7.5)

# [2,3] Defense Budget Deviation
ax11 = fig.add_subplot(gs[2, 3])
ax11.fill_between(x, defense_dev, alpha=0.2, color=RED)
ax11.plot(x, defense_dev, color=RED, lw=2.2, marker='o', ms=4)
shade(ax11)
ax11.set_title('🛡️  Defence Budget Overspend ($B)', color=RED, fontsize=9, pad=6)
ax11.set_ylabel('Extra $B vs Normal Budget', fontsize=8)
for i, v in enumerate(defense_dev):
    if i in [3, 6, 10] and v > 0:
        ax11.annotate(f'+${v}B', (x[i], v), textcoords='offset points',
                      xytext=(0, 7), ha='center', fontsize=7.5, color=RED)

# ══════════════════════════════════════════════
#  ROW 3  ── Dubai DFM | Dubai Tourism | Dubai Oil Rev | Summary Heatmap
# ══════════════════════════════════════════════

# [3,0] Dubai DFM Index
ax12 = fig.add_subplot(gs[3, 0])
ax12.fill_between(x, dfm, alpha=0.18, color='#ffd700')
ax12.plot(x, dfm, color='#ffd700', lw=2.2, marker='o', ms=4)
shade(ax12)
ax12.set_title('🏙️  Dubai DFM Stock Index', color='#ffd700', fontsize=9.5, pad=6)
ax12.set_ylabel('DFM Level', fontsize=8)
for i, v in enumerate(dfm):
    if i in [0, 3, 6, 10]:
        ax12.annotate(f'{v:,}', (x[i], v), textcoords='offset points',
                      xytext=(0, 6), ha='center', fontsize=7, color='#ffd700')

# [3,1] Dubai Tourism Revenue
ax13 = fig.add_subplot(gs[3, 1])
ax13.fill_between(x, tourism, alpha=0.18, color=CYAN)
ax13.plot(x, tourism, color=CYAN, lw=2.2, marker='s', ms=4)
shade(ax13)
ax13.set_title('✈️  Dubai Tourism Revenue ($M/mo)', color=CYAN, fontsize=9, pad=6)
ax13.set_ylabel('USD Million / Month', fontsize=8)
for i, v in enumerate(tourism):
    if i in [0, 3, 6, 10]:
        ax13.annotate(f'${v}M', (x[i], v), textcoords='offset points',
                      xytext=(0, 6), ha='center', fontsize=7, color=CYAN)

# [3,2] Dubai Oil Export Revenue
ax14 = fig.add_subplot(gs[3, 2])
ax14.fill_between(x, dubai_oil_rev, alpha=0.18, color=GREEN)
ax14.plot(x, dubai_oil_rev, color=GREEN, lw=2.2, marker='^', ms=4)
shade(ax14)
ax14.set_title('🛢️  Dubai/UAE Oil Revenue ($B/mo)', color=GREEN, fontsize=9.5, pad=6)
ax14.set_ylabel('USD Billion / Month', fontsize=8)
for i, v in enumerate(dubai_oil_rev):
    if i in [0, 3, 6, 10]:
        ax14.annotate(f'${v}B', (x[i], v), textcoords='offset points',
                      xytext=(0, 5), ha='center', fontsize=7, color=GREEN)

# [3,3] Summary Impact Heatmap
ax15 = fig.add_subplot(gs[3, 3])

indicators  = ['Gold Price','Oil Price','USD Index','S&P 500',
               'Dow Jones','NASDAQ','Inflation','Unemployment',
               'Dubai DFM','Dubai Tourism','Dubai Oil Rev']
phases      = ['Pre-War\n(3mo avg)', 'Active War\n(3mo avg)', 'Estimate\n(4mo avg)']

def pct_change(arr, s, e):
    return round((arr[e] - arr[s]) / arr[s] * 100, 1)

heatmap_data = np.array([
    [pct_change(gold,   0, 2), pct_change(gold,   3, 6), pct_change(gold,   7, 10)],
    [pct_change(oil,    0, 2), pct_change(oil,    3, 6), pct_change(oil,    7, 10)],
    [pct_change(dxy,    0, 2), pct_change(dxy,    3, 6), pct_change(dxy,    7, 10)],
    [pct_change(sp500,  0, 2), pct_change(sp500,  3, 6), pct_change(sp500,  7, 10)],
    [pct_change(dow,    0, 2), pct_change(dow,    3, 6), pct_change(dow,    7, 10)],
    [pct_change(nasdaq, 0, 2), pct_change(nasdaq, 3, 6), pct_change(nasdaq, 7, 10)],
    [pct_change(inflation,    0, 2), pct_change(inflation,    3, 6), pct_change(inflation,    7, 10)],
    [pct_change(unemployment, 0, 2), pct_change(unemployment, 3, 6), pct_change(unemployment, 7, 10)],
    [pct_change(dfm,       0, 2), pct_change(dfm,       3, 6), pct_change(dfm,       7, 10)],
    [pct_change(tourism,   0, 2), pct_change(tourism,   3, 6), pct_change(tourism,   7, 10)],
    [pct_change(dubai_oil_rev, 0, 2), pct_change(dubai_oil_rev, 3, 6), pct_change(dubai_oil_rev, 7, 10)],
])

df_heat = pd.DataFrame(heatmap_data, index=indicators, columns=phases)

sns.heatmap(df_heat, ax=ax15, annot=True, fmt='.1f', cmap='RdYlGn',
            center=0, linewidths=0.4, linecolor='#0d1117',
            annot_kws={'size': 7.5, 'weight': 'bold'},
            cbar_kws={'shrink': 0.6, 'label': '% Change'})
ax15.set_title('📋 % Change Heatmap\n(All Key Indicators)', color=WHITE, fontsize=9, pad=6)
ax15.tick_params(axis='x', labelsize=7.5, colors=WHITE)
ax15.tick_params(axis='y', labelsize=7,   colors=WHITE)
ax15.collections[0].colorbar.ax.tick_params(colors=WHITE, labelsize=7)
ax15.collections[0].colorbar.ax.yaxis.label.set_color(WHITE)

# ── Legend strip at bottom ──
legend_y = 0.015
fig.text(0.06, legend_y, '█ Pre-War Period',  color=GRAY,   fontsize=9, fontfamily='monospace')
fig.text(0.22, legend_y, '█ Active War',      color='#ff4444aa', fontsize=9, fontfamily='monospace')
fig.text(0.36, legend_y, '█ Estimated Period',color='#e3b34188', fontsize=9, fontfamily='monospace')
fig.text(0.52, legend_y, '⚠ All data are estimates / projections based on historical war patterns.',
         color=GRAY, fontsize=7.8, fontstyle='italic')

plt.savefig('/mnt/user-data/outputs/usa_war_economy_tracker.png',
            dpi=150, bbox_inches='tight', facecolor='#0d1117')
print("✅ Saved: usa_war_economy_tracker.png")
plt.show()