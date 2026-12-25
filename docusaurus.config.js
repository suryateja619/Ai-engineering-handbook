import {themes as prismThemes} from 'prism-react-renderer';

export default {
  title: 'AI Engineering Academy',
  tagline: 'From LLM fundamentals to production agentic systems',
  url: process.env.SITE_URL || 'http://localhost:3000',
  baseUrl: process.env.SITE_BASE_URL || '/',
  favicon: 'img/academy.svg',
  organizationName: 'suryateja619',
  projectName: 'Ai-engineering-handbook',
  trailingSlash: true,
  onBrokenLinks: 'throw',
  markdown: {mermaid: true},
  themes: ['@docusaurus/theme-mermaid', ['@easyops-cn/docusaurus-search-local', {
    hashed: true,
    indexBlog: false,
    indexPages: false,
    docsRouteBasePath: '/docs',
    highlightSearchTermsOnTargetPage: true,
  }]],
  presets: [['classic', {
    docs: {sidebarPath: './sidebars.js', editUrl: 'https://github.com/suryateja619/Ai-engineering-handbook/edit/main/'},
    blog: false,
    theme: {customCss: './src/css/custom.css'},
  }]],
  themeConfig: {
    navbar: {
      title: 'AI Engineering Academy',
      logo: {alt: '', src: 'img/academy.svg'},
      items: [
        {to: '/docs/roadmap', label: 'Handbook', position: 'left'},
        {to: '/docs/glossary', label: 'Glossary', position: 'left'},
        {href: 'https://github.com/suryateja619/Ai-engineering-handbook', label: 'GitHub', position: 'right'},
      ],
    },
    colorMode: {defaultMode: 'light', respectPrefersColorScheme: true},
    prism: {theme: prismThemes.github, darkTheme: prismThemes.dracula, additionalLanguages: ['go', 'python', 'bash']},
    mermaid: {theme: {light: 'neutral', dark: 'dark'}},
    footer: {style: 'dark', copyright: 'AI Engineering Academy · Personal handbook'},
  },
};
