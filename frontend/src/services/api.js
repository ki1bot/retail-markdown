async function request(path) {
  const response = await fetch(`/api${path}`, {
    headers: {
      Accept: "application/json",
    },
  });

  let result;

  try {
    result = await response.json();
  } catch {
    throw new Error("Respons server tidak dapat dibaca.");
  }

  if (!response.ok) {
    throw new Error(result.message || "Gagal mengambil data dari server.");
  }

  return result;
}

export function getResearch() {
  return request("/research/");
}

export function simulateProduct(id, maxDiscount) {
  const params = new URLSearchParams({
    max_discount: String(maxDiscount),
  });

  return request(`/simulate/${id}/?${params}`);
}
