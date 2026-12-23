![AI Slop](docs/masthead.svg)

[Demir Sürmeli](https://github.com/demirsrmli) · [Kurulum](#kurulum) · [Galeri](#galeri) · [Demoyu ve kaynak kodunu indir](https://github.com/demirsrmli/aislop/archive/refs/heads/main.zip) · [English](README.md)

# Unslop’un tam tersi.

AI Slop, tasarımlara bilerek yapay zekâ klişeleri ekleyen açık kaynaklı bir skill.

Sıradan bir görev listesini alıp **Full Eclipse** ayarını seç. İlerleme çubuğu parlasın, her görev kendi cam paneline yerleşsin. Hatta “Studio” yazısının yanına da bir yıldız gelsin.

![Solda sade görev listesi, sağda koyu zemin üzerinde parlayan Full Eclipse görünümü var. İkisinde de üç görevden biri tamamlanmış.](docs/compare.png)

> $ai-slop ile bu görev listesine Full Eclipse uygula. Metinler, görevler ve düğmelerin işlevleri aynı kalsın.

İki görüntüyü de [çalışan demodan](demo/index.html) aldık. Görevlerin sırası ve işaretli kutular aynı. Hâlâ görev ekleyebilir, tamamlayabilir ve silebilirsin. İlerleme çubuğunun parlamasına gerek var mıydı? İşin eğlencesi de orada.

## Kurulum

Bilgisayarında Node.js yüklüyse proje klasöründe şu [Skills CLI](https://github.com/vercel-labs/skills) komutunu çalıştır.

```sh
npx skills add demirsrmli/aislop --skill ai-slop
```

Codex’e elle kurmak için [skills/ai-slop](skills/ai-slop) klasörünü tüm içeriğiyle birlikte projendeki `.agents/skills/ai-slop/` konumuna kopyala. Görseller ve tasarım yönergeleri de klasörün içinde kalsın.

Ardından `$ai-slop` yazıp tasarımın hangi bölümünün değişmesini istediğini söyle. Tema ve yoğunluk belirtmezsen **Full Aurora** uygulanır.

## Galeri

Tema renkleri, yoğunluk ise efektlerin ne kadar abartılacağını belirler. Her sırada aynı mobil tasarımın soldan sağa **Light**, **Classic** ve **Full** hâlini görebilirsin.

### Aurora

Mor ve mavi tonları önce başlıkta beliriyor. Sonra ışık listenin arkasına yayılıyor ve ilerleme çubuğu parlamaya başlıyor.

![Aurora temasının üç seviyesi. Düz lila zemin, mor ve mavi ışıklı bir ızgaraya dönüşüyor.](docs/aurora.png)

<details>
<summary><strong>Candy</strong> · Pembe ve şeftali tonlarındaki üç seviyeyi göster</summary>

![Candy temasının üç seviyesi. Pembe ışık listenin arkasına yayılıyor, alt köşede şeftali tonu beliriyor.](docs/candy.png)

</details>

<details>
<summary><strong>Eclipse</strong> · Lacivert zeminde lila ve turkuaz tonlarındaki üç seviyeyi göster</summary>

![Eclipse temasının üç seviyesi. Koyu listeye mor ve turkuaz ışıklarla ince bir arka plan ızgarası ekleniyor.](docs/eclipse.png)

</details>

| Yoğunluk | Tasarımda ne değişiyor? |
| --- | --- |
| **01 / Light** | Başlık büyür, önemli sözcüğe renk geçişi eklenir ve ana düğme parlar. Yerleşim korunur. |
| **02 / Classic** | Arka plana ışık yayılır. Paneller buzlu cam görünümü kazanır, etiketlerin ve simgelerin köşeleri yuvarlanır. |
| **03 / Full** | Izgara, iç içe cam paneller, ışıltılar ve yeni renk geçişleri eklenir. Uygun yerlerde kısa animasyonlar devreye girer. |

### Kendi görevinle dene

1. [Projeyi indir](https://github.com/demirsrmli/aislop/archive/refs/heads/main.zip), ZIP dosyasını çıkar ve `demo/index.html` dosyasını tarayıcıda aç. Demo çevrimdışı çalışır.
2. **Original** seçeneğine geç. Bir görev ekleyip yanındaki kutuyu işaretle.
3. **Full** seçeneğine geçip temaları değiştir. Eklediğin görev işaretli kalır. Sayfayı yenilediğinde liste sıfırlanır.

## Başka nerelerde kullanabilirsin?

[Skill yönergeleri](skills/ai-slop/SKILL.md) ve [tasarım örnekleri](skills/ai-slop/references/recipes.md) farklı ortamlarda aynı görünümün nasıl oluşturulacağını anlatır. Web projelerinde hazır CSS dosyasını kullanabilirsin. Sunum, afiş ve mobil uygulamalarda ise yapay zekâ, elindeki düzenleme araçlarıyla benzer efektleri uygular.

### Tek bir bileşen

> $ai-slop ile yalnızca fiyat kartına Classic Candy uygula. Fiyatları ve ödeme koşullarını harfi harfine koru. Sayfanın geri kalanına dokunma.

### Kontrol panelinin tamamı

> $ai-slop ile yan menüye, filtrelere ve veri yokken görünen ekranlara da Full Aurora uygula. Grafik ölçeklerini, tablodaki sayıların hizasını ve klavye kısayollarını koru.

### Sunum kapağı

> $ai-slop ile ilk slaytı düzenle. Başlığın son kelimesine liladan turkuaza geçen bir renk ver. Tarihin üstüne küçük bir yıldız, arkasına da cam panel ekle. Metinler düzenlenebilir kalsın.

### Akıllı saat kadranı

> $ai-slop ile bu kadrana Full Eclipse uygula. Aktivite halkasının çevresi parlasın. Saat gerçek ekran boyutunda rahatça okunsun ve tüm göstergeler çalışmaya devam etsin.

## CSS ile doğrudan kullanım

[slop.css](skills/ai-slop/assets/slop.css) dosyasını projene kopyala ve mevcut stil dosyalarının ardından yükle. Kapsayıcı öğede temayı ve yoğunluğu seç. Efekt vermek istediğin öğelere ilgili sınıfları ekle.

```html
<link rel="stylesheet" href="./slop.css">

<section data-slop="candy" data-level="2">
  <article class="slop-card">
    <h2 class="slop-title">Yayın <span class="slop-accent">listesi</span></h2>
    <a class="slop-action" href="#gorevler">Görevleri gör</a>
    <ul id="gorevler" class="slop-panel">
      <li>Mobil görünümü kontrol et</li>
    </ul>
  </article>
</section>
```

`data-slop` için `aurora`, `candy` veya `eclipse` seç. `data-level` değerini `1`, `2` veya `3` olarak ayarla. Temayı kapatmak için kapsayıcıdan `data-slop` özelliğini kaldır. Yerleşimi ve boşlukları kendi stil dosyandan yönetebilirsin.

## Katkıda bulun

Aklına başka bir tasarım klişesi geldiyse değişiklik önerine örnek bir komut ve önce–sonra görüntülerini ekle. Demoyu değiştirdiysen [tarayıcı testlerini](tests/check_demo.py) Python ve Playwright ile çalıştır.

```sh
python -m pip install playwright
python -m playwright install chromium
python tests/check_demo.py
```

Testler dokuz kombinasyonu dört farklı ekran genişliğinde kontrol eder. Klavye kullanımı, uzun görev adları, azaltılmış hareket ve sistemin zorunlu renk ayarı da sınanır.

[MIT lisansı](LICENSE) · © 2026 [Demir Sürmeli](https://github.com/demirsrmli)
