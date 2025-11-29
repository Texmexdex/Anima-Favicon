# Tex's Animated Favicon Creation Tool and Guide

Welcome to **Tex's Animated Favicon Creation Tool**! This utility streamlines the process of creating animated favicons for your website from video files or animated generations.

## 🚀 Quick Start

1.  **Setup**: Double-click `setup.bat` to install all dependencies (Python, OpenCV, Rembg, etc.).
2.  **Run**: Double-click `run.bat` to launch the GUI.

---

## 🎨 Guide: Creating an Animated Favicon

### Phase 1: Generating the Source (AI Video)
If you don't have a video yet, you can generate one from a static logo or image using free high-quality AI tools like **Meta AI** (Imagine features) or **Google Veo** / **Runway Gen-2** / **Luma Dream Machine**.

1.  **Upload your Image**: Start with a high-quality PNG/JPG of your logo.
2.  **Prompt for Animation**:
    *   *Good:* "Slowly rotating 3D coin", "Pulsing neon light", "Glitch effect", "Slow zoom out".
    *   *Avoid:* Complex scenes, fast jerky movements.
    *   *Tip:* Keep the background solid or contrasting if possible, though our tool handles background removal.
3.  **Download**: Save the result as `.mp4`.

### Phase 2: Processing with Tex's Tool
Open the GUI (`run.bat`) and follow the tabs:

1.  **Tab 1: Extract Frames**:
    *   Select your downloaded `.mp4`.
    *   Set **Output Folder** (e.g., `temp_frames`).
    *   **Interval**: `6` is usually good. Lower (e.g., `2`) = smoother but more files (heavier download). Higher (e.g., `10`) = choppy.
    *   Click **Extract**.

2.  **Tab 2: Remove Background**:
    *   Select the folder from Step 1 (`temp_frames`).
    *   Set **Output Folder** (e.g., `clean_frames`).
    *   Click **Remove Backgrounds**. *Note: This may take a minute.*

3.  **Tab 3: Resize**:
    *   Select the folder from Step 2 (`clean_frames`).
    *   Set **Output Folder** (e.g., `Fav`).
    *   **Size**: `32x32` is standard for favicons. `16x16` is minimal.
    *   Click **Resize**.

You now have a folder (`Fav`) containing numbered images (e.g., `1.png`, `2.png`...).

### Phase 3: Implementing on Your Website

Browsers don't support animated `.png` or `.gif` favicons universally or reliably. The modern standard is to use **JavaScript** to cycle the favicon image.

#### 1. Upload Images
Upload your `Fav` folder (containing `1.png`, `2.png`, etc.) to your website's assets directory (e.g., `/assets/favicon/`).

#### 2. HTML Setup
Add this to your `<head>` tag:
```html
<link id="dynamic-favicon" rel="icon" href="/assets/favicon/1.png" type="image/png">
```

#### 3. JavaScript Animation
Add this script at the bottom of your `<body>` or in your main JS file:

```javascript
(function() {
    const faviconTag = document.getElementById('dynamic-favicon');
    const totalFrames = 37; // CHANGE THIS to your total number of images
    const frameDelay = 100; // Speed in ms (100ms = 10fps)
    const folderPath = '/assets/favicon/'; // Path to your images
    
    let currentFrame = 1;

    setInterval(() => {
        // Update the href
        faviconTag.href = `${folderPath}${currentFrame}.png`;
        
        // Increment frame, loop back to 1 if at end
        currentFrame++;
        if (currentFrame > totalFrames) {
            currentFrame = 1;
        }
    }, frameDelay);
})();
```

### 💡 Tips for Visibility
*   **Contrast is King**: Favicons are tiny. Dark icons on dark browser tabs are invisible. Add a white stroke or glow if needed.
*   **Keep it Simple**: Complex details vanish at 16px. Use bold shapes.
*   **Animation Speed**: 
    *   Too fast (>30fps) = distracting. 
    *   Too slow (<2fps) = looks static. 
    *   **Recommended**: 100ms - 200ms delay (5-10 fps).
