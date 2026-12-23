<img src="skills/ai-slop/assets/logo.svg" alt="" width="72" height="72">

# AI Slop

AI Slop, tasarımlara bilerek yapay zekâ klişeleri ekleyen açık kaynaklı bir skill. Unslop’un tam tersini yapar.

Sıradan bir görev listesine renk geçişli bir başlık, buzlu cam kartlar, parlayan bir ilerleme çubuğu ve bir tutam ışıltı ekler.

[Demir Sürmeli](https://github.com/demirsrmli) · [MIT lisansı](LICENSE) · [English](README.md)

## Kurulum

Node.js kuruluysa proje klasöründe şu [Skills CLI](https://github.com/vercel-labs/skills) komutunu çalıştır.

```sh
npx skills add demirsrmli/aislop --skill ai-slop
```

Codex’e elle kurmak için [skills/ai-slop](skills/ai-slop) klasörünü içindekilerle birlikte projenin `.agents/skills/ai-slop/` konumuna kopyala.

## Kullanım

> $ai-slop ile kontrol panelinin tamamına Eclipse temasını en yüksek seviyede uygula. Grafik verileri, filtreler ve etiketler aynı kalsın.

> $ai-slop ile yalnızca sunumun kapağına hafif Candy efekti ekle. Başlığa dokunma.

Varsayılan ayar **Full Aurora**. Temayı ve yoğunluğu ayrı ayrı seçebilirsin.

| Yoğunluk | Görünüm |
| --- | --- |
| Light | Büyük başlık, renk geçişleri ve parlayan ana düğme |
| Classic | Bunlara ek olarak yumuşak ışık, buzlu cam paneller, yuvarlak etiketler ve simgeler |
| Full | Tüm efektlere ek olarak ızgaralı arka plan, iç içe cam kartlar, ışıltılar ve ortama uygun hareketler |

**Aurora** mor ve maviyi, **Candy** pembe ve sıcak tonları, **Eclipse** ise koyu zeminde lila ve turkuazı kullanır.

## Demoyu aç

Depoyu indirip [demo/index.html](demo/index.html) dosyasını bilgisayarında aç. **Original** seçiliyken bir görev ekle, ardından **Full** seçeneğine geç. Dokuz kombinasyon arasında gezinirken görevlerin korunur. Sayfayı yenilersen liste sıfırlanır. Demo çevrimdışı çalışır.

## İçerik

[Skill yönergeleri](skills/ai-slop/SKILL.md) değişikliği istediğin alanla sınırlar. Sen istemedikçe metinler korunur. [Tasarım örnekleri](skills/ai-slop/references/recipes.md) arayüzleri, sunumları, afişleri, ambalajları, simgeleri ve e-postaları kapsar. Web projelerinde [CSS dosyasını](skills/ai-slop/assets/slop.css) da kullanabilirsin.

Katkıda bulunurken örnek bir istek yazıp görünümde nelerin değiştiğini belirt. Demoyu değiştirdiysen [tarayıcı testlerini](README.md#how-it-works) çalıştır.
