<script setup>
import { computed, ref, watch } from "vue";

import StatCard from "../components/StatCard.vue";
import ChartPanel from "../components/ChartPanel.vue";
import Notice from "../components/Notice.vue";

import { simulateProduct } from "../services/api";

import { makeChart, labelWeeks } from "../utils/chart";

import { formatNumber, formatPercent } from "../utils/format";

const props = defineProps({
  data: {
    type: Object,
    required: true,
  },
});

const category = ref("");

const productId = ref(props.data.products[0]?.id ?? "");

const maxDiscount = ref(80);

const loading = ref(false);

const error = ref("");

const result = ref(null);

let requestId = 0;

const categories = computed(() =>
  [...new Set(props.data.products.map((product) => product.category))].sort(),
);

const filteredProducts = computed(() =>
  props.data.products.filter(
    (product) => !category.value || product.category === category.value,
  ),
);

const selectedProduct = computed(() =>
  filteredProducts.value.find(
    (product) => product.id === Number(productId.value),
  ),
);

watch(category, () => {
  productId.value = filteredProducts.value[0]?.id ?? "";
});

watch(
  [category, productId, maxDiscount],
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
  result.value ? (totalSold.value / result.value.product.stock) * 100 : 0,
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
    label: labels[key],

    profit: rows.reduce((sum, row) => sum + row.profit, 0),

    remaining: rows.at(-1).remaining,
  }));
});

async function runSimulation() {
  if (!selectedProduct.value) {
    return;
  }

  const currentRequest = ++requestId;

  loading.value = true;

  error.value = "";

  result.value = null;

  try {
    const response = await simulateProduct(
      selectedProduct.value.id,
      maxDiscount.value,
    );

    if (currentRequest === requestId) {
      result.value = response;
    }
  } catch (exception) {
    if (currentRequest === requestId) {
      error.value = exception.message;
    }
  } finally {
    if (currentRequest === requestId) {
      loading.value = false;
    }
  }
}
</script>

<template>
  <div class="space-y-6">
    <section class="rounded-lg border border-slate-200 bg-white p-5">
      <h3 class="font-semibold text-slate-900">Parameter simulasi</h3>

      <form class="mt-5 space-y-5" @submit.prevent="runSimulation">
        <div class="grid grid-cols-1 gap-4 md:grid-cols-2">
          <label class="block">
            <span class="text-sm text-slate-600"> Kategori </span>

            <select
              v-model="category"
              class="mt-2 w-full rounded-md border border-slate-300 bg-white px-3 py-3 text-sm"
            >
              <option value="">Semua kategori</option>

              <option v-for="item in categories" :key="item" :value="item">
                {{ item }}
              </option>
            </select>
          </label>

          <label class="block">
            <span class="text-sm text-slate-600"> Produk dan toko </span>

            <select
              v-model="productId"
              class="mt-2 w-full rounded-md border border-slate-300 bg-white px-3 py-3 text-sm"
            >
              <option
                v-for="product in filteredProducts"
                :key="product.id"
                :value="product.id"
              >
                {{ product.sku }}
                |
                {{ product.store }}
              </option>
            </select>
          </label>
        </div>

        <label class="block">
          <span class="flex justify-between text-sm text-slate-600">
            <span> Batas maksimum diskon baru </span>

            <strong class="text-brand-800"> {{ maxDiscount }}% </strong>
          </span>

          <input
            v-model.number="maxDiscount"
            type="range"
            min="0"
            max="80"
            step="5"
            class="mt-4 w-full accent-brand-700"
          />

          <span class="mt-1 flex justify-between text-xs text-slate-500">
            <span>0%</span>
            <span>80%</span>
          </span>
        </label>

        <button
          type="submit"
          :disabled="loading || !selectedProduct"
          class="rounded-md bg-brand-700 px-5 py-3 text-sm font-medium text-white hover:bg-brand-800 disabled:opacity-50"
        >
          {{ loading ? "Memproses..." : "Jalankan simulasi" }}
        </button>
      </form>
    </section>

    <div v-if="selectedProduct" class="grid grid-cols-2 gap-4 xl:grid-cols-4">
      <StatCard
        label="Stok awal"
        :value="formatNumber(selectedProduct.stock)"
      />

      <StatCard
        label="Harga saat ini"
        :value="formatNumber(selectedProduct.price, 2)"
      />

      <StatCard
        label="Harga pokok"
        :value="formatNumber(selectedProduct.cost, 2)"
      />

      <StatCard
        label="Elastisitas harga"
        :value="formatNumber(selectedProduct.elasticity, 3)"
      />
    </div>

    <Notice v-if="error" type="error">
      {{ error }}
    </Notice>

    <template v-if="result">
      <Notice :type="result.feasible ? 'info' : 'warning'">
        {{
          result.feasible
            ? "Target penghabisan stok diperkirakan layak."
            : "Target penghabisan stok tidak layak dalam empat minggu dengan batas harga yang digunakan."
        }}

        {{ formatNumber(result.scenario_count) }}
        kombinasi harga telah diuji.
      </Notice>

      <div class="grid grid-cols-2 gap-4 xl:grid-cols-4">
        <StatCard
          label="Estimasi unit terjual"
          :value="formatNumber(totalSold, 2)"
        />

        <StatCard label="Sisa stok" :value="formatNumber(remainingStock, 2)" />

        <StatCard
          label="Sell-through rate"
          :value="formatPercent(sellThrough)"
        />

        <StatCard
          label="Estimasi laba kotor"
          :value="formatNumber(totalProfit, 2)"
        />
      </div>

      <div class="grid grid-cols-1 gap-5 xl:grid-cols-2">
        <ChartPanel
          title="Rekomendasi diskon"
          type="line"
          unit="%"
          :data="makeChart(plan, 'week_label', [['discount', 'Diskon']])"
        />

        <ChartPanel
          title="Harga jual dan harga pokok"
          type="line"
          :data="
            makeChart(plan, 'week_label', [
              ['price', 'Harga jual'],
              ['cost', 'Harga pokok'],
            ])
          "
        />

        <ChartPanel
          title="Estimasi permintaan dan penjualan"
          :data="
            makeChart(plan, 'week_label', [
              ['demand', 'Permintaan'],
              ['sold', 'Unit terjual'],
            ])
          "
        />

        <ChartPanel
          title="Perubahan persediaan"
          type="line"
          :data="
            makeChart(plan, 'week_label', [
              ['beginning', 'Stok awal'],
              ['remaining', 'Stok tersisa'],
            ])
          "
        />

        <ChartPanel
          title="Estimasi laba kotor mingguan"
          :data="makeChart(plan, 'week_label', [['profit', 'Laba kotor']])"
        />

        <ChartPanel
          title="Perbandingan laba antarstrategi"
          :data="makeChart(comparison, 'label', [['profit', 'Laba kotor']])"
        />

        <ChartPanel
          title="Perbandingan sisa stok"
          :data="makeChart(comparison, 'label', [['remaining', 'Sisa stok']])"
        />
      </div>
    </template>
  </div>
</template>
