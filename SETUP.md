# Deployment Guide — PradipLalpura GitHub Profile

Your dual-theme animated GitHub profile repository is ready inside this folder.

## 1. Create the Special Profile Repository on GitHub
1. Go to [https://github.com/new](https://github.com/new) while signed in as **PradipLalpura**.
2. Set **Repository name** to **`PradipLalpura`** (must match your exact username).
3. Set visibility to **Public** and click **Create repository**.

## 2. Push This Folder to GitHub
Run these commands inside `C:\Users\Admin\.gemini\antigravity\scratch\PradipLalpura`:

```bash
git init
git add .
git commit -m "feat: launch dual-theme animated profile README"
git branch -M main
git remote add origin https://github.com/PradipLalpura/PradipLalpura.git
git push -u origin main
```

All 16 dual-theme custom SVGs in `./assets/` render immediately on both Light and Dark GitHub modes.

## 3. Trigger the Contribution Workflows Once
1. In **Settings → Actions → General → Workflow permissions**, confirm **Read and write permissions** is enabled.
2. Open the **Actions** tab and run each workflow once via **Run workflow**:
   - **Generate Contribution Snake** (`snake.yml`)
   - **Generate 3D Contribution Graph** (`profile-3d.yml`)
   - **Update GitHub Telemetry SVGs** (`telemetry.yml`)
3. After the initial run, all three refresh automatically on schedule every day.

## 4. Enable Issues for Interactive Guestbook & Collaboration Links
In **Settings → General → Features**, ensure **Issues** is checked so the **Open Console Note** / **Sign Guestbook** links open directly to pre-filled forms.
