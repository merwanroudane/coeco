# co-eco Documentation

This folder contains the documentation for the **co-eco** Python package, designed to be hosted on GitHub Pages.

## 🌐 Live Documentation

Visit the documentation at: **https://merwanroudane.github.io/coeco/**

## 📁 File Structure

```
docs/
├── index.html          # Main documentation page
├── examples.html       # Interactive examples and visualizations
├── 404.html           # Custom 404 error page
├── _config.yml        # Jekyll configuration for GitHub Pages
└── README.md          # This file
```

## 🚀 Deploying to GitHub Pages

### Option 1: Deploy from `/docs` folder (Recommended)

1. Push the repository to GitHub
2. Go to **Settings → Pages**
3. Under "Source", select **Deploy from a branch**
4. Choose `main` branch and `/docs` folder
5. Click **Save**

Your documentation will be available at `https://yourusername.github.io/coeco/`

### Option 2: Deploy using GitHub Actions

Create `.github/workflows/pages.yml`:

```yaml
name: Deploy to GitHub Pages

on:
  push:
    branches: ["main"]

permissions:
  contents: read
  pages: write
  id-token: write

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Setup Pages
        uses: actions/configure-pages@v4
      - name: Upload artifact
        uses: actions/upload-pages-artifact@v3
        with:
          path: './docs'
      - name: Deploy to GitHub Pages
        uses: actions/deploy-pages@v4
```

## 📖 Documentation Contents

### Main Page (`index.html`)

1. **Overview & Motivation** - What the package does and why
2. **Installation Guide** - How to install the package
3. **Economic Theory** - Beginner-friendly explanations of cointegration, structural breaks, cobreaking, and cotrending
4. **Mathematical Framework** - Complete mathematical details with step-by-step explanations
5. **Quick Start Tutorial** - Code examples to get started
6. **Complete API Reference** - All functions, classes, and parameters
7. **Results Interpretation Guide** - How to interpret test outputs
8. **US Budget Example** - Replicating the paper's empirical application
9. **Critical Values Tables** - Reference tables for all test specifications
10. **Citation & References** - How to cite the package and paper

### Interactive Examples (`examples.html`)

- **Cointegration Visualization** - See how cointegrated series behave
- **Structural Break Demo** - Understand level shifts and trend breaks
- **US Budget Data Explorer** - Examine the actual dataset
- **Critical Values Calculator** - Look up critical values interactively
- **Decision Flowchart** - Visual guide to interpreting results

## 🎨 Design Features

- **Golden theme** - Warm, professional color palette
- **Beginner-friendly** - All math explained step-by-step
- **Interactive charts** - Using Chart.js
- **MathJax rendering** - Beautiful mathematical formulas
- **Syntax highlighting** - Using highlight.js
- **Responsive design** - Works on mobile and desktop
- **Copy-to-clipboard** - Easy code copying

## 🛠️ Local Development

To preview the documentation locally:

```bash
# Using Python
cd docs
python -m http.server 8000
# Open http://localhost:8000

# Using Node.js
npx serve docs
# Open http://localhost:3000
```

## 📝 Customization

### Colors

Edit the CSS variables in `index.html`:

```css
:root {
    --gold-dark: #8b6914;
    --gold-primary: #c4a035;
    --gold-light: #e8d48b;
    --gold-pale: #f5ecc7;
    /* ... */
}
```

### Adding Pages

1. Create new HTML file in `docs/`
2. Copy the header/footer from `index.html`
3. Add navigation link in both pages

## 📄 License

MIT License - see main repository for details.

## 👤 Author

**Dr. Merwan Roudane**  
📧 merwanroudane920@gmail.com  
🐙 [GitHub](https://github.com/merwanroudane)
