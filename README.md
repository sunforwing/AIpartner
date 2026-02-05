# AI Partner (AI 伴侣)

AI Partner 是一个模拟移动端体验的智能聊天应用。用户可以通过精心设计的手机仿真界面，与 AI 伙伴“Youmi”进行自然流畅的对话。该项目旨在提供一种沉浸式的、类似微信/即刻等社交应用的交互体验。

## ✨ 功能特性

- **📱 移动端仿真体验**：
  - 采用 375px 宽度的手机模拟视窗。
  - 包含状态栏、导航栏、底部操作区等完整 UI 细节。
  - 丝滑的页面切换转场动画（列表页 <-> 聊天页）。

- **🤖 智能对话系统**：
  - 集成大语言模型（LLM），提供自然、有温度的回复。
  - 支持流式对话体验（模拟正在输入状态）。
  - 上下文记忆：AI 能记住之前的聊天内容。

- **💬 丰富的交互功能**：
  - **表情发送**：内置 Emoji 键盘面板。
  - **多媒体模拟**：支持发送图片、文件（模拟上传交互）。
  - **更多功能面板**：预留拍摄、视频通话、位置、红包等功能入口。

- **👤 用户系统与详情**：
  - 个人资料页（朋友圈、权限设置等入口）。
  - 对话列表管理（点击进入详情）。
  - 数据本地持久化（基于 LocalStorage）。

## 🛠 技术栈

### Frontend (前端)
- **Framework**: Vue 3 (Composition API)
- **Build Tool**: Vite
- **State Management**: Pinia
- **Styling**: Standard CSS (Flexbox/Grid), Mobile-first responsive utils

### Backend (后端)
- **Framework**: Flask
- **Language**: Python 3.8+
- **API Style**: RESTful API
- **Concurrency**: Asyncio (LLM 调用)

## 🚀 快速开始

### 1. 启动后端服务

您可以选择使用 **Conda** 或 **venv** 来管理环境。

#### 方式一：使用 Conda (推荐)

```bash
cd backend

# 1. 创建并激活环境 (建议 Python 3.10+)
conda create -n aipartner python=3.10 -y
conda activate aipartner

# 2. 安装依赖
pip install -r requirements.txt

# 3. 启动 Flask 服务
python app.py
```

#### 方式二：使用 venv

```bash
cd backend
# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 启动 Flask 服务
python app.py
```

服务将运行在 `http://localhost:5000`

### 2. 启动前端应用

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

访问终端输出的本地地址（通常为 `http://localhost:5173`）即可体验。

## 📂 项目结构

```
AIpartner/
├── frontend/        # Vue 3 前端项目
│   ├── src/
│   │   ├── components/  # 核心组件 (ChatWindow, Input, Sidebar)
│   │   ├── views/       # 页面视图 (ChatView)
│   │   ├── stores/      # Pinia 状态管理
│   │   └── assets/      # 静态资源
│   └── ...
├── backend/         # Flask 后端项目
│   ├── app/
│   │   ├── routes/      # API 路由
│   │   ├── services/    # 业务逻辑 (ChatManager, LLM Client)
│   │   ├── models/      # 数据模型
│   │   └── prompts/     # 系统提示词
│   └── ...
└── README.md
```

---
*Created by Sun Weiyi*
