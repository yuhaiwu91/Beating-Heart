# 跳动的爱心 ❤️

一个使用 React + Vite + Tailwind CSS 构建的心跳动画网页应用。

## 特性

- ❤️ 使用参数方程绘制的爱心图形
- 🎨 由内向外的红色渐变效果
- 💓 每 0.5 秒跳动一次的动画
- ✨ 同频跳动的文字效果
- 🚀 优化的性能和流畅的动画

## 技术栈

- React 18
- Vite 6
- Tailwind CSS 3
- SVG 动画

## 本地开发

```bash
# 安装依赖（如果需要）
npm install

# 启动开发服务器
npm run dev

# 构建生产版本
npm run build

# 预览生产构建
npm run preview
```

## 部署到 Vercel

1. 将项目推送到 GitHub
2. 在 Vercel 中导入项目
3. Vercel 会自动检测 Vite 项目并进行部署

或使用 Vercel CLI：

```bash
npm i -g vercel
vercel
```

## 项目结构

```
Beating-Heart/
├── src/
│   ├── components/
│   │   └── BeatingHeart.jsx  # 心跳动画组件
│   ├── App.jsx                # 主应用组件
│   ├── main.jsx               # 入口文件
│   └── index.css              # 全局样式
├── index.html                 # HTML 模板
├── package.json               # 项目配置
├── vite.config.js             # Vite 配置
├── tailwind.config.js         # Tailwind 配置
└── vercel.json                # Vercel 部署配置
```

## 原始版本

本项目改编自 Python + Tkinter 版本的心跳动画（Beating-Heart.py）。

## License

MIT
