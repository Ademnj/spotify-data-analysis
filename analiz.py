import pandas as pd
import numpy as np
from main import df


"""BASİT ANALİZLER"""
#1-En Popüler 10 Şarkı
print("---En Populer 10 Şarkı---")
en_populer = df.nlargest(10, "popularity")[["track_name","artists","popularity","track_genre"]]
print(en_populer)
#2 TÜre Göre Ortalama Populerlik
print("\n---Türe Göre Ortalama Populerlik---")
tur_populer = df.groupby("track_genre")["popularity"].mean().sort_values(ascending=False)
print(tur_populer)
#3 En Enerjik
print("\n---En Enerjik Türler---")
tur_enerjik = df.groupby("track_genre")["energy"].mean().sort_values(ascending=False)
print(tur_enerjik)
#4 Ortalama Şarkı Süresi
print("\n----Şarkı Süresi----")
sarki_suresi = df.groupby("track_genre")["duration_min"].mean().sort_values(ascending=False)
print(sarki_suresi)
#5 İçerik Oranı
icreik_orani = df["explicit"].value_counts(normalize=True) * 100
print(icreik_orani)

"""KARŞILAŞTIRMA ANALİZLER"""

#1-Dans edilebilirlik vs enerji ilişkisi
print("----Dans & Enerji----")
korelasyon = df[["danceability","energy","valence","popularity","tempo"]].corr()
print(korelasyon)
#2-En Çok Şarkısı Olan Sanatçılar
print("\nEn çok Şarkısı Olan Sanatçı")
en_cok_sarki = df["artists"].value_counts().head()
print(en_cok_sarki)
#3-Neşeli Türler
print("\n Neşeli Türler")
tur_nese = df.groupby("track_genre")["valence"].mean().sort_values(ascending=False)
#4-Gruplara göre dans edilebilirlik oranı
print("Populerlik oranları göre dans edilebilirlik oranları")
df["populerlik_grubu"] = pd.cut(df["popularity"],bins=[0,25,50,75,100],labels=["Düşük","Orta","Yüksek","Çok Yüksek"])
print(df.groupby("populerlik_grubu",observed=True)["danceability"].mean())

tur_populerlik = df.groupby('track_genre')['popularity'].mean().sort_values(ascending=False).head(5)
print(tur_populerlik)