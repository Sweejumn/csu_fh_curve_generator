import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import find_peaks

# ==================================================================
# 弗兰克-赫兹实验绘图脚本使用说明：
# 1. 环境准备：确保安装了 pandas, matplotlib, scipy, openpyxl。
# 2. 数据准备：Excel 文件名为 data.xlsx，列名分别为 voltage 和 current。
# 3. 单位修正：已将电流单位改为 10^-7 A，使用 LaTeX 标准排版。
# 4. 尺寸参考：目前 figsize=(6, 4) 打印出来约为 15.2cm x 10.1cm。
# ==================================================================

try:
    df = pd.read_excel('data.xlsx')
    x = df['voltage'].values
    y = df['current'].values
except Exception as e:
    print(f"读取失败: {e}")
    exit()

peaks, _ = find_peaks(y, distance=10, prominence=0.01)
troughs, _ = find_peaks(-y, distance=10, prominence=0.01)

plt.figure(figsize=(6, 4), dpi=300)

plt.plot(x, y, color='black', linewidth=0.6, marker='o', markersize=1.2, alpha=0.5, linestyle='-')

for p in peaks:
    plt.plot(x[p], y[p], 'ro', markersize=3) 
    plt.annotate(f'({x[p]:.1f},{y[p]:.2f})', 
                 xy=(x[p], y[p]), 
                 xytext=(-4, 0),            
                 textcoords="offset points",
                 color='red', 
                 fontsize=6.5,
                 arrowprops=dict(arrowstyle="->", color='red', lw=0.4),
                 va='bottom', ha='right')

for t in troughs:
    plt.plot(x[t], y[t], 'bo', markersize=3) 
    plt.annotate(f'({x[t]:.1f},{y[t]:.2f})', 
                 xy=(x[t], y[t]), 
                 xytext=(4, -4), 
                 textcoords="offset points",
                 color='blue', 
                 fontsize=6.5, 
                 arrowprops=dict(arrowstyle="->", color='blue', lw=0.4),
                 va='top', ha='left')

plt.xlabel(r'$V_{G2K} / V$', fontsize=8)    
plt.ylabel(r'$I_p / (10^{-7} \mathrm{A})$', fontsize=8)
plt.title('Franck-Hertz Curve', fontsize=10)

plt.tick_params(axis='both', labelsize=7)

plt.grid(True, linestyle=':', alpha=0.4, linewidth=0.4)

plt.tight_layout()
plt.savefig('fh_curve.pdf')
print("PDF generated")
plt.show()