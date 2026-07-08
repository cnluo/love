import tkinter as tk, random, time, sys, math

hearts, all_wins = [], []
tips = [
  "好好爱自己 💖",
  "好好吃饭 🍚",
  "保持好心情 ☀️",
  "我想你了 💕",
  "顺顺利利 🍀",
  "别熬夜 🌙",
  "天凉了多穿衣服 🧣",
  "多喝热水 ☕",
  "好好休息 😴",
  "记得吃早餐 🥪",
  "别太累了 💪",
  "按时吃饭 ⏰",
  "早点睡 🌜",
  "多走走活动一下 🚶‍♂️",
  "多晒晒太阳 🌞",
  "放轻松 🧘‍♀️",
  "今天也要开心 😄",
  "别给自己太大压力 🍃",
  "别想太多 🌿",
  "对自己好点 💝",
  "开心最重要 🎉",
  "我想见你 👀",
  "有空常联系 📱",
  "梦里见 🌙💤",
  "我在呢 🤗",
  "记得想我 🥰",
  "注意安全 ⚠️",
  "到了说一声 📲",
  "早点回家 🏠",
  "路上小心 🚗",
  "开车慢点 🚦",
  "到家告诉我 🏡",
  "万事胜意 🎊",
  "平安喜乐 🕊️",
  "一切都会好起来的 🌈",
  "顺心如意 🌟",
  "加油 🔥",
  "辛苦了 😌"
]
colors = ["pink", "lightblue", "lightgreen", "lemonchiffon",
          "hotpink", "skyblue"]


def heart_points(n, screen_w, screen_h):
    """生成心形曲线上的 n 个屏幕坐标点"""
    points = []
    for i in range(n):
        t = i / n * 2 * math.pi
        x = 16 * math.sin(t) ** 3
        y = (13 * math.cos(t) - 5 * math.cos(2*t)
             - 2 * math.cos(3*t) - math.cos(4*t))
        sx = int(screen_w / 2 + x * 20 - 50)
        sy = int(screen_h / 2 - y * 20 - 80)
        sx = max(0, min(sx, screen_w - 150))
        sy = max(0, min(sy, screen_h - 60))
        points.append((sx, sy))
    return points


def create_popup(x, y, tip=None):
    """在指定位置创建一个弹窗"""
    win = tk.Toplevel()
    win.geometry(f"150x60+{x}+{y}")
    win.title("提示")
    win.attributes('-topmost', 1)
    text = tip or random.choice(tips)
    bg = random.choice(colors)
    tk.Label(win, text=text, bg=bg,
             font=("微软雅黑", 14), width=20, height=3).pack()
    win.bind('<space>',
             lambda e: [w.destroy() for w in hearts + all_wins] or sys.exit())
    return win


def main():
    root = tk.Tk()
    root.withdraw()
    sw = root.winfo_screenwidth()
    sh = root.winfo_screenheight()

    # ---- 阶段一：爱心绽放 ----
    points = heart_points(100, sw, sh)
    for i, (x, y) in enumerate(points):
        tip = "充实自己" if i == len(points) - 1 else None
        win = create_popup(x, y, tip)
        hearts.append(win)
        root.update()
        time.sleep(0.03)

    time.sleep(1)
    for w in hearts:
        if isinstance(w, tk.Toplevel) and w.winfo_exists():
            w.destroy()

    # ---- 阶段二：满屏暴击 ----
    count = sw // 150 * sh // 40 + 50
    for _ in range(count):
        x = random.randint(0, sw - 150)
        y = random.randint(0, sh - 60)
        win = create_popup(x, y)
        all_wins.append(win)
        root.update()
        time.sleep(0.005)

    time.sleep(10)

    # ---- 阶段三：优雅关闭 ----
    interval = 1.0 / len(all_wins) if all_wins else 0
    for win in all_wins:
        if isinstance(win, tk.Toplevel) and win.winfo_exists():
            win.destroy()
        root.update()
        time.sleep(interval)

    root.mainloop()


if __name__ == "__main__":
    main()
