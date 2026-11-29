module.exports = {
  content: ["_site/**/*.html", "_site/**/*.js"],
  css: ["_site/assets/css/*.css"],
  output: "_site/assets/css/",
  skippedContentGlobs: ["_site/assets/**/*.html"],
  // The CV section list is built in the browser, so its anchor names (used by
  // the per-section icon rules) never appear in the static HTML.
  safelist: { greedy: [/toc-sidebar/] },
};
