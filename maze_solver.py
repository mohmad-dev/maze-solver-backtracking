"""
=============================================================================
مشروع: حل المتاهة باستخدام Recursion & Backtracking (Maze Solver)
=============================================================================
الكود ده مكتوب ببساطة وبشروحات كاملة عشان يكون سهل في الشرح والمناقشة.
يشتغل في Google Colab أو على أي بيئة Python فيها numpy و matplotlib.
=============================================================================
"""

import random
import time

# =============================================================================
# 1. متاهات جاهزة للتجربة (Preset Mazes)
# 0 = طريق مفتوح (Open Path)  |  1 = حائط مقفول (Wall)
# =============================================================================
PRESET_MAZES = {
    # متاهة مصممة عشان توضّح فكرة الـ Backtracking (بتدخل طرق مسدودة وترجع منها)
    "backtracking_demo": [
        [0, 1, 0, 0, 0, 0, 0],
        [0, 1, 0, 1, 1, 1, 0],
        [0, 0, 0, 1, 0, 0, 0],
        [0, 1, 0, 1, 0, 1, 1],
        [0, 1, 0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0, 1, 0],
        [0, 0, 0, 0, 1, 1, 0],
    ],
    # متاهة ملهاش حل (عشان نثبت إن الكود بيكتشف إن مفيش طريق ومبيعلقش)
    "no_solution": [
        [0, 1, 0, 1, 0, 0, 0],
        [0, 1, 0, 1, 1, 1, 0],
        [0, 0, 0, 1, 0, 0, 0],
        [0, 1, 1, 1, 0, 1, 1],
        [0, 0, 0, 1, 0, 0, 0],
        [0, 1, 0, 1, 1, 1, 0],
        [0, 0, 0, 1, 0, 0, 0],
    ],
}


# =============================================================================
# 2. قلب الخوارزمية: دالة solve_maze (بدون متغيرات Global)
# =============================================================================
def solve_maze(maze, start=None, end=None):
    """
    تحل أي متاهة باستخدام Recursion & Backtracking.
    كل المتغيرات (visited, dead_ends, path, steps) موجودة جوا الدالة
    عشان نقدر نشغّل أكتر من متاهة ورا بعض من غير ما البيانات القديمة تتداخل.
    """
    rows = len(maze)
    cols = len(maze[0])

    # تحديد نقطة البداية (أعلى الشمال) ونقطة النهاية (أسفل اليمين) لو متبعتوش
    if start is None:
        start = (0, 0)
    if end is None:
        end = (rows - 1, cols - 1)

    # تجهيز هياكل البيانات الخاصة بالمتاهة الحالية فقط
    visited = set()     # الخلايا اللي زرناها عشان منلفش في دايرة (Infinite Loop)
    dead_ends = set()   # الخلايا اللي جربناها وطلعت طرق مسدودة
    path = []           # المسار الحالي (Stack) اللي ماشيين فيه دلوقتي
    steps = []          # سجل كل خطوة ('visit' أو 'backtrack') لعرض الأنيميشن

    def solve_backtrack(r, c):
        """الدالة التكرارية (Recursive) اللي بتمشي بالـ 5 خطوات الأساسية."""

        # الخطوة 1: شروط التوقف (Base Cases)
        # لو خرجنا بره حدود المتاهة -> ارجع False
        if not (0 <= r < rows and 0 <= c < cols):
            return False
        # لو الخلية حائط (1) أو زرناها قبل كده -> ارجع False
        if maze[r][c] == 1 or (r, c) in visited:
            return False

        # الخطوة 2: الاختيار (Choose)
        # نعلّم على الخلية إنها اتزارت ونضيفها للمسار الحالي
        visited.add((r, c))
        path.append((r, c))
        steps.append(("visit", r, c))

        # الخطوة 3: التأكد من الهدف (Goal Check)
        # لو وصلنا للنهاية، نرجّع True ونوقف البحث
        if (r, c) == end:
            return True

        # الخطوة 4: استكشاف الجيران (Explore - Recursion)
        # بنجرب الـ 4 اتجاهات بالترتيب: تحت، يمين، فوق، شمال
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        for dr, dc in directions:
            if solve_backtrack(r + dr, c + dc):
                return True  # لقينا طريق للهدف!

        # الخطوة 5: التراجع (Backtrack)
        # لو الأربعة اتجاهات مقفولين، الخلية دي طريق مسدود:
        # نشيلها من المسار الصح بـ pop() ونضيفها للـ dead_ends
        dead_ends.add(path.pop())
        steps.append(("backtrack", r, c))
        return False

    # تشغيل الخوارزمية بدايةً من نقطة البداية
    found = solve_backtrack(start[0], start[1])

    # إرجاع النتيجة كاملة مع الإحصائيات
    return {
        "found": found,
        "path": path,
        "visited": visited,
        "dead_ends": dead_ends,
        "steps": steps,
        "start": start,
        "end": end,
        "stats": {
            "visited_count": len(visited),
            "backtrack_count": len(dead_ends),
            "path_length": max(0, len(path) - 1) if found else 0,
        },
    }


