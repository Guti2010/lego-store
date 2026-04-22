import { useEffect, useMemo, useState } from "react";

import {
  createProduct,
  getAdminSession,
  getProduct,
  getProductOptions,
  listProducts,
  loginAdmin,
  logoutAdmin,
  reindexCatalog,
  updateProduct,
  updateProductStatus,
} from "../services/adminApi";

const EMPTY_FORM = {
  set_id: "",
  name: "",
  year: "",
  theme: "",
  subtheme: "",
  theme_group: "",
  category: "",
  pieces: "",
  minifigs: "",
  agerange_min: "",
  age_group_label: "",
  us_retail_price: "",
  image_url: "",
  difficulty: "",
  stock: "",
  available: true,
  description: "",
  is_active: true,
};

const NUMBER_FIELDS = new Set(["year", "pieces", "minifigs", "agerange_min", "us_retail_price", "stock"]);

const PRODUCT_TEMPLATES = [
  {
    label: "Flores decorativas",
    helper: "Botanicals 18+",
    product: {
      set_id: "10328-1",
      name: "Bouquet of Roses",
      year: "2024",
      theme: "Icons",
      subtheme: "Botanical Collection",
      theme_group: "Model making",
      category: "Normal",
      pieces: "822",
      minifigs: "",
      agerange_min: "18",
      age_group_label: "adult",
      us_retail_price: "59.99",
      image_url: "https://images.brickset.com/sets/images/10328-1.jpg",
      difficulty: "advanced",
      stock: "4",
      available: true,
      description:
        "Bouquet of Roses es un set LEGO Icons de la Botanical Collection para adultos, pensado como pieza decorativa y de exhibicion con doce rosas construibles.",
      is_active: true,
    },
  },
  {
    label: "Star Wars barato",
    helper: "Microfighter 6+",
    product: {
      set_id: "75391-1",
      name: "Captain Rex Y-Wing Microfighter",
      year: "2024",
      theme: "Star Wars",
      subtheme: "Microfighters",
      theme_group: "Licensed",
      category: "Normal",
      pieces: "99",
      minifigs: "1",
      agerange_min: "6",
      age_group_label: "kid",
      us_retail_price: "12.99",
      image_url: "https://images.brickset.com/sets/images/75391-1.jpg",
      difficulty: "beginner",
      stock: "10",
      available: true,
      description:
        "Captain Rex Y-Wing Microfighter es un set pequeno de Star Wars con una nave compacta, un minifigure de Captain Rex y construccion rapida para juego.",
      is_active: true,
    },
  },
  {
    label: "Technic adulto",
    helper: "Formula 1 18+",
    product: {
      set_id: "42171-1",
      name: "Mercedes-AMG F1 W14 E Performance",
      year: "2024",
      theme: "Technic",
      subtheme: "Formula 1",
      theme_group: "Technical",
      category: "Normal",
      pieces: "1643",
      minifigs: "",
      agerange_min: "18",
      age_group_label: "adult",
      us_retail_price: "219.99",
      image_url: "https://images.brickset.com/sets/images/42171-1.jpg",
      difficulty: "expert",
      stock: "3",
      available: true,
      description:
        "Mercedes-AMG F1 W14 E Performance es un set LEGO Technic para adultos, ideal para fans de autos, Formula 1 y construcciones mecanicas de exhibicion.",
      is_active: true,
    },
  },
  {
    label: "Arquitectura display",
    helper: "Landmark 18+",
    product: {
      set_id: "21061-1",
      name: "Notre-Dame de Paris",
      year: "2024",
      theme: "Architecture",
      subtheme: "Landmark Series",
      theme_group: "Model making",
      category: "Normal",
      pieces: "4383",
      minifigs: "",
      agerange_min: "18",
      age_group_label: "adult",
      us_retail_price: "229.99",
      image_url: "https://images.brickset.com/sets/images/21061-1.jpg",
      difficulty: "expert",
      stock: "2",
      available: true,
      description:
        "Notre-Dame de Paris es un set LEGO Architecture para adultos, disenado como pieza historica de exhibicion y coleccion para amantes de arquitectura.",
      is_active: true,
    },
  },
  {
    label: "Nino pequeno",
    helper: "DUPLO 1.5+",
    product: {
      set_id: "10439-1",
      name: "Cars and Trucks Brick Box",
      year: "2024",
      theme: "DUPLO",
      subtheme: "Brick Box",
      theme_group: "Preschool",
      category: "Normal",
      pieces: "80",
      minifigs: "2",
      agerange_min: "1.5",
      age_group_label: "toddler",
      us_retail_price: "49.99",
      image_url: "https://images.brickset.com/sets/images/10439-1.jpg",
      difficulty: "beginner",
      stock: "6",
      available: true,
      description:
        "Cars and Trucks Brick Box es un set LEGO DUPLO para ninos pequenos, con piezas grandes, vehiculos simples y construccion creativa preescolar.",
      is_active: true,
    },
  },
];

