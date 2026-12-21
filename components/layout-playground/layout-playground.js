const DISPLAY_MODES = Object.freeze({
  grid: {
    label: "Grid",
    description: "Grid distribui os elementos em linhas e colunas. A quantidade de colunas acompanha a largura disponível.",
    css: `.demo {
  display: grid;
  grid-template-columns: repeat(
    auto-fit,
    minmax(min(100%, 8rem), 1fr)
  );
  gap: 0.75rem;
}`
  },
  flex: {
    label: "Flex",
    description: "Flex organiza os elementos em um eixo principal. Com flex-wrap, os itens passam para a linha seguinte quando falta espaço.",
    css: `.demo {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem;
}

.demo__item {
  flex: 1 1 13rem;
}`
  },
  "inline-flex": {
    label: "Inline-flex",
    description: "Inline-flex mantém a distribuição flexível dos itens, mas o contêiner participa do texto ao redor como um elemento inline.",
    css: `.demo {
  display: inline-flex;
  flex-wrap: wrap;
  max-width: 100%;
  gap: 0.75rem;
  vertical-align: middle;
}

.demo__item {
  flex: 0 1 8rem;
}`
  }
});

const SAMPLE_ITEMS = [
  ["01", "Estrutura"],
  ["02", "Conteúdo"],
  ["03", "Navegação"],
  ["04", "Ações"],
  ["05", "Detalhes"],
  ["06", "Suporte"]
];

class LayoutPlayground extends HTMLElement {
  connectedCallback() {
    if (this.dataset.initialized === "true") return;

    const items = SAMPLE_ITEMS.map(([number, label]) => `
      <span class="layout-playground__item">
        <small>ITEM ${number}</small>
        <strong>${label}</strong>
      </span>
    `).join("");

    this.innerHTML = `
      <section class="layout-playground__panel" aria-label="Demonstração interativa de display CSS">
        <header class="layout-playground__header">
          <div>
            <span class="layout-playground__eyebrow">EXPERIMENTE</span>
            <h3>Compare os tipos de display</h3>
            <p>Selecione uma opção para alterar a prévia e ver o CSS correspondente.</p>
          </div>
          <span class="layout-playground__live"><span></span> PRÉVIA AO VIVO</span>
        </header>

        <div class="layout-playground__controls" role="group" aria-label="Selecionar tipo de display">
          <button type="button" data-layout-mode="grid" aria-pressed="true">Grid</button>
          <button type="button" data-layout-mode="flex" aria-pressed="false">Flex</button>
          <button type="button" data-layout-mode="inline-flex" aria-pressed="false">Inline-flex</button>
        </div>

        <div class="layout-playground__stage">
          <span class="layout-playground__stage-label">ÁREA DE DEMONSTRAÇÃO</span>
          <div class="layout-playground__context">
            <span>Este é o conteúdo antes do contêiner,</span>
            <span class="layout-playground__preview" data-layout-preview aria-label="Prévia dos seis elementos">${items}</span>
            <span>e este texto vem depois dele.</span>
          </div>
        </div>

        <p class="layout-playground__description" data-layout-description aria-live="polite">${DISPLAY_MODES.grid.description}</p>

        <div class="layout-playground__code">
          <div class="layout-playground__code-head">
            <span>CSS APLICADO</span>
            <span data-layout-code-label>display: grid</span>
          </div>
          <pre><code data-layout-code></code></pre>
        </div>
      </section>
    `;

    this.dataset.initialized = "true";
    this.addEventListener("click", this.handleSelection);
    this.setMode("grid");
  }

  disconnectedCallback() {
    this.removeEventListener("click", this.handleSelection);
  }

  handleSelection = (event) => {
    const button = event.target.closest("button[data-layout-mode]");
    if (!button || !this.contains(button)) return;
    this.setMode(button.dataset.layoutMode);
  };

  setMode(mode) {
    const selected = DISPLAY_MODES[mode];
    if (!selected) return;

    this.dataset.mode = mode;

    const preview = this.querySelector("[data-layout-preview]");
    const description = this.querySelector("[data-layout-description]");
    const code = this.querySelector("[data-layout-code]");
    const codeLabel = this.querySelector("[data-layout-code-label]");

    if (!preview || !description || !code || !codeLabel) return;

    preview.dataset.layoutMode = mode;
    description.textContent = selected.description;
    code.textContent = selected.css;
    codeLabel.textContent = `display: ${mode}`;

    this.querySelectorAll("button[data-layout-mode]").forEach((button) => {
      button.setAttribute("aria-pressed", String(button.dataset.layoutMode === mode));
    });
  }
}

if (!customElements.get("layout-playground")) {
  customElements.define("layout-playground", LayoutPlayground);
}
