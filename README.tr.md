<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/hero-dark-mobile.svg">
  <source media="(max-width: 600px)" srcset="./assets/hero-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
  <img src="./assets/hero-light.svg" alt="Gökhan Tekyıldırım: yazılım geliştirici ve intörn doktor. Tıbbın kodla buluştuğu yer." width="1200">
</picture>

<p align="center">
  <a href="https://geekhan.com"><b>geekhan.com ↗</b></a> &nbsp; · &nbsp;
  <a href="https://github.com/GokhanOfficial?tab=repositories"><b>Kodlarıma göz at ↗</b></a> &nbsp; · &nbsp;
  <a href="./README.md">English</a>
</p>

### Alışkanlıktan kod yazıyorum, klinikte yetişiyorum.

Ben **Gökhan**. **2018**'den beri yazılım geliştiriyorum; aynı zamanda **Sivas Cumhuriyet Üniversitesi** Tıp Fakültesi'nde 6. sınıf öğrencisiyim. Kendi kullanmak istediğim şeyleri yapıyorum: yapay zekâ araçları, backend'ler ve kendi sunucularımda çalışan küçük servisler.

Odağım **büyük dil modelleri ve pratik yapay zekâ**, özellikle sağlıkla kesiştiği yerde; bir de **verimli, self-hosted yazılım**: tek ikili dosya, az bellek, kolay yedekleme ve kurtarma. Çekirdekte Rust ve Go, arayüzde TypeScript.

**İlgi alanlarım:** yapay zekâ araçları · sağlık teknolojisi · self-hosting · açık kaynak.

## Seçili projeler

Her biri farklı bir mühendislik problemini çözen dört proje.

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/GokhanOfficial/Distilla"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/project-distilla-dark.svg"><img src="./assets/project-distilla-light.svg" alt="Distilla: belge, ses ve videoyu Markdown'a damıtır" width="580"></picture></a>
<h3>01 / Distilla</h3>
<p><b>Belge, ses ve video; Markdown'a damıtılmış hâliyle.</b></p>
<p>PDF, Office dosyası, görsel, ses ve videoyu temiz, düzenlenebilir Markdown'a çeviren, canlı akışla özetleyen ve formüllü, baskıya hazır A4 PDF üreten bir yapay zekâ çalışma alanı. Svelte 5 arayüzü gömülü tek bir derlenmiş Rust ikilisi.</p>
<p><code>Rust</code> <code>Axum</code> <code>Svelte 5</code> <code>LLM</code></p>
<p><a href="https://github.com/GokhanOfficial/Distilla"><b>Koda göz at ↗</b></a> · <a href="https://distilla.geekhan.com"><b>Hemen dene ↗</b></a><br><sub>Barındırılan sürüm: distilla.geekhan.com.</sub></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/GokhanOfficial/Gokupper"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/project-gokupper-dark.svg"><img src="./assets/project-gokupper-light.svg" alt="Gokupper: sağlama toplamlı ve şifreli Docker sunucu yedekleri" width="580"></picture></a>
<h3>02 / Gokupper</h3>
<p><b>Geri yükleyemediğin yedek, yedek değildir.</b></p>
<p>Docker çalıştıran bir sunucu için otomatik yedekleme ve felaket kurtarma. Konteynerleri, volume'ları ve veritabanlarını bulur, sağlama toplamıyla ve şifreli olarak bir rclone uzağına akıtır, sunucuyu oradan yeniden kurabilir. Tek statik ikili, üçüncü parti Go modülü yok.</p>
<p><code>Go</code> <code>rclone</code> <code>Docker</code> <code>PostgreSQL</code></p>
<p><a href="https://github.com/GokhanOfficial/Gokupper"><b>Koda göz at ↗</b></a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/GokhanOfficial/CaloriX"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/project-calorix-dark.svg"><img src="./assets/project-calorix-light.svg" alt="CaloriX: yemek fotoğrafından yapay zekâ ile kalori ve makro" width="580"></picture></a>
<h3>03 / CaloriX</h3>
<p><b>Yemeğin fotoğrafını çek, makroları gör.</b></p>
<p>Fotoğraftan veya tek cümleden yapay zekâ ile yemek tanıyan bir kalori ve beslenme takipçisi; kayıtlarını ve hedeflerini bilen bir yapay zekâ sohbet asistanıyla birlikte. Android ve web için Flutter uygulaması: ana ekran widget'ları, 12 dil ve Supabase backend.</p>
<p><code>Flutter</code> <code>Dart</code> <code>Supabase</code> <code>LLM</code></p>
<p><a href="https://github.com/GokhanOfficial/CaloriX"><b>Koda göz at ↗</b></a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/GokhanOfficial/GeekGameLibrary"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/project-geekgamelibrary-dark.svg"><img src="./assets/project-geekgamelibrary-light.svg" alt="GeekGameLibrary: dört oyun mağazası tek ortak kütüphanede" width="580"></picture></a>
<h3>04 / GeekGameLibrary</h3>
<p><b>Hangi oyun kimde, tüm mağazalarda.</b></p>
<p>Steam, Epic, GOG ve Amazon kütüphanelerini birleştiren, arkadaş gruplarının ortak bir kütüphaneye birlikte göz atmasını sağlayan, davetle çalışan self-hosted bir uygulama. Mağaza token'ları şifreli saklanır. React arayüzü ve SQLite gömülü tek bir Go ikilisi.</p>
<p><code>Go</code> <code>React</code> <code>TypeScript</code> <code>SQLite</code></p>
<p><a href="https://github.com/GokhanOfficial/GeekGameLibrary"><b>Koda göz at ↗</b></a><br><sub>Dokümantasyon İngilizce.</sub></p>
</td>
</tr>
</table>