function productToForm(product = {}) {
  return {
    ...EMPTY_FORM,
    ...Object.fromEntries(
      Object.keys(EMPTY_FORM).map((key) => {
        const value = product[key];
        if (value === null || value === undefined) return [key, EMPTY_FORM[key]];
        if (typeof EMPTY_FORM[key] === "boolean") return [key, Boolean(value)];
        return [key, String(value)];
      })
    ),
  };
}

function formToPayload(form, isEditing) {
  const payload = {};

  for (const [key, value] of Object.entries(form)) {
    if (key === "set_id" && isEditing) continue;

    if (typeof value === "boolean") {
      payload[key] = value;
      continue;
    }

    if (NUMBER_FIELDS.has(key)) {
      payload[key] = value === "" ? null : Number(value);
      continue;
    }

    payload[key] = value.trim() || null;
  }

  const pieces = payload.pieces;
  const price = payload.us_retail_price;
  payload.has_valid_pieces = typeof pieces === "number" && pieces > 0;
  payload.has_valid_price = typeof price === "number" && price > 0;
  return payload;
}

function AdminPage() {
  const [filters, setFilters] = useState({
    search: "",
    theme: "",
    category: "",
    isActive: "",
    limit: 25,
    offset: 0,
  });
  const [products, setProducts] = useState([]);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(false);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");
  const [formOpen, setFormOpen] = useState(false);
  const [formMode, setFormMode] = useState("create");
  const [form, setForm] = useState(EMPTY_FORM);
  const [existingTemplateSetIds, setExistingTemplateSetIds] = useState(new Set());
  const [templatesChecking, setTemplatesChecking] = useState(false);
  const [options, setOptions] = useState({ themes: [], categories: [] });
  const [authLoading, setAuthLoading] = useState(true);
  const [adminUser, setAdminUser] = useState(null);
  const [loginForm, setLoginForm] = useState({ email: "", password: "" });
  const [loginError, setLoginError] = useState("");

  const pageNumber = useMemo(() => Math.floor(filters.offset / filters.limit) + 1, [filters.limit, filters.offset]);
  const totalPages = useMemo(() => Math.max(Math.ceil(total / filters.limit), 1), [filters.limit, total]);

  async function loadProducts(nextFilters = filters) {
    setLoading(true);
    setError("");
    try {
      const response = await listProducts(nextFilters);
      setProducts(response.items || []);
      setTotal(response.total || 0);
    } catch (requestError) {
      setError(requestError.message || "No se pudieron cargar productos.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    checkSession();
  }, []);

  async function loadAdminData(nextFilters = filters) {
    await Promise.all([loadProducts(nextFilters), loadOptions()]);
  }

  async function checkSession() {
    setAuthLoading(true);
    setLoginError("");
    try {
      const session = await getAdminSession();
      setAdminUser(session);
      await loadAdminData();
    } catch (requestError) {
      if (requestError.status === 401) {
        setAdminUser(null);
      } else {
        setLoginError(requestError.message || "No se pudo validar la sesion admin.");
      }
    } finally {
      setAuthLoading(false);
    }
  }

  async function loadOptions() {
    try {
      const response = await getProductOptions();
      setOptions({
        themes: response.themes || [],
        categories: response.categories || [],
      });
    } catch (requestError) {
      setError(requestError.message || "No se pudieron cargar opciones de filtros.");
    }
  }

  async function handleLogin(event) {
    event.preventDefault();
    setAuthLoading(true);
    setLoginError("");
    try {
      const session = await loginAdmin(loginForm);
      setAdminUser(session);
      await loadAdminData();
    } catch (requestError) {
      setLoginError(requestError.message || "Credenciales invalidas.");
      setAdminUser(null);
    } finally {
      setAuthLoading(false);
    }
  }

  async function handleLogout() {
    setSaving(true);
    setError("");
    setNotice("");
    try {
      await logoutAdmin();
      setAdminUser(null);
      setProducts([]);
      setTotal(0);
      setLoginForm({ email: adminUser?.email || "", password: "" });
    } catch (requestError) {
      setError(requestError.message || "No se pudo cerrar sesion.");
    } finally {
      setSaving(false);
    }
  }

  function updateFilter(key, value) {
    setFilters((current) => ({
      ...current,
      [key]: value,
      offset: key === "offset" ? value : 0,
    }));
  }

  async function handleApplyFilters(event) {
    event.preventDefault();
    await loadProducts({ ...filters, offset: 0 });
  }

  function openCreateForm() {
    setFormMode("create");
    setForm(EMPTY_FORM);
    setExistingTemplateSetIds(new Set());
    setFormOpen(true);
    setError("");
    setNotice("");
    checkTemplateAvailability();
  }

  async function checkTemplateAvailability() {
    setTemplatesChecking(true);
    try {
      const checks = await Promise.all(
        PRODUCT_TEMPLATES.map(async (template) => {
          try {
            await getProduct(template.product.set_id);
            return [template.product.set_id, true];
          } catch (requestError) {
            if (requestError.status === 404) return [template.product.set_id, false];
            return [template.product.set_id, false];
          }
        })
      );
      setExistingTemplateSetIds(new Set(checks.filter(([, exists]) => exists).map(([setId]) => setId)));
    } finally {
      setTemplatesChecking(false);
    }
  }

  async function openEditForm(setId) {
    setSaving(true);
    setError("");
    try {
      const product = await getProduct(setId);
      setFormMode("edit");
      setForm(productToForm(product));
      setFormOpen(true);
    } catch (requestError) {
      setError(requestError.message || "No se pudo cargar el producto.");
    } finally {
      setSaving(false);
    }
  }

  function closeForm() {
    if (saving) return;
    setFormOpen(false);
  }

  function updateFormField(key, value) {
    setForm((current) => ({ ...current, [key]: value }));
  }

  function applyProductTemplate(template) {
    setForm({
      ...EMPTY_FORM,
      ...template.product,
    });
    setNotice("");
    setError("");
  }

  async function handleSubmitProduct(event) {
    event.preventDefault();
    const isEditing = formMode === "edit";
    const payload = formToPayload(form, isEditing);

    if (!isEditing && !payload.set_id) {
      setError("set_id es obligatorio.");
      return;
    }
    if (!payload.name) {
      setError("name es obligatorio.");
      return;
    }

    setSaving(true);
    setError("");
    setNotice("");
    try {
      const response = isEditing
        ? await updateProduct(form.set_id, payload)
        : await createProduct(payload);
      setNotice(
        `${response.product?.set_id || form.set_id} guardado. Indice: ${response.reindex?.products_indexed ?? "ok"} productos.`
      );
      setFormOpen(false);
      await loadProducts(filters);
    } catch (requestError) {
      setError(requestError.message || "No se pudo guardar el producto.");
    } finally {
      setSaving(false);
    }
  }

  async function handleToggleStatus(product) {
    const nextStatus = !product.is_active;
    const action = nextStatus ? "activar" : "desactivar";
    if (!window.confirm(`Seguro que deseas ${action} ${product.set_id}?`)) {
      return;
    }

    setSaving(true);
    setError("");
    setNotice("");
    try {
      const response = await updateProductStatus(product.set_id, nextStatus);
      setNotice(
        `${response.product.set_id} ${nextStatus ? "activado" : "desactivado"}. Indice actualizado.`
      );
      await loadProducts(filters);
    } catch (requestError) {
      setError(requestError.message || "No se pudo cambiar el estado.");
    } finally {
      setSaving(false);
    }
  }

  async function handleReindex() {
    setSaving(true);
    setError("");
    setNotice("");
    try {
      const response = await reindexCatalog();
      setNotice(`Catalogo reindexado: ${response.products_indexed} productos activos.`);
    } catch (requestError) {
      setError(requestError.message || "No se pudo reindexar el catalogo.");
    } finally {
      setSaving(false);
    }
  }

  async function goToPage(direction) {
    const nextOffset = Math.max(filters.offset + direction * filters.limit, 0);
    const nextFilters = { ...filters, offset: nextOffset };
    setFilters(nextFilters);
    await loadProducts(nextFilters);
  }

  if (authLoading && !adminUser) {
    return (
      <main className="admin-shell admin-shell--center">
        <section className="admin-login-card">
          <span className="section-kicker">Catalog admin</span>
          <h1>Validando sesion</h1>
          <p>Un momento mientras comprobamos el acceso administrativo.</p>
        </section>
      </main>
    );
  }

  if (!adminUser) {
    return (
      <AdminLogin
        form={loginForm}
        loading={authLoading}
        error={loginError}
        onChange={(key, value) => setLoginForm((current) => ({ ...current, [key]: value }))}
        onSubmit={handleLogin}
      />
    );
  }

  return (
    <main className="admin-shell">
      <header className="admin-header">
        <div>
          <span className="section-kicker">Catalog admin</span>
          <h1>Gestion de productos LEGO</h1>
          <p>Administra el catalogo SQLite que alimenta el recomendador.</p>
        </div>
        <div className="admin-header-actions">
          <span className="admin-user-pill">{adminUser.email}</span>
          <a className="admin-link-button" href="/">
            Ver chatbot
          </a>
          <button className="admin-button admin-button--ghost" type="button" onClick={handleLogout} disabled={saving}>
            Cerrar sesion
          </button>
          <button className="admin-button admin-button--secondary" type="button" onClick={handleReindex} disabled={saving}>
            Reindexar catalogo
          </button>
          <button className="admin-button" type="button" onClick={openCreateForm}>
            Nuevo producto
          </button>
        </div>
      </header>

      <section className="admin-panel">
        <form className="admin-filters" onSubmit={handleApplyFilters}>
          <label>
            Buscar
            <input
              value={filters.search}
              onChange={(event) => updateFilter("search", event.target.value)}
              placeholder="Nombre o set_id"
            />
          </label>
          <label>
            Theme
            <input
              value={filters.theme}
              list="admin-theme-options"
              onChange={(event) => updateFilter("theme", event.target.value)}
              placeholder="Buscar o elegir theme"
            />
          </label>
          <label>
            Category
            <input
              value={filters.category}
              list="admin-category-options"
              onChange={(event) => updateFilter("category", event.target.value)}
              placeholder="Buscar o elegir category"
            />
          </label>
          <label>
            Estado
            <select value={filters.isActive} onChange={(event) => updateFilter("isActive", event.target.value)}>
              <option value="">Todos</option>
              <option value="true">Activos</option>
              <option value="false">Inactivos</option>
            </select>
          </label>
          <label>
            Limite
            <select
              value={filters.limit}
              onChange={(event) => updateFilter("limit", Number(event.target.value))}
            >
              <option value={10}>10</option>
              <option value={25}>25</option>
              <option value={50}>50</option>
              <option value={100}>100</option>
            </select>
          </label>
          <button className="admin-button" type="submit" disabled={loading}>
            Aplicar
          </button>
        </form>

        <datalist id="admin-theme-options">
          {options.themes.map((theme) => (
            <option key={theme} value={theme} />
          ))}
        </datalist>
        <datalist id="admin-category-options">
          {options.categories.map((category) => (
            <option key={category} value={category} />
          ))}
        </datalist>

        {notice ? <div className="admin-alert admin-alert--success">{notice}</div> : null}
        {error ? <div className="admin-alert admin-alert--error">{error}</div> : null}

        <div className="admin-table-wrap">
          <table className="admin-table">
            <thead>
              <tr>
                <th>Producto</th>
                <th>Tema</th>
                <th>Categoria</th>
                <th>Precio</th>
                <th>Stock</th>
                <th>Estado</th>
                <th>Acciones</th>
              </tr>
            </thead>
            <tbody>
              {loading ? (
                <tr>
                  <td colSpan="7">Cargando productos...</td>
                </tr>
              ) : products.length ? (
                products.map((product) => (
                  <tr key={product.set_id}>
                    <td>
                      <div className="admin-product-cell">
                        {product.image_url ? (
                          <img src={product.image_url} alt={product.name || product.set_id} />
                        ) : (
                          <span className="admin-image-fallback">LEGO</span>
                        )}
                        <div>
                          <strong>{product.name || "Sin nombre"}</strong>
                          <span>{product.set_id}</span>
                        </div>
                      </div>
                    </td>
                    <td>
                      <strong>{product.theme || "-"}</strong>
                      <span className="admin-muted">{product.subtheme || ""}</span>
                    </td>
                    <td>{product.category || "-"}</td>
                    <td>{product.us_retail_price > 0 ? `$${Number(product.us_retail_price).toFixed(2)}` : "-"}</td>
                    <td>{product.stock ?? "-"}</td>
                    <td>
                      <span className={`admin-status ${product.is_active ? "admin-status--active" : "admin-status--inactive"}`}>
                        {product.is_active ? "Activo" : "Inactivo"}
                      </span>
                    </td>
                    <td>
                      <div className="admin-row-actions">
                        <button type="button" onClick={() => openEditForm(product.set_id)} disabled={saving}>
                          Editar
                        </button>
                        <button type="button" onClick={() => handleToggleStatus(product)} disabled={saving}>
                          {product.is_active ? "Desactivar" : "Activar"}
                        </button>
                      </div>
                    </td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan="7">No hay productos con esos filtros.</td>
                </tr>
              )}
            </tbody>
          </table>
        </div>

        <div className="admin-pagination">
          <span>
            Pagina {pageNumber} de {totalPages} - {total} productos
          </span>
          <div>
            <button type="button" onClick={() => goToPage(-1)} disabled={loading || filters.offset === 0}>
              Anterior
            </button>
            <button type="button" onClick={() => goToPage(1)} disabled={loading || filters.offset + filters.limit >= total}>
              Siguiente
            </button>
          </div>
        </div>
      </section>

      {formOpen ? (
        <ProductForm
          form={form}
          mode={formMode}
          saving={saving}
          templates={PRODUCT_TEMPLATES}
          existingTemplateSetIds={existingTemplateSetIds}
          templatesChecking={templatesChecking}
          onApplyTemplate={applyProductTemplate}
          onChange={updateFormField}
          onClose={closeForm}
          onSubmit={handleSubmitProduct}
        />
      ) : null}
    </main>
  );
}

function AdminLogin({ form, loading, error, onChange, onSubmit }) {
  return (
    <main className="admin-shell admin-shell--center">
      <section className="admin-login-card">
        <span className="section-kicker">Catalog admin</span>
        <h1>Ingreso administrativo</h1>
        <p>Inicia sesion para gestionar productos y reindexar el catalogo.</p>

        <form className="admin-login-form" onSubmit={onSubmit}>
          <label>
            Email
            <input
              type="email"
              value={form.email}
              onChange={(event) => onChange("email", event.target.value)}
              placeholder="admin@example.com"
              required
            />
          </label>
          <label>
            Password
            <input
              type="password"
              value={form.password}
              onChange={(event) => onChange("password", event.target.value)}
              placeholder="Tu clave admin"
              required
            />
          </label>
          {error ? <div className="admin-alert admin-alert--error">{error}</div> : null}
          <button className="admin-button" type="submit" disabled={loading}>
            {loading ? "Ingresando..." : "Ingresar"}
          </button>
        </form>
      </section>
    </main>
  );
}

function ProductForm({
  form,
  mode,
  saving,
  templates,
  existingTemplateSetIds,
  templatesChecking,
  onApplyTemplate,
  onChange,
  onClose,
  onSubmit,
}) {
  const isEditing = mode === "edit";
  const previewTitle = form.name.trim() || "Nuevo set LEGO";
  const previewMeta = [form.theme, form.category].filter(Boolean).join(" / ") || "Sin tema o categoria";
  const previewPrice = form.us_retail_price ? `$${Number(form.us_retail_price).toFixed(2)}` : "Precio pendiente";

  return (
    <div className="admin-modal-backdrop" role="presentation">
      <section className="admin-modal" role="dialog" aria-modal="true" aria-labelledby="admin-product-form-title">
        <header className="admin-modal-header">
          <div>
            <span className="section-kicker">{isEditing ? "Editar producto" : "Nuevo producto"}</span>
            <h2 id="admin-product-form-title">{isEditing ? form.set_id : "Crear producto"}</h2>
          </div>
          <button type="button" className="admin-icon-button" onClick={onClose} disabled={saving} aria-label="Cerrar">
            X
          </button>
        </header>

        <form className="admin-product-form admin-product-form--guided" onSubmit={onSubmit}>
          <div className="admin-form-intro">
            <div>
              <span className="admin-form-step">Paso principal</span>
              <h3>Completa lo minimo para publicar el set</h3>
              <p>
                Empieza con identificacion, nombre, tema y precio. Los detalles finos quedan abajo como
                secciones opcionales para no llenar todo de una vez.
              </p>
            </div>
          </div>

          {!isEditing ? (
            <section className="admin-template-panel">
              <div className="admin-template-panel-copy">
                <span className="admin-form-step">Plantillas rapidas</span>
                <h4>Rellena el formulario con un set real</h4>
                <p>
                  Elige una opcion, revisa stock/precio y guarda cuando este listo. Si el set ya existe,
                  el boton queda bloqueado para evitar duplicados.
                </p>
              </div>
              <div className="admin-template-grid">
                {templates.map((template) => (
                  <TemplateButton
                    key={template.product.set_id}
                    template={template}
                    disabled={saving || templatesChecking || existingTemplateSetIds.has(template.product.set_id)}
                    exists={existingTemplateSetIds.has(template.product.set_id)}
                    checking={templatesChecking}
                    onApplyTemplate={onApplyTemplate}
                  />
                ))}
              </div>
            </section>
          ) : null}

          <div className="admin-form-guide">
            <section className="admin-form-card admin-form-card--primary">
              <div className="admin-form-card-header">
                <div>
                  <span className="admin-form-step">01</span>
                  <h4>Datos basicos</h4>
                </div>
                <span className="admin-required-note">Necesario</span>
              </div>

              <div className="admin-form-grid admin-form-grid--two">
                <Field
                  label="ID del set"
                  hint="Ejemplo: 10280-1"
                  value={form.set_id}
                  onChange={(value) => onChange("set_id", value)}
                  disabled={isEditing}
                  required
                />
                <Field
                  label="Nombre"
                  hint="Nombre comercial del producto"
                  value={form.name}
                  onChange={(value) => onChange("name", value)}
                  required
                />
                <Field
                  label="Tema"
                  hint="Puedes escribir o elegir de la lista"
                  value={form.theme}
                  list="admin-theme-options"
                  onChange={(value) => onChange("theme", value)}
                />
                <Field
                  label="Categoria"
                  hint="Tipo general del producto"
                  value={form.category}
                  list="admin-category-options"
                  onChange={(value) => onChange("category", value)}
                />
              </div>
            </section>

            <aside className="admin-product-preview">
              <span className="admin-form-step">Vista rapida</span>
              <div className="admin-preview-image">
                {form.image_url ? <img src={form.image_url} alt="" /> : <span>LEGO</span>}
              </div>
              <h4>{previewTitle}</h4>
              <p>{previewMeta}</p>
              <div className="admin-preview-stats">
                <span>{previewPrice}</span>
                <span>{form.stock ? `${form.stock} en stock` : "Stock pendiente"}</span>
                <span>{form.is_active ? "Activo en chatbot" : "Oculto del chatbot"}</span>
              </div>
            </aside>
          </div>

          <section className="admin-form-card">
            <div className="admin-form-card-header">
              <div>
                <span className="admin-form-step">02</span>
                <h4>Venta y visibilidad</h4>
              </div>
            </div>

            <div className="admin-form-grid admin-form-grid--three">
              <Field
                label="Precio USD"
                type="number"
                step="0.01"
                hint="Opcional, pero ayuda en la demo"
                value={form.us_retail_price}
                onChange={(value) => onChange("us_retail_price", value)}
              />
              <Field
                label="Stock"
                type="number"
                hint="Cantidad disponible"
                value={form.stock}
                onChange={(value) => onChange("stock", value)}
              />
              <Field
                label="Ano"
                type="number"
                hint="Ano de lanzamiento"
                value={form.year}
                onChange={(value) => onChange("year", value)}
              />
            </div>

            <div className="admin-toggle-row">
              <CheckboxField
                label="Disponible para venta"
                checked={form.available}
                onChange={(checked) => onChange("available", checked)}
              />
              <CheckboxField
                label="Activo en el chatbot"
                checked={form.is_active}
                onChange={(checked) => onChange("is_active", checked)}
              />
            </div>
          </section>

          <section className="admin-form-card">
            <div className="admin-form-card-header">
              <div>
                <span className="admin-form-step">03</span>
                <h4>Imagen y descripcion</h4>
              </div>
            </div>

            <div className="admin-form-grid admin-form-grid--one">
              <Field
                label="URL de imagen"
                hint="Pega una URL directa de imagen. Por ahora no se suben archivos; si no tienes imagen, puedes guardar sin ella."
                value={form.image_url}
                onChange={(value) => onChange("image_url", value)}
              />
              <label className="admin-form-field">
                Descripcion
                <textarea
                  value={form.description}
                  onChange={(event) => onChange("description", event.target.value)}
                  rows={4}
                  placeholder="Describe el set de forma natural. Esto ayuda al recomendador."
                />
                <span className="admin-field-hint">Puede quedar vacio, pero mejora busquedas semanticas.</span>
              </label>
            </div>
          </section>

          <details className="admin-form-details">
            <summary>
              <span>
                <strong>Detalles de catalogo y recomendacion</strong>
                <small>Piezas, edad, dificultad, subtema y metadata avanzada</small>
              </span>
            </summary>

            <div className="admin-form-grid admin-form-grid--three">
              <Field label="Subtema" value={form.subtheme} onChange={(value) => onChange("subtheme", value)} />
              <Field label="Grupo de tema" value={form.theme_group} onChange={(value) => onChange("theme_group", value)} />
              <Field label="Dificultad" value={form.difficulty} onChange={(value) => onChange("difficulty", value)} />
              <Field label="Piezas" type="number" value={form.pieces} onChange={(value) => onChange("pieces", value)} />
              <Field label="Minifigs" type="number" value={form.minifigs} onChange={(value) => onChange("minifigs", value)} />
              <Field label="Edad minima" type="number" value={form.agerange_min} onChange={(value) => onChange("agerange_min", value)} />
              <Field
                label="Etiqueta de edad"
                value={form.age_group_label}
                onChange={(value) => onChange("age_group_label", value)}
              />
            </div>
          </details>

          <footer className="admin-form-actions admin-form-actions--sticky">
            <button type="button" className="admin-button admin-button--ghost" onClick={onClose} disabled={saving}>
              Cancelar
            </button>
            <button type="submit" className="admin-button" disabled={saving}>
              {saving ? "Guardando..." : isEditing ? "Guardar cambios" : "Crear producto"}
            </button>
          </footer>

        </form>
      </section>
    </div>
  );
}

function TemplateButton({ template, disabled, exists, checking, onApplyTemplate }) {
  return (
    <button
      type="button"
      className={`admin-template-button ${exists ? "admin-template-button--disabled" : ""}`}
      onClick={() => onApplyTemplate(template)}
      disabled={disabled}
      title={exists ? "Este set ya existe en el catalogo" : "Rellenar formulario con esta plantilla"}
    >
      <strong>{template.label}</strong>
      <span>{checking ? "Revisando catalogo..." : exists ? "Ya existe" : template.helper}</span>
    </button>
  );
}

function Field({ label, value, onChange, type = "text", step, list, required = false, disabled = false, hint }) {
  return (
    <label className="admin-form-field">
      {label}
      <input
        type={type}
        step={step}
        value={value}
        list={list}
        required={required}
        disabled={disabled}
        onChange={(event) => onChange(event.target.value)}
      />
      {hint ? <span className="admin-field-hint">{hint}</span> : null}
    </label>
  );
}

function CheckboxField({ label, checked, onChange }) {
  return (
    <label className="admin-checkbox admin-checkbox--card">
      <input type="checkbox" checked={checked} onChange={(event) => onChange(event.target.checked)} />
      <span>{label}</span>
    </label>
  );
}

export default AdminPage;
