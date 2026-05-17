# Customer Segmentation with RFM + K-Means

Bir online perakende şirketinin müşterilerini, satın alma davranışlarına göre gruplara ayırmak için yaptığım proje. RFM analizi (Recency, Frequency, Monetary) ve K-Means kümeleme algoritmasıyla "kim VIP, kim kaybedilmek üzere, kim yeni" gibi grupları çıkardım.

## Neden RFM?

Pazarlama dünyasında klasik bir yöntem ama bana mantıklı geldi: bir müşteriyi tanımak için en basit 3 soru — **ne zaman alışveriş yaptı, ne sıklıkla, ne kadar para harcadı?** Üçünü birden değerlendirince segmentasyon doğal olarak çıkıyor.

## Sorduğum sorular

- Hangi müşteriler "champion" — yani sık alışveriş yapan, yüksek harcayan, son zamanlarda aktif olanlar?
- Kaybetmek üzere olduğumuz müşteriler kim? (Eskiden aktifti, son aylarda kaybolmuş)
- K-Means kaç küme önerirdi? RFM'in klasik 11 segmentinden farklı olur muydu?

## Bulgular

- Müşterilerin **~%15'i** toplam gelirin **~%60'ını** getiriyor (klasik Pareto)
- K-Means, elbow yöntemine göre **4 küme** önerdi: VIP, Düzenli, Risk Altında, Kaybedilenler
- "At Risk" segmenti şirketin asıl odaklanması gereken grup — çünkü hâlâ değer üretiyorlar ama gidiyorlar

## Yöntem

1. Veriyi temizle, iadelerle uğraş (eksi miktarlar)
2. Her müşteri için R, F, M skorları hesapla (her biri 1-5 arası)
3. Klasik RFM segmentlerini kurallarla çıkar
4. Aynı feature'ları StandardScaler ile ölçekleyip K-Means uygula
5. İki yaklaşımı karşılaştır

## Kullandığım araçlar

- pandas, numpy
- scikit-learn (StandardScaler, KMeans)
- matplotlib, seaborn

## Çalıştırmak için

```bash
pip install -r requirements.txt
python src/generate_data.py
python src/rfm.py            # RFM segmentasyonu
python src/clustering.py     # K-Means kümeleme
```

## Not

Bu projede en çok zorlandığım kısım K-Means için **doğru küme sayısını seçmek**ti. Elbow yöntemi her zaman net bir cevap vermiyor — silhouette skoruyla doğrulamayı sonradan öğrendim, bir sonraki versiyonda eklemek istiyorum.

## Author

Nisa Kaya — [github.com/nisakayaa](https://github.com/nisakayaa)
