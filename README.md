# 💖 Love - 暖心弹窗小程序

一个基于 Python tkinter 的桌面小工具，内置 300 条暖心提示语。运行后会在屏幕上依次绽放爱心形状的弹窗，随后满屏随机弹出暖心提示语并像星星一样持续闪烁，直到按下空格键退出。适合发给在乎的人，传递关心与温暖。

## ✨ 效果演示

程序运行分为三个阶段：

1. **爱心绽放** — 100 个弹窗沿心形曲线依次出现，组成一颗爱心
2. **满屏暴击** — 大量暖心提示语弹窗铺满整个屏幕
3. **星光闪烁** — 随机隐藏并恢复部分弹窗，持续呈现错落的闪烁效果

## 🚀 快速开始

### 方式一：直接运行 exe（推荐）

双击 `dist/warm_tips.exe` 即可运行，无需安装 Python 或任何依赖。

> exe 已使用 PyInstaller 打包，内置完整 Python 运行环境，可在任意 Windows 电脑上独立运行。

### 方式二：源码运行

需要 Python 3.6+ 环境（仅使用标准库，无需额外安装第三方包）。

```bash
python love.py
```

## ⌨️ 操作说明

| 操作 | 说明 |
|------|------|
| **空格键** | 在爱心绽放、满屏暴击和星光闪烁任意阶段，立即关闭全部弹窗并退出程序 |
| 无操作 | 满屏弹窗持续随机闪烁，程序不会自动退出 |

## 🛠️ 自行打包 exe

如需重新打包或修改后打包，执行以下命令：

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --clean --name warm_tips love.py
```

生成的 exe 位于 `dist/warm_tips.exe`。

参数说明：

- `--onefile`：打包为单个 exe 文件
- `--windowed`：运行时不显示控制台窗口
- `--clean`：清理临时构建文件
- `--name warm_tips`：使用独立的程序名，避免被 Windows 误匹配为同名游戏

## 📁 项目结构

```
love/
├── love.py        # 源代码
├── love.spec      # PyInstaller 构建配置
├── build/         # 构建临时目录（可删除）
├── dist/
│   └── warm_tips.exe # 打包好的可执行文件（可直接双击运行）
└── README.md      # 说明文档
```

## 💡 自定义

打开 `love.py`，可修改以下内容来自定义你的专属版本：

- **`tips` 列表**：内置 300 条短句，可继续添加或替换为你想说的话
- **`colors` 列表**：更改弹窗背景颜色
- **`flicker_fullscreen()`**：调整每次随机闪烁的弹窗数量及闪烁间隔

## 📌 注意事项

- 仅支持 **Windows** 系统
- 运行时弹窗较多，建议在桌面环境下使用
- 空格键仅由本程序的弹窗监听，不读取其他软件中的按键，也不依赖 Xbox Game Bar
- 请运行 `dist/warm_tips.exe`；旧的 `love/love.exe` 名称组合可能被 Windows 误识别为游戏并触发 `ms-gamingoverlay` 系统提示
- 如遇杀毒软件误报，请添加信任/白名单（PyInstaller 打包的 exe 偶有此类情况）
