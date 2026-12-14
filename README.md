# البنية التحتية لصناعة المحتوى 🎬

مستودع أدوات مجانية ومفتوحة المصدر لدورة صناعة المحتوى كاملة: فكرة → بحث → سكريبت → صوت → صور → مونتاج → ترجمة.
*النجوم كما رُصدت في 2026-12-14 من GitHub مباشرة.*

## إزاي هنشتغل مع بعض؟
انت مش محتاج تبرمج. اطلب من حورس (Muse) الناتج — «اعملي فيديو عن كذا»، «فرّغ التسجيل ده»، «شيل خلفية الصورة» — وهو يستخدم الأدوات والقوالب هنا وينفذ ويسلمك الناتج.

## المجلدات
- `Scripts/` — توليد أفكار وبحث وكتابة سكريبتات
- `Audio/` — تعليق صوتي، تحسين صوت، تفريغ صوت لنص
- `Visuals/` — توليد صور، إزالة خلفيات، تحسين دقة
- `Video_Automation/` — مونتاج برمجي وترجمة
- `templates/` — قوالب تشغيل جاهزة


## السكريبتات والبحث (`Scripts/`)
| الأداة | الرخصة | النجوم* | الوظيفة |
|---|---|---|---|
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Unlicense | 215,449 | تنزيل فيديو/صوت من منصات كثيرة لجمع مادة بحثية (محتواك أو بإذن) |
| [trafilatura](https://github.com/adbar/trafilatura) | Apache-2.0 | 7,341 | استخراج نص المقالات من صفحات الويب للبحث |
| [GPT-Researcher](https://github.com/assafelovic/gpt-researcher) | Apache-2.0 | 31,179 | بحث معمّق وكتابة تقارير/مسودات سكريبت (يحتاج مفتاح نموذج لغوي) |

## الصوت (`Audio/`)
| الأداة | الرخصة | النجوم* | الوظيفة |
|---|---|---|---|
| [edge-tts](https://github.com/rany2/edge-tts) | GPL-3.0 | 12,819 | تعليق صوتي عربي طبيعي من النص |
| [Piper](https://github.com/rhasspy/piper) | MIT | 11,348 | تعليق صوتي محلي سريع بدون إنترنت |
| [Kokoro](https://github.com/hexgrad/kokoro) | Apache-2.0 | 10,800 | تعليق صوتي عالي الجودة مفتوح |
| [Coqui TTS](https://github.com/coqui-ai/TTS) | MPL-2.0 | 46,338 | استنساخ/توليد صوت (XTTS) |
| [DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) | MIT/Apache-2.0 | 5,228 | تنقية الصوت من الضوضاء |
| [Resemble-Enhance](https://github.com/resemble-ai/resemble-enhance) | MIT | 2,527 | تحسين جودة التسجيلات |
| [Whisper](https://github.com/openai/whisper) | MIT | 114,712 | تفريغ صوت إلى نص (عربي ممتاز) |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | MIT | 27,499 | Whisper أسرع بأضعاف |
| [WhisperX](https://github.com/m-bain/whisperX) | BSD-2-Clause | 26,798 | تفريغ مع توقيت دقيق لكل كلمة وفصل المتحدثين |

## المرئيات (`Visuals/`)
| الأداة | الرخصة | النجوم* | الوظيفة |
|---|---|---|---|
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | GPL-3.0 | 151,290 | توليد صور Stable Diffusion بواجهة عقد |
| [Fooocus](https://github.com/lllyasviel/Fooocus) | GPL-3.0 | 54,106 | توليد صور سهل للمبتدئين |
| [rembg](https://github.com/danielgatis/rembg) | MIT | 26,167 | إزالة خلفية الصور |
| [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | BSD-3-Clause | 38,143 | تكبير/تحسين دقة الصور |
| [Pillow](https://github.com/python-pillow/Pillow) | HPND | 14,075 | معالجة صور برمجيًا (قص، نص، أغلفة) |
| [OpenCV](https://github.com/opencv/opencv) | Apache-2.0 | 92,046 | معالجة صور وفيديو متقدمة |

## أتمتة الفيديو والمونتاج (`Video_Automation/`)
| الأداة | الرخصة | النجوم* | الوظيفة |
|---|---|---|---|
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL/GPL | 69,454 | قص/دمج/تحويل/حرق ترجمة — أساس المونتاج |
| [MoviePy](https://github.com/Zulko/moviepy) | MIT | 15,313 | مونتاج برمجي ببايثون |
| [pysubs2](https://github.com/tkarabela/pysubs2) | MIT | 465 | إنشاء/تعديل ملفات ترجمة SRT/ASS |
| [auto-subtitle](https://github.com/m1guelpf/auto-subtitle) | MIT | 2,303 | ترجمة تلقائية وحرقها على الفيديو |
| [Manim](https://github.com/ManimCommunity/manim) | MIT | 44,077 | فيديوهات تعليمية/رياضية متحركة |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Unlicense | 215,449 | جلب مادة مصدرية (محتواك/بإذن) |

## ملحوظات
- كل الأدوات مجانية مفتوحة المصدر (MIT/Apache/GPL وغيرها كما في الجداول).
- Remotion استُبعد: رخصته خاصة وليست مفتوحة المصدر بالكامل للاستخدام التجاري.
- لا مفاتيح أو بيانات شخصية في هذا المستودع أبدًا؛ أي مفتاح يُقرأ من متغيرات البيئة فقط.
