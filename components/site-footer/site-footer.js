class SiteFooter extends HTMLElement {
  connectedCallback() {
    this.innerHTML = `<footer class="site-footer"><p>RuFSiC · Rules For Site Creation</p></footer>`;
  }
}
if (!customElements.get("site-footer")) customElements.define("site-footer", SiteFooter);
