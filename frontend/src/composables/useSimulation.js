import { computed, onBeforeUnmount, ref, watch } from "vue";

import { simulateProduct } from "../services/api";

import {
  allowedDiscount,
  currentDiscount,
  priceLevels,
  sortProducts,
} from "../utils/pricing";

import { labelWeeks } from "../utils/chart";

export function useSimulation(props) {
  const search = ref("");
  const category = ref("");
  const store = ref("");
  const maxDiscount = ref(80);

  const productId = ref(sortProducts(props.data.products)[0]?.id ?? "");

  const loading = ref(false);
  const error = ref("");
  const result = ref(null);

  let requestId = 0;

  const products = computed(() => sortProducts(props.data.products));

  const categories = computed(() =>
    [...new Set(products.value.map((product) => product.category))].sort(),
  );

  const stores = computed(() =>
    [
      ...new Set(
        products.value
          .filter(
            (product) => !category.value || product.category === category.value,
          )
          .map((product) => product.store),
      ),
    ].sort(),
  );

  const filteredProducts = computed(() => {
    const keyword = search.value.trim().toLowerCase();

    return products.value.filter((product) => {
      const validCategory =
        !category.value || product.category === category.value;

      const validStore = !store.value || product.store === store.value;

      const searchable = [product.sku, product.store, product.category]
        .join(" ")
        .toLowerCase();

      return validCategory && validStore && searchable.includes(keyword);
    });
  });

  const selectedProduct = computed(() =>
    filteredProducts.value.find(
      (product) =>
        productId.value !== "" && product.id === Number(productId.value),
    ),
  );

  watch(
    category,
    () => {
      if (!stores.value.includes(store.value)) {
        store.value = "";
      }
    },
    {
      flush: "sync",
    },
  );

  watch(
    filteredProducts,
    (items) => {
      const exists = items.some(
        (product) =>
          productId.value !== "" && product.id === Number(productId.value),
      );

      if (!exists) {
        productId.value = items[0]?.id ?? "";
      }
    },
    {
      flush: "sync",
    },
  );

  watch(
    [productId, maxDiscount, selectedProduct],
    () => {
      requestId += 1;
      result.value = null;
      error.value = "";
      loading.value = false;
    },
    {
      flush: "sync",
    },
  );

  const permittedPrices = computed(() =>
    priceLevels(selectedProduct.value, maxDiscount.value),
  );

  const existingDiscount = computed(() =>
    currentDiscount(selectedProduct.value),
  );

  const effectiveDiscountLimit = computed(() =>
    allowedDiscount(selectedProduct.value, maxDiscount.value),
  );

  const plan = computed(() =>
    result.value
      ? labelWeeks(
          result.value.strategies.dynamic.map((row) => ({
            ...row,
            cost: result.value.product.cost,
          })),
        )
      : [],
  );

  const totalProfit = computed(() =>
    plan.value.reduce((sum, row) => sum + row.profit, 0),
  );

  const totalSold = computed(() =>
    plan.value.reduce((sum, row) => sum + row.sold, 0),
  );

  const remainingStock = computed(() => plan.value.at(-1)?.remaining ?? 0);

  const sellThrough = computed(() =>
    result.value && result.value.product.stock > 0
      ? (totalSold.value / result.value.product.stock) * 100
      : 0,
  );

  const comparison = computed(() => {
    if (!result.value) {
      return [];
    }

    const labels = {
      current: "Harga saat ini",
      max_discount: "Diskon maksimum",
      profit_only: "Maksimum laba",
      dynamic: "Dynamic Markdown",
    };

    return Object.entries(result.value.strategies).map(([key, rows]) => ({
      label: labels[key] || key,
      profit: rows.reduce((sum, row) => sum + row.profit, 0),
      remaining: rows.at(-1).remaining,
    }));
  });

  async function runSimulation() {
    if (!selectedProduct.value || loading.value) {
      return;
    }

    const activeRequest = ++requestId;

    loading.value = true;
    error.value = "";
    result.value = null;

    try {
      const response = await simulateProduct(
        selectedProduct.value.id,
        maxDiscount.value,
      );

      if (activeRequest === requestId) {
        result.value = response;
      }
    } catch (exception) {
      if (activeRequest === requestId) {
        error.value = exception.message;
      }
    } finally {
      if (activeRequest === requestId) {
        loading.value = false;
      }
    }
  }

  function resetFilters() {
    search.value = "";
    category.value = "";
    store.value = "";
    maxDiscount.value = 80;
    productId.value = products.value[0]?.id ?? "";

    requestId += 1;
    loading.value = false;
    error.value = "";
    result.value = null;
  }

  onBeforeUnmount(() => {
    requestId += 1;
  });

  return {
    search,
    category,
    store,
    maxDiscount,
    productId,
    loading,
    error,
    result,
    categories,
    stores,
    filteredProducts,
    selectedProduct,
    permittedPrices,
    existingDiscount,
    effectiveDiscountLimit,
    plan,
    totalProfit,
    totalSold,
    remainingStock,
    sellThrough,
    comparison,
    runSimulation,
    resetFilters,
  };
}