# =============================================================================
# 3. مولّد متاهات عشوائي (Bonus: Random Maze Generator)
# =============================================================================
def generate_random_maze(size=7, wall_prob=0.28, ensure_solvable=True, seed=None):
    """
    توليد متاهة عشوائية بمقاس size × size.
    - دايمًا بتسيب نقطة البداية (0,0) والنهاية (size-1, size-1) مفتوحين.
    - لو ensure_solvable=True بتحاول لحد 50 مرة تجيب متاهة ليها حل (ويُفضّل فيها Backtracking).
    """
    rng = random.Random(seed)
    fallback_solvable = None

    for _ in range(50):
        maze = [
            [1 if rng.random() < wall_prob else 0 for _ in range(size)]
            for _ in range(size)
        ]
        maze[0][0] = 0
        maze[size - 1][size - 1] = 0

        if not ensure_solvable:
            return maze

        result = solve_maze(maze)
        if result["found"]:
            if result["stats"]["backtrack_count"] > 0:
                return maze  # متاهة عشوائية ممتازة فيها حل وتراجع
            if fallback_solvable is None:
                fallback_solvable = maze

    if fallback_solvable is not None:
        return fallback_solvable

    # لو مفيش حظ بعد 50 محاولة، نرجع المتاهة الافتراضية المضمونة
    return [row[:] for row in PRESET_MAZES["backtracking_demo"]]


# =============================================================================
# 4. دوال الرسم والأنيميشن (Visualization with Legend & Live Counters)
# =============================================================================
def draw_frame(
    maze,
    start,
    end,
    curr_visited,
    curr_dead,
    final_path=None,
    title="",
    stats_text="",
):
    """ترسم فريم واحد من المتاهة مع مفتاح الألوان (Legend) والعدادات فوق الرسمة."""
    import numpy as np
    import matplotlib.pyplot as plt
    import matplotlib.patches as mpatches
    from IPython.display import clear_output

    rows = len(maze)
    cols = len(maze[0])

    # مصفوفة ألوان RGB (أبيض في البداية للطرق المفتوحة)
    img = np.ones((rows, cols, 3), dtype=float)

    # 1. الحوائط (أسود غامق)
    for r in range(rows):
        for c in range(cols):
            if maze[r][c] == 1:
                img[r, c] = [0.12, 0.14, 0.18]

    # 2. الخلايا المستكشفة (أصفر فاتح)
    for r, c in curr_visited:
        img[r, c] = [1.0, 0.93, 0.55]

    # 3. الطرق المسدودة / التراجع (رمادي)
    for r, c in curr_dead:
        img[r, c] = [0.78, 0.80, 0.84]

    # 4. المسار النهائي الصحيح (أزرق سماوي)
    if final_path:
        for r, c in final_path:
            img[r, c] = [0.35, 0.76, 0.98]

    # 5. نقطة البداية (أخضر) ونقطة النهاية (أحمر)
    img[start] = [0.13, 0.77, 0.37]
    img[end] = [0.94, 0.27, 0.27]

    # مسح الفريم القديم عشان الأنيميشن يكون سلس في Google Colab
    clear_output(wait=True)
    fig, ax = plt.subplots(figsize=(6.0, 6.2))
    ax.imshow(img, interpolation="nearest")

    # رسم خطوط شبكة خفيفة بين الخلايا عشان الرؤية تكون أوضح
    ax.set_xticks([x - 0.5 for x in range(cols + 1)], minor=True)
    ax.set_yticks([y - 0.5 for y in range(rows + 1)], minor=True)
    ax.grid(which="minor", color="#cbd5e1", linestyle="-", linewidth=0.8)
    ax.tick_params(which="both", bottom=False, left=False, labelbottom=False, labelleft=False)

    # كتابة العنوان والعدادات فوق الرسمة
    full_title = f"{title}\n{stats_text}" if stats_text else title
    ax.set_title(full_title, fontsize=11, fontweight="bold", pad=12)

    # إضافة مفتاح الألوان (Legend) أسفل الرسمة
    legend_items = [
        mpatches.Patch(color=[0.13, 0.77, 0.37], label="Start"),
        mpatches.Patch(color=[0.94, 0.27, 0.27], label="End"),
        mpatches.Patch(color=[0.12, 0.14, 0.18], label="Wall"),
        mpatches.Patch(color=[1.0, 0.93, 0.55], label="Visited"),
        mpatches.Patch(color=[0.78, 0.80, 0.84], label="Backtrack"),
        mpatches.Patch(color=[0.35, 0.76, 0.98], label="Final Path"),
    ]
    ax.legend(
        handles=legend_items,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.04),
        ncol=3,
        frameon=True,
        fontsize=9,
    )

    plt.tight_layout()
    plt.show()


