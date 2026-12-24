import io
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

csv_data = """年月,求人数(件),求職者数(人),求人倍率(倍)
2021/09,18000,9500,1.90
2021/10,26000,12000,2.15
2021/11,32000,13000,2.45
2021/12,39500,15800,2.50
2022/01,19500,12000,1.65
2022/02,19500,14500,1.35
2022/03,31500,17500,1.80
2022/04,27500,15200,1.80
2022/05,21500,14800,1.45
2022/06,21500,13800,1.55
2022/07,32000,14800,2.15
2022/08,31800,18500,1.72
2022/09,30200,17200,1.75
2022/10,32800,16200,2.02
2022/11,40500,16200,2.50
2022/12,43000,18500,2.32
2023/01,24000,16000,1.50
2023/02,16500,16500,1.00
2023/03,24000,16000,1.50
2023/04,22800,13500,1.69
2023/05,21000,14000,1.50
2023/06,21500,13000,1.65
2023/07,29800,16200,1.84
2023/08,26200,17500,1.50
2023/09,27800,15500,1.80
2023/10,45000,16500,2.73
2023/11,57000,16800,3.39
2023/12,54000,20500,2.63
2024/01,26800,18000,1.49
2024/02,17800,18500,0.96
2024/03,29000,19500,1.49
2024/04,26500,17200,1.54
2024/05,25500,17200,1.48
2024/06,31500,16000,1.97
2024/07,44500,15200,2.93
2024/08,38200,15500,2.46
2024/09,37752,14860,2.54
2024/10,45000,14800,3.04
2024/11,48500,13200,3.67
2024/12,46000,13200,3.48
2025/01,23000,9200,2.50
2025/02,16200,11200,1.45
2025/03,29200,11800,2.47
2025/04,27500,9000,3.06
2025/05,22500,8500,2.65
2025/06,24500,8300,2.95
2025/07,37500,9800,3.83
2025/08,27215,10463,2.60
2025/09,31891,9118,3.50"""

df = pd.read_csv(io.StringIO(csv_data))
df['date'] = pd.to_datetime(df['年月'], format='%Y/%m')

# Simple, clean style
plt.rcParams['font.family'] = 'DejaVu Sans'
fig, ax = plt.subplots(figsize=(10, 5), dpi=150)

# Plot single metric: Job-to-Applicant Ratio
ax.plot(df['date'], df['求人倍率(倍)'], color='#2a6f97', linewidth=2.5, marker='o', markersize=4, label='Job-to-Applicant Ratio')
ax.fill_between(df['date'], df['求人倍率(倍)'], color='#2a6f97', alpha=0.1)

# Clean up spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#cccccc')
ax.spines['bottom'].set_color('#cccccc')

# Y-axis
ax.set_ylim(0, 4.5)
ax.set_yticks([0, 1, 2, 3, 4])
ax.set_yticklabels(['0.0x', '1.0x', '2.0x', '3.0x', '4.0x'], fontsize=10, color='#555555')
ax.grid(axis='y', linestyle='--', alpha=0.5, color='#cccccc')

# X-axis: Yearly ticks for simplicity
ax.xaxis.set_major_locator(mdates.YearLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
ax.tick_params(axis='x', labelsize=11, colors='#333333', length=0, pad=8)

# Highlight start and end points
start_date, start_val = df['date'].iloc[0], df['求人倍率(倍)'].iloc[0]
end_date, end_val = df['date'].iloc[-1], df['求人倍率(倍)'].iloc[-1]

ax.annotate(f'2021/09\n{start_val:.2f}x',
            xy=(start_date, start_val),
            xytext=(start_date, start_val + 0.55),
            ha='center', fontsize=9, fontweight='bold', color='#555555')

ax.annotate(f'2025/09\n{end_val:.2f}x',
            xy=(end_date, end_val),
            xytext=(end_date - pd.Timedelta(days=60), end_val + 0.45),
            ha='center', fontsize=10, fontweight='bold', color='#e07a5f',
            arrowprops=dict(arrowstyle='->', color='#e07a5f', lw=1.5),
            bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='#e07a5f', lw=1.2))

# Add subtle dot on peak (2025/07: 3.83x)
peak_idx = df['求人倍率(倍)'].idxmax()
peak_date, peak_val = df['date'].iloc[peak_idx], df['求人倍率(倍)'].iloc[peak_idx]
ax.scatter([peak_date], [peak_val], color='#e07a5f', zorder=5, s=40)
ax.annotate(f'Peak: {peak_val:.2f}x',
            xy=(peak_date, peak_val),
            xytext=(peak_date - pd.Timedelta(days=120), peak_val + 0.25),
            ha='center', fontsize=9, color='#e07a5f', fontweight='bold')

plt.title('Spot Work Job-to-Applicant Ratio Trend (2021/09 - 2025/09)', fontsize=13, fontweight='bold', pad=20, color='#222222')
plt.tight_layout()

output_path = 'spot_work_ratio_simple.png'
plt.savefig(output_path, bbox_inches='tight', facecolor='white')
print("Saved to", output_path)