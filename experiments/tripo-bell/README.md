# TripoSR çan denemesi

Land of Wonders’ın Fındık Vadi’deki ilk çanı için izole bir görsel deneme. Ana oyunun `index.html` dosyası ve diğer 11 çan değiştirilmedi.

- `bell-reference.png`: Bu deneme için Blender’da oluşturulan tek referans görsel.
- `bell-triposr.glb`: [TripoSR](https://github.com/VAST-AI-Research/TripoSR) ile CPU'da, tek görselden üretilen ham model. 28.406 üçgen.
- `build_preview.py`: Modeli oyunun eksenlerine ve boyutlarına uyarlar, yalnızca ilk çanın görselini değiştiren ayrı bir HTML üretir. Oyun bu önizlemede kendi altın malzemesini kullanır.
- `game-comparison.jpg`: Yeni oyun açıldıktan sonra Chromium mobil emülasyonunda alınan iki kamera açısı.

## Yerel önizleme

Repo kökünden, Python ortamına `numpy` ve `trimesh` kurduktan sonra:

```sh
python experiments/tripo-bell/build_preview.py index.html
python -m http.server 8080
```

Tarayıcıda `http://localhost:8080/game-bell-preview.html` açılır. İnceleme kamerası için geliştirici konsolunda `window.__bellAngle=0.25` veya `window.__bellAngle=3.39`; normale dönmek için `delete window.__bellAngle`. Script, test edilen tek dosyalık derlemenin kalıplarını bulamazsa hata verip durur. Üretilen HTML repoya eklenmez.

## Sonuç

Yakın planda gövdede dalgalanma ve üst halkaya yakın geometri kusurları görünüyor. Silüet okunuyor, fakat bu çıktı temizlenmeden ana oyuna alınmamalı. Mobil boyutta WebGL görüntüsü kontrol edildi; fiziksel iPhone performansı ve çanı çalma akışı bu denemede ölçülmedi.
