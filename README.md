# سُنْبُلة · QamhBalance

[افتح المنصة بالعربي](https://mustafa-elsherif.github.io/QamhBalance/) · [English dashboard](https://mustafa-elsherif.github.io/QamhBalance/?lang=en) · [Before harvest in English](https://mustafa-elsherif.github.io/QamhBalance/harvest.html?lang=en)

المنصة بتفتح بالعربي. تقدر تغيّر اللغة من غير ما تفقد السيناريو أو ترتيب الجدول أو بحثك. ابحث باسم المحطة أو المنطقة بأي من اللغتين. ملف CSV بيتنزّل بلغة العرض.

**[Compare storage allocations across 27 agricultural regions](https://mustafa-elsherif.github.io/QamhBalance/)** · Change a scenario, inspect the paired values and export the matching records.

Photo for context only · موسم الحصاد في الشرقية · تصوير <a href="https://commons.wikimedia.org/wiki/File:Wheat_harvest_-_Egypt.jpg">دعاء عادل</a> · <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a> · صورة مصغّرة ومقتصّة. The figures below use the documented data and scenario assumptions.

**[قبل الحصاد · توزيع السعة تحت عدم اليقين](https://mustafa-elsherif.github.io/QamhBalance/harvest.html)** · [Regional guarantee and independent solver](docs/FLOOR.md)

Equitable planning for wheat storage across Egyptian agricultural reporting zones with constrained integer optimization.

**[Open the Arabic dashboard](https://mustafa-elsherif.github.io/QamhBalance/)** · [Methods](docs/METHOD.md) · [Data provenance](docs/DATA.md) · [Reproduction](docs/RUNBOOK.md) · [Releases](https://github.com/Mustafa-elsherif/QamhBalance/releases)

فين نوزّع سعة التخزين الإضافية؟ وزّع وحدات سعة الواحدة ١٠ آلاف طن على ٢٧ منطقة زراعية. قارن بين أولوية الانتشار والتوزيع حسب حجم الإنتاج.

![Arabic planning dashboard](docs/images/live.png)

## Default scenario

With 60 blocks the balanced allocation reached 23 reporting zones and covered 599,655 tonnes in the scenario. Its specified welfare score was 3.2% above proportional allocation. This is a change in the modeled objective, not a measured reduction in grain loss.

المنفعة بتوازن بين الإنتاج ونسبة التغطية. الوحدات افتراضية ولا تقيس عجز الصوامع الفعلي. مجموع المناطق أعلى بطنّين من الإجمالي المنشور.

## How it works

![How it works. 27 regions: Published wheat production, checked against its total. Blocks: 60 units of 10,000 tonnes. Two aims: Production, and how much of it is covered. Integer optimiser: Exact, and checked by a second solver. 36 scenarios: Every one can be opened and downloaded.](docs/diagrams/how-it-works.webp)

## Explore the evidence

- [Audit the source](notebooks/01-source.ipynb) and inspect [the data checks](results/audit.json).
- [Run the model comparison](notebooks/02-models.ipynb) and examine [full diagnostics](results/models.json).
- [Replay the decisions](notebooks/03-planning.ipynb) across [all 36 scenarios](results/scenarios.json). Change a control, share the URL or filter and download a CSV.
- [Read the optimizer](lab/design.py) and [its regression tests](tests/test_design.py).

## Quick start

    python -m http.server 8000 --bind 127.0.0.1 --directory web

Visit http://127.0.0.1:8000/. The interface runs on static files. The analysis uses Python, NumPy, pandas, SciPy and scikit-learn. [Rebuild everything](docs/RUNBOOK.md) to change the assumptions.

Independent research prototype by [Mustafa ElSherif](https://github.com/Mustafa-elsherif). No institutional endorsement. [MIT](LICENSE) for original software. See [data terms](docs/DATA.md) for source material.

[طلب تجربة تخطيط السعة للمؤسسات الزراعية](docs/PILOT.md)
