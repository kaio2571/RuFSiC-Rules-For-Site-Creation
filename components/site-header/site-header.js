import { navigationItems, homeRoute } from "../../modules/navigation/routes.js";

const brandMarkUrl = new URL("../../assets/images/brand/rufsic-logo.png", import.meta.url).href;

class SiteHeader extends HTMLElement {
  connectedCallback() {
    const current = this.getAttribute("current") || "";
    const links = navigationItems.map((item) => {
      const active = item.id === current;
      return `<a class="site-nav__link" href="${item.href}"${active ? ' aria-current="page"' : ""}>${item.label}</a>`;
    }).join("");

    this.innerHTML = `
      <header class="site-header">
        <div class="site-header__inner">
          <a class="site-brand" href="${homeRoute.href}" aria-label="RuFSiC — Página inicial">
            <img class="site-brand__mark" src="${brandMarkUrl}" alt="" width="46" height="42" decoding="async">
            <span>
              <span class="site-brand__name">RuFSiC</span>
              <span class="site-brand__subtitle">Rules For Site Creation</span>
            </span>
          </a>
          <nav class="site-nav" aria-label="Navegação principal">${links}</nav>
        </div>
      </header>
    `;
  }
}

if (!customElements.get("site-header")) {
  customElements.define("site-header", SiteHeader);
}
