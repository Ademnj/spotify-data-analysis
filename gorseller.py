import matplotlib.pyplot as plt
from main import df
import seaborn as sns
from analiz import en_populer, tur_populer,tur_enerjik,tur_nese


sns.set_theme(style="darkgrid")


"""En Populer 10 Şarkı Grafiği"""

fig, ax = plt.subplots(figsize = (12,6))

bars = ax.barh(en_populer["track_name"] + "-" + en_populer["artists"],en_populer["popularity"],color = sns.color_palette("viridis",10), edgecolor = "white")

for bar ,val in zip(bars, en_populer["popularity"]):
    ax.text(bar.get_width() + 0.3,bar.get_y()+bar.get_height()/2, str(val), va = "center", fontsize = 15, fontweight = "bold")

ax.set_title("En Populer 10 Şarkı", fontsize= 14, fontweight= "bold")
ax.set_xlabel('Popülerlik Skoru')
ax.set_xlim(0, 110)
ax.invert_yaxis()
plt.tight_layout()
plt.savefig('gorseller/en_populer_sarkilar.png', dpi=150)
plt.show()
print("Grafik 1 kaydedildi!")

fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.bar(
    tur_populer.index,
    tur_populer.values,
    color=sns.color_palette('magma', 10),
    edgecolor='white'
)
for bar, val in zip(bars, tur_populer.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
            f'{val:.1f}', ha='center', fontsize=9, fontweight='bold')

ax.set_title('En Popüler 10 Müzik Türü', fontsize=14, fontweight='bold')
ax.set_xlabel('Müzik Türü')
ax.set_ylabel('Ortalama Popülerlik')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('gorseller/tur_populerlik.png', dpi=150)
plt.show()
print("Grafik 2 kaydedildi!")

plt.close('all')


dans_pop = df.groupby('populerlik_grubu', observed=True)['danceability'].mean()

fig, ax = plt.subplots(figsize=(8, 5))

bars = ax.bar(
    dans_pop.index,
    dans_pop.values,
    color=['#e74c3c', '#f39c12', '#2ecc71', '#3498db'],
    edgecolor='white',
    width=0.5
)

for bar, val in zip(bars, dans_pop.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.002,
            f'{val:.3f}', ha='center', fontsize=10, fontweight='bold')

ax.set_title('Popülerlik Grubuna Göre Dans Edilebilirlik', fontsize=14, fontweight='bold')
ax.set_xlabel('Popülerlik Grubu')
ax.set_ylabel('Ortalama Dans Edilebilirlik')
ax.set_ylim(0, 0.75)
plt.tight_layout()
plt.savefig('gorseller/dans_populerlik.png', dpi=150)
plt.show()
print("Grafik 3 kaydedildi!")