const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    credentials: "include",
    headers: {
      "Content-Type": "application/json",
      ...(options.headers || {}),
    },
    ...options,
  });

  if (!response.ok) {
    let message = "No se pudo completar la operacion admin.";
    try {
      const payload = await response.json();
      if (typeof payload?.detail === "string") {
        message = payload.detail;
      } else if (Array.isArray(payload?.detail)) {
        message = payload.detail.map((item) => item.msg).join(" ");
      }
    } catch {
      message = "El backend admin devolvio un error inesperado.";
    }
    const error = new Error(message);
    error.status = response.status;
    throw error;
  }

  return response.json();
}

export function listProducts({ search, theme, category, isActive, limit, offset }) {
  const params = new URLSearchParams();
  if (search) params.set("search", search);
  if (theme) params.set("theme", theme);
  if (category) params.set("category", category);
  if (isActive !== "") params.set("is_active", isActive);
  params.set("limit", String(limit));
  params.set("offset", String(offset));
  return request(`/admin/products?${params.toString()}`);
}

export function loginAdmin(credentials) {
  return request("/admin/auth/login", {
    method: "POST",
    body: JSON.stringify(credentials),
  });
}

export function getAdminSession() {
  return request("/admin/auth/me");
}

export function logoutAdmin() {
  return request("/admin/auth/logout", { method: "POST" });
}

export function getProduct(setId) {
  return request(`/admin/products/${encodeURIComponent(setId)}`);
}

export function getProductOptions() {
  return request("/admin/products/options");
}

export function createProduct(product) {
  return request("/admin/products", {
    method: "POST",
    body: JSON.stringify(product),
  });
}

export function updateProduct(setId, product) {
  return request(`/admin/products/${encodeURIComponent(setId)}`, {
    method: "PUT",
    body: JSON.stringify(product),
  });
}

export function updateProductStatus(setId, isActive) {
  return request(`/admin/products/${encodeURIComponent(setId)}/status`, {
    method: "PATCH",
    body: JSON.stringify({ is_active: isActive }),
  });
}

export function reindexCatalog() {
  return request("/admin/reindex", { method: "POST" });
}