<details>
<summary><b>Üzerinde çalıştığım diğer projeler</b></summary>

- **[GeekDomainBot](https://github.com/GokhanOfficial/GeekDomainBot)**: alan adı ve SSL sertifikası bitiş tarihlerini takip eden Telegram botu. Rust, async runtime yok, 64 MB'ta çalışır.
- **[BeyinMaketi](https://github.com/GokhanOfficial/BeyinMaketi)**: FreeSurfer beyin yüzeyini görselli montaj kılavuzuyla basılabilir bir A4 kâğıt maketine dönüştürür. Python.
- **[SivasYemek](https://github.com/GokhanOfficial/SivasYemek)**: Sivas'taki üç yemekhanenin (KYK, üniversite, hastane) günlük menüsü tek sayfada. Yalnızca Python standart kütüphanesi.
- **[geek-base](https://github.com/GokhanOfficial/geek-base)**: medya servislerimin üzerine kurulduğu, çok mimarili ortak Alpine çalışma imajı (Python, ffmpeg, rclone).
- **[DropFile](https://github.com/GokhanOfficial/DropFile)**: sunucu tarafında AES-256-GCM şifrelemeli geçici dosya paylaşımı.

</details>

## Kullandıklarım

| Alan | Teknolojiler |
| :--- | :--- |
| **Diller** | Rust, Go, TypeScript, Python, C# |
| **Arayüz** | Svelte 5, React, Tailwind CSS, Flutter |
| **Backend ve veri** | Axum / Tokio, Go `net/http`, Node.js, SQLite, PostgreSQL, Supabase |
| **Yapay zekâ** | LLM iş akışları, OpenAI uyumlu API'ler, LiteLLM, konuşmadan metne ve özetleme |
| **Altyapı** | Docker, GitHub Actions, rclone, Linux self-hosting |

Tek bir işi iyi yapan, hafif kalan ve sessizce değil yüksek sesle hata veren yazılımı seviyorum.

## Sayılarla GitHub

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/generated/github-dark-mobile.svg">
  <source media="(max-width: 600px)" srcset="./assets/generated/github-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/generated/github-dark.svg">
  <img src="./assets/generated/github-light.svg" alt="Son 26 haftanın GitHub katkıları ve sahip olunan açık repolardaki dil dağılımı." width="1200">
</picture>

<sub>GitHub Actions her hafta açık GitHub verisinden yeniden üretir. Katkılar açık katkı takvimine göredir. Dil payları; fork, ayna ve işaretleme/derleme dosyaları hariç, sahip olunan açık repolardaki kod baytlarıdır. Kodun nerede olduğunu gösterir; yetkinliği veya harcanan zamanı değil. Dart'ın çoğu ve TypeScript'in önemli kısmı CaloriX'ten gelir.</sub>

<details>
<summary>Veri kaynakları ve kapsam</summary>

Katkılar [GitHub GraphQL katkı takviminden](https://docs.github.com/en/graphql/reference/objects#contributioncalendar), diller [repo dilleri API'sinden](https://docs.github.com/en/rest/repos/repos#list-repository-languages) gelir. Özel repolar sayılmaz.

[Veriyi gör](./assets/generated/github-data.json) · [Grafik betiği](./scripts/update_charts.py) · [Güncelleme iş akışı](./.github/workflows/profile-charts.yml)

</details>

## Konuşalım.

Açık kaynak, yapay zekâ araçları veya sağlık teknolojisi projeleri için bana **[geekhan.com](https://geekhan.com)** üzerinden ulaşabilirsin.

<p align="right"><sub>Gökhan Tekyıldırım / <a href="https://github.com/GokhanOfficial">@GokhanOfficial</a></sub></p>