def print_summary(name, result):
    """طباعة ملخص مقارنة واضح للمناقشة بعد انتهاء الأنيميشن."""
    stats = result["stats"]
    status = "Solved (تم إيجاد مسار)" if result["found"] else "No Solution (لا يوجد مسار)"
    print("=" * 55)
    print(f"Scenario      : {name}")
    print(f"Status        : {status}")
    print(f"Visited Cells : {stats['visited_count']} cells")
    print(f"Backtracks    : {stats['backtrack_count']} dead-ends")
    print(f"Final Path    : {stats['path_length']} steps")
    print("=" * 55)


def animate_solution(maze, delay_sec=0.18, name="Maze"):
    """تشغّل الحل، تعرض الخطوات كأنيميشن، وتطبع الملخص في الآخر."""
    result = solve_maze(maze)
    start = result["start"]
    end = result["end"]

    anim_visited = set()
    anim_dead = set()
    backtrack_count = 0

    for action, r, c in result["steps"]:
        if action == "visit":
            anim_visited.add((r, c))
            step_label = f"{name} | Explore: ({r}, {c})"
        else:
            anim_dead.add((r, c))
            backtrack_count += 1
            step_label = f"{name} | Backtrack: ({r}, {c})"

        # عدّاد المسار الحالي = عدد الخلايا اللي اتزارت ومطلعتش مسدودة
        curr_path_len = max(0, len(anim_visited) - len(anim_dead) - 1)
        stats_line = (
            f"Visited: {len(anim_visited)} | "
            f"Backtracks: {backtrack_count} | "
            f"Current Path: {curr_path_len}"
        )

        draw_frame(
            maze,
            start,
            end,
            anim_visited,
            anim_dead,
            title=step_label,
            stats_text=stats_line,
        )
        time.sleep(delay_sec)

    # رسم الفريم النهائي بالنتيجة الكاملة
    stats = result["stats"]
    final_stats_line = (
        f"Visited: {stats['visited_count']} | "
        f"Backtracks: {stats['backtrack_count']} | "
        f"Final Path: {stats['path_length']} steps"
    )

    if result["found"]:
        draw_frame(
            maze,
            start,
            end,
            anim_visited,
            anim_dead,
            final_path=set(result["path"]),
            title=f"{name} | Solved!",
            stats_text=final_stats_line,
        )
    else:
        draw_frame(
            maze,
            start,
            end,
            anim_visited,
            anim_dead,
            title=f"{name} | No valid path found!",
            stats_text=final_stats_line,
        )

    print_summary(name, result)
    return result


# =============================================================================
# 5. تشغيل سريع لو الملف اتنفذ مباشرة
# =============================================================================
if __name__ == "__main__":
    for scenario_name, grid in PRESET_MAZES.items():
        res = solve_maze(grid)
        print_summary(scenario_name, res)
