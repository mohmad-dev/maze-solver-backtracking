# Maze Solver using Recursion & Backtracking

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/mohmad-dev/maze-solver-backtracking/blob/main/maze_solver_colab.ipynb)

مشروع جامعي لمادة حل المشكلات والخوارزميات (**Problem Solving & Algorithms** — فكرة رقم 11: *Puzzle & Maze Solver*).  
يعرض المشروع خوارزمية **Recursion & Backtracking** لحل المتاهة بشكل بصري تفاعلي على الويب وعلى **Google Colab** مع شروحات مبسطة بالعامية.

## الروابط المباشرة
- **الموقع التفاعلي (Live Visualizer):** https://mohmad-dev.github.io/maze-solver-backtracking/
- **دفتر Google Colab التفاعلي:** https://colab.research.google.com/github/mohmad-dev/maze-solver-backtracking/blob/main/maze_solver_colab.ipynb

## ما الجديد والتحسينات في المشروع؟
1. **سيناريوهات جاهزة واضحة (`PRESET_MAZES`):**
   - `backtracking_demo`: متاهة 7×7 مصممة خصيصًا لإظهار الدخول في طرق مسدودة ثم التراجع (`Backtrack`) أمام لجنة المناقشة.
   - `no_solution`: متاهة بدون حل لإثبات أن الخوارزمية تكتشف غياب المسار وتنتهي بأمان بدون حلقة لا نهائية.
   - `generate_random_maze()`: مولّد متاهات عشوائي يضمن وجود مسار وتراجع.
2. **كود منظم بدون متغيرات Global:**
   - كل البيانات (`visited`, `dead_ends`, `path`, `steps`) معزولة داخل دالة `solve_maze(maze)` حتى لا تتداخل نتائج أي تشغيل مع التالي.
3. **مفتاح ألوان (Legend) وعدادات لحظية:**
   - يظهر في الرسم وفي الموقع عدد الخلايا المستكشفة `Visited`، مرات التراجع `Backtracks`، وطول المسار `Path Length`.

## خطوات الخوارزمية الخمسة (`solve_backtrack`)
1. **Base Cases:** التحقق من حدود المتاهة، عدم وجود حائط (`1`)، وعدم زيارة الخلية سابقًا (`visited`).
2. **Choose:** إضافة الخلية إلى `visited` و `path`.
3. **Goal Check:** إذا وصلنا للنهاية `END` نُرجع `True`.
4. **Explore:** تجربة الجيران الأربعة بالترتيب (تحت، يمين، فوق، شمال) عبر الـ Recursion.
5. **Backtrack:** إذا أُغلقت كل الاتجاهات، نحذف الخلية من المسار عبر `path.pop()` ونضيفها إلى `dead_ends`.

## التعقيد (Time & Space Complexity)
- **Time Complexity:** `O(R × C)` لأن كل خلية تُزار مرة واحدة على الأكثر بفضل `visited`.
- **Space Complexity:** `O(R × C)` بسبب مصفوفة المتاهة و`visited` و`steps` ومكدس الاستدعاءات (`Call Stack`).

## ملفات المشروع
- [`index.html`](./index.html) — الموقع التفاعلي (يعمل مباشرة على GitHub Pages).
- [`maze_solver_colab.ipynb`](./maze_solver_colab.ipynb) — Notebook جاهز للتشغيل على Google Colab.
- [`maze_solver.py`](./maze_solver.py) — كود البايثون المنظم مع شروحات عربية كاملة.
- [`problem.txt`](./problem.txt) — النسخة الأولية للكود.
- [`شرح كود حل المتاهة بالعامية.pdf`](./شرح%20كود%20حل%20المتاهة%20بالعامية.pdf) — ملخص الشرح بالعامية.
- [`Problem Solving Project Ideas.docx`](./Problem%20Solving%20Project%20Ideas.docx) — ملف أفكار مشاريع المادة.
